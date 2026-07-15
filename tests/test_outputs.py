import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Counted these by hand from access.log 
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def test_report_exists_and_is_valid_json():
    """Criterion 1 — /app/report.json exists and is a real JSON object."""
    assert REPORT_PATH.exists(), "report.json was never written"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json should be a JSON object, not a list/string/etc"


def test_report_has_exact_keys():
    """Criterion 2 — only the three required keys, nothing missing or extra."""
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"keys don't match — got {sorted(data.keys())}"
    )


def test_total_requests_value():
    """Criterion 3 — total_requests matches the actual line count."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected {EXPECTED_TOTAL_REQUESTS} requests, got {data['total_requests']}"
    )


def test_unique_ips_value():
    """Criterion 4 — unique_ips matches the number of distinct client IPs in the log."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected {EXPECTED_UNIQUE_IPS} unique IPs, got {data['unique_ips']}"
    )


def test_top_path_value():
    """Criterion 5 — top_path is the most-requested path (ties go to whichever showed up first)."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path {EXPECTED_TOP_PATH!r}, got {data['top_path']!r}"
    )