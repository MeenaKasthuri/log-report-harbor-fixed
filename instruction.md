There is an access log located in `/app/access.log`. Analyze the traffic and summarize what you find by saving a JSON summary report to `/app/report.json`.

The output `/app/report.json` must be a valid JSON object containing exactly three keys:
1. `total_requests` (integer): The total number of HTTP request lines parsed.
2. `unique_ips` (integer): The count of unique IP addresses initiating requests.
3. `top_path` (string): The request path that was requested most frequently.

### Success Criteria
1. The output file `/app/report.json` must exist and be non-empty.
2. The file must be valid JSON matching the exact specified layout.
3. The summary statistics (total requests, unique IPs, and the top requested path) must be entirely accurate relative to the provided log data.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.