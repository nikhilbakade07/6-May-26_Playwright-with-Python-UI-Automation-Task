# Playwright Python POM Framework

## Installation
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install Playwright Browsers:
   ```bash
   playwright install chromium
   ```

## Execution
- **Run all tests:** `pytest`
- **Run with HTML Report:** `pytest --html=reports/report.html`
- **Run in Headless mode:** Remove `--headed` from `pytest.ini` or run `pytest --headless`

## Folder Details
- `pages/`: Contains Page Object Models (Locators & Actions).
- `tests/`: Contains test scripts and execution logic.
- `reports/`: Created after execution to store HTML results.
- `screenshots/`: Contains images of failed test cases.
