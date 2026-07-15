import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_stats():
    """Ground truth, recomputed directly from access.log so the test doesn't
    depend on any parsing logic the agent may have written."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_is_valid_json():
    """instruction.md criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests_correct():
    """instruction.md criterion 2: total_requests equals the true number of request lines."""
    expected_total, _, _ = _expected_stats()
    data = json.load(open(REPORT_PATH))
    assert data.get("total_requests") == expected_total


def test_unique_ips_correct():
    """instruction.md criterion 3: unique_ips equals the true count of distinct client IPs."""
    _, expected_ips, _ = _expected_stats()
    data = json.load(open(REPORT_PATH))
    assert data.get("unique_ips") == expected_ips


def test_top_path_correct():
    """instruction.md criterion 4: top_path equals the true most-requested path."""
    _, _, expected_top = _expected_stats()
    data = json.load(open(REPORT_PATH))
    assert data.get("top_path") == expected_top
