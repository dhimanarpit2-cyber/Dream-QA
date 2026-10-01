"""Create a simple Excel QA report from the test plan and pytest results."""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.utils import get_column_letter


SEVERITY_BY_PRIORITY = {"P1": "High", "P2": "Medium", "P3": "Low"}


def parse_test_plan(plan_path: Path) -> list[dict]:
    cases = []
    for line in plan_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| TC_"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 8:
            continue
        priority = cells[7]
        cases.append(
            {
                "tcId": cells[0],
                "module": cells[1],
                "scenario": cells[2],
                "steps": cells[4],
                "expectedResult": cells[6],
                "priority": priority,
                "severity": SEVERITY_BY_PRIORITY.get(priority, "Medium"),
            }
        )
    return cases


def load_results(results_path: Path) -> dict[str, dict]:
    if not results_path.exists():
        return {}
    raw = json.loads(results_path.read_text(encoding="utf-8"))
    results = {}
    for test in raw.get("tests", []):
        for tc_id in test.get("tcIds", []):
            results[tc_id] = {
                "status": test.get("status", "Not Automated"),
                "actualResult": test.get("actualResult", ""),
            }
    return results


def generate_excel_report(root_dir: Path | str) -> str:
    root_dir = Path(root_dir)
    plan_cases = parse_test_plan(root_dir / "docs" / "Dream-QA_QA_Test_Plan.md")
    results = load_results(root_dir / "reports" / "test-results.json")

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Test Report"
    headers = [
        "Test ID", "Test Module", "Test Scenario", "Steps", "Expected Results",
        "Actual Results", "Status", "Priority", "Severity"
    ]
    sheet.append(headers)

    pass_count = fail_count = not_automated_count = 0
    for case in plan_cases:
        result = results.get(case["tcId"], {"status": "Not Automated", "actualResult": "No automated test mapped yet"})
        status = result["status"]
        if status == "Pass":
            pass_count += 1
        elif status == "Fail":
            fail_count += 1
        else:
            not_automated_count += 1

        sheet.append([
            case["tcId"], case["module"], case["scenario"], case["steps"],
            case["expectedResult"], result["actualResult"], status,
            case["priority"], case["severity"]
        ])

    summary = workbook.create_sheet("Summary")
    summary.append(["Metric", "Count"])
    summary.append(["Total Cases", len(plan_cases)])
    summary.append(["Pass", pass_count])
    summary.append(["Fail", fail_count])
    summary.append(["Not Automated", not_automated_count])
    pass_rate = (pass_count / len(plan_cases) * 100) if plan_cases else 0
    summary.append(["Pass Rate %", f"{pass_rate:.2f}"])

    for ws in workbook.worksheets:
        for column in ws.columns:
            width = min(max(len(str(cell.value or "")) for cell in column) + 2, 60)
            ws.column_dimensions[get_column_letter(column[0].column)].width = width
        ws.freeze_panes = "A2"

    reports_dir = root_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output = reports_dir / f"Dream-QA_Test_Report_{timestamp}.xlsx"
    workbook.save(output)
    return str(output)


if __name__ == "__main__":
    print(generate_excel_report(Path(__file__).resolve().parents[1]))
