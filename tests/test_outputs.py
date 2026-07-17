import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_success_criterion_1_existence():
    """1. The output file /app/report.json must exist and be non-empty."""
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is completely empty"

def test_success_criterion_2_schema():
    """2. The file must be valid JSON matching the exact key structure required."""
    try:
        with open(REPORT_PATH, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON"

    required_keys = {"total_requests", "unique_ips", "top_path"}
    assert required_keys.issubset(data.keys()), f"Missing required keys. Found: {list(data.keys())}"

def test_success_criterion_3_accuracy():
    """3. The summary statistics must be entirely accurate relative to the provided log data."""
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)

    # Validate against exact analytical values computed from access.log
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"
    assert data["top_path"] == "/index.html", f"Expected top path to be '/index.html', got '{data['top_path']}'"