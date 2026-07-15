There's an access log at /app/access.log in standard Apache/combined log
format. Each non-empty line is one request. The client IP is the first field
on the line, and the requested path is the token right after the HTTP method
(GET, POST, PUT, DELETE, HEAD, or PATCH) inside the quoted request portion.

Write a summary to /app/report.json as a JSON object with exactly these three
keys:

- total_requests: number of non-empty lines in the log
- unique_ips: number of distinct client IPs across all requests
- top_path: the path that was requested the most; if there's a tie, use
  whichever one shows up first in the log

Don't include any other keys, and don't modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online
solutions or hints specific to this task.