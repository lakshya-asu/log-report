You've got an Apache-style access log at /app/access.log. Read through it and write a short JSON summary to /app/report.json.

Make /app/report.json a single JSON object with these three keys and nothing else:

- total_requests: how many non-empty lines the log has, as an integer.
- unique_ips: how many different client IPs show up, counting the first whitespace-separated field of each line as the IP, as an integer.
- top_path: the request path that was hit the most, as a string. The path is the second token inside the quoted request line, so /index.html in "GET /index.html HTTP/1.1".

You're done when:

1. /app/report.json is a JSON object with exactly the keys total_requests, unique_ips, and top_path.
2. total_requests matches the number of non-empty lines in /app/access.log, as an integer.
3. unique_ips matches the number of distinct client IPs, as an integer.
4. top_path is the most frequently requested path, as a string.

You have 60 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
