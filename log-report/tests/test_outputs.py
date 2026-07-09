import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"

REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    assert REPORT.exists(), "report.json was not created"
    with REPORT.open() as f:
        return json.load(f)


def test_report_keys():
    """Criterion 1: report.json is a JSON object with exactly the three keys."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == REQUIRED_KEYS


def test_total_requests():
    """Criterion 2: total_requests counts the non-empty log lines."""
    report = load_report()
    assert isinstance(report["total_requests"], int)
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 3: unique_ips counts the distinct client IPs."""
    report = load_report()
    assert isinstance(report["unique_ips"], int)
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    report = load_report()
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == EXPECTED_TOP_PATH
