There is an Apache-style access log at /app/access.log. Parse it and write a summary
report to /app/report.json as a JSON object with exactly these fields:

- total_requests: integer, the number of log lines (requests) in the file
- unique_ips: integer, the number of distinct client IP addresses (the first field
  of each log line)
- top_path: string, the request path (e.g. "/index.html") that appears most often
  across all requests

Success criteria:

1. /app/report.json exists and contains a single valid JSON object with exactly the
   fields total_requests, unique_ips, and top_path (no other fields required).
2. total_requests equals the number of requests recorded in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in /app/access.log.
4. top_path equals the request path with the highest number of requests in
   /app/access.log.
