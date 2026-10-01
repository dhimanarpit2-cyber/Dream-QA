# Dream-QA — Python + Playwright POM

This is the **Python version of the original TypeScript Dream-QA project**.
The test coverage and test-plan IDs are kept the same, but the automation is now written in **Python**, using **Playwright + pytest + Page Object Model (POM)**.

## Why this version is easier to understand

The code is deliberately written for a tester who is learning Python:

- Page locators are kept inside `pages/`.
- Test steps are kept inside `tests/`.
- Expected data is kept in `data/dream_data.json`.
- The test plan remains the source of truth in `docs/`.
- There are no TypeScript concepts such as interfaces, generics, npm scripts, or async/await syntax.
- Method names use simple English-style names such as `goto()`, `get_dream_rows()`, and `get_all_metrics()`.

## Project structure

```text
Dream-QA-Python/
├── data/
│   └── dream_data.json
├── docs/
│   ├── Dream-QA_QA_Test_Plan.md
│   └── evidence/
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── home_page.py
│   ├── dreams_diary_page.py
│   └── dreams_summary_page.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── support.py
│   ├── test_home.py
│   ├── test_dreams_diary.py
│   ├── test_dreams_summary.py
│   └── test_cross_page.py
├── utils/
│   ├── __init__.py
│   └── generate_excel_report.py
├── reports/
├── pytest.ini
├── requirements.txt
└── README.md
```

## 1. Install Python dependencies

Use a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

Install the Chromium browser used by Playwright:

```bash
python -m playwright install chromium
```

## 2. Run the tests

Run the complete suite:

```bash
pytest
```

Run with the browser visible:

```bash
pytest --headed
```

Run only smoke tests:

```bash
pytest -m smoke
```

Run one test file:

```bash
pytest tests/test_home.py
```

## 3. Understanding POM

The flow is intentionally simple:

```text
Test file
   ↓
Page Object
   ↓
Playwright browser
   ↓
Web page
```

For example:

```python
home = HomePage(page)
home.goto_and_wait_for_portal()
expect(home.my_dreams_button).to_be_visible()
```

The test does not contain the locator for the button. The locator lives in `HomePage`:

```python
self.my_dreams_button = page.get_by_role("button", name="My Dreams")
```

This makes maintenance easier. If the button changes, update the Page Object instead of every test.

## 4. Where to change the website URL

Open:

```text
data/dream_data.json
```

Change `baseUrl` and the URLs under `urls`.

You do **not** need to edit the test files just to change the website URL.

## 5. Excel report

After `pytest` finishes, `tests/conftest.py` automatically creates:

```text
reports/test-results.json
reports/Dream-QA_Test_Report_YYYY-MM-DD_HH-MM-SS.xlsx
```

The Excel report contains:

- Test ID
- Test Module
- Test Scenario
- Steps
- Expected Results
- Actual Results
- Status
- Priority
- Severity

Generate the report manually if required:

```bash
python utils/generate_excel_report.py
```

## 6. Test coverage

The Python version preserves the original automated areas:

- Home Page: TC_HOME_001–TC_HOME_011
- Dreams Diary: TC_DIARY_001–TC_DIARY_022
- Dreams Summary: TC_SUMMARY_001–TC_SUMMARY_008
- Cross-Page Consistency: TC_XPAGE_001–TC_XPAGE_005

The optional AI classification cases remain documented in the test plan but are not automatically executed because they require an AI API key.

## 7. Important Python/Playwright concepts used

### Page Object Model

Each web page has its own Python class.

### Locator

A locator tells Playwright which element to interact with:

```python
page.get_by_role("button", name="My Dreams")
```

### Assertion

Assertions verify the expected result:

```python
expect(home.my_dreams_button).to_be_visible()
```

### Test data

Expected values are kept outside the test code:

```python
test_data["summary"]["totalDreams"]
```

This is easier for a non-developer to update.

## Original project → Python project

| TypeScript | Python |
|---|---|
| `pages/home-page.ts` | `pages/home_page.py` |
| `pages/base-page.ts` | `pages/base_page.py` |
| `pages/dreams-diary-page.ts` | `pages/dreams_diary_page.py` |
| `pages/dreams-summary-page.ts` | `pages/dreams_summary_page.py` |
| `tests/test_home.spec.ts` | `tests/test_home.py` |
| `tests/test_dreams_diary.spec.ts` | `tests/test_dreams_diary.py` |
| `tests/test_dreams_summary.spec.ts` | `tests/test_dreams_summary.py` |
| `tests/test_cross_page.spec.ts` | `tests/test_cross_page.py` |
| `utils/generate-excel-report.ts` | `utils/generate_excel_report.py` |
| `package.json` | `requirements.txt` + `pytest.ini` |
| Playwright Test | pytest + pytest-playwright |
| TypeScript POM | Python POM |

**Goal:** a QA tester should be able to open a test file, read it almost like English, and understand what is being tested without needing to be a Python developer.
