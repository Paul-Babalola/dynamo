There is an access log at `access.log` in your working directory (`/app`),
in Apache/NCSA common log format — one HTTP request per line.

Write a script (any language/tool you like) that parses the log and writes
a JSON summary report to `/app/report.json`.

The report must be a JSON object with exactly these three keys:

- `total_requests` — the total number of request lines in the log.
- `unique_ips` — the number of distinct client IP addresses that made requests.
- `top_path` — the single request path (e.g. `/index.html`) requested more
  often than any other path. Ties may be broken arbitrarily.

## Success criteria (checked automatically)

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the true number of request lines in `access.log`.
3. `unique_ips` equals the true number of distinct client IPs in `access.log`.
4. `top_path` equals the true most-requested path in `access.log`.
