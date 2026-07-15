import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_has_required_fields_and_types():
    """Success criterion 1: report.json exists at the exact path with exactly the required fields/types."""
    report = _load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_total_requests_correct():
    """Success criterion 2: total_requests matches the actual number of log lines."""
    report = _load_report()
    assert report["total_requests"] == 6


def test_unique_ips_correct():
    """Success criterion 3: unique_ips matches the actual number of distinct client IPs."""
    report = _load_report()
    assert report["unique_ips"] == 3


def test_top_path_correct():
    """Success criterion 4: top_path matches the actual most-requested path."""
    report = _load_report()
    assert report["top_path"] == "/index.html"
