"""Pytest fixtures and result collection for the QA framework."""

import json
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright


PROJECT_ROOT = Path(__file__).parent.parent
RESULTS_FILE = PROJECT_ROOT / "reports" / "test-results.json"


@pytest.fixture(scope="session")
def browser():
    """Start one Chromium browser for the whole test run."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """Create a clean browser page for each test."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="session")
def test_data() -> dict:
    """Load all expected test data from one easy-to-edit JSON file."""
    with (PROJECT_ROOT / "data" / "dream_data.json").open(encoding="utf-8") as file:
        return json.load(file)


def pytest_configure(config):
    config._qa_results = {}


def pytest_runtest_makereport(item, call):
    """Store the final outcome and TC IDs for each test."""
    if call.when != "call":
        return

    report = pytest.TestReport.from_item_and_call(item, call)
    tc_ids = list(item.get_closest_marker("tc_ids").args) if item.get_closest_marker("tc_ids") else []
    if not tc_ids:
        tc_ids = [item.nodeid]

    item.config._qa_results[item.nodeid] = {
        "status": "Pass" if report.passed else "Fail" if report.failed else "Skipped",
        "actualResult": "Automated test passed" if report.passed else str(report.longrepr),
        "tcIds": tc_ids,
    }


def pytest_sessionfinish(session, exitstatus):
    """Write JSON results and build the Excel report after the test run."""
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    results = list(session.config._qa_results.values())
    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump({"tests": results}, file, indent=2)

    # Keep report generation separate so the test framework remains simple.
    from utils.generate_excel_report import generate_excel_report

    output = generate_excel_report(PROJECT_ROOT)
    print(f"\nExcel report generated: {output}")
