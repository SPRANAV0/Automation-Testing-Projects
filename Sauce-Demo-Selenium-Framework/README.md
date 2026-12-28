# Sauce Demo Selenium Framework

UI test automation for [Sauce Demo](https://www.saucedemo.com/), a practice e-commerce site by Sauce Labs.

Built with Python, Selenium WebDriver and pytest, using the Page Object Model and Excel-driven test data.

## Features

- Page Object Model: locators and actions are kept apart from the tests
- Test data in Excel: add a row to add a test case, with no code change
- Explicit waits only, no fixed sleeps
- A fresh browser for every test
- HTML and Allure reports, with a screenshot when a test fails
- GitHub Actions workflow for running the tests on push and pull request

## Test coverage

| Area | Cases | What is checked |
|---|---|---|
| Login | 10 | Accepted users, locked out user, wrong credentials, empty fields |
| Logout | 1 | The user returns to the login page |
| Checkout | 6 | Full order with item total check, and required field validation |

## Project structure

```
├── .github/workflows/tests.yml   CI pipeline
├── pages/                        Page objects
├── tests/                        Test cases
├── test_data/                    Excel test data
├── utils/excel_reader.py         Loads Excel rows as pytest cases
├── conftest.py                   Browser setup, options, failure screenshots
├── pytest.ini                    pytest and report settings
└── requirements.txt
```

## Getting started

You need Python 3.10 or later and Google Chrome. Selenium downloads the matching ChromeDriver itself.

```bash
git clone https://github.com/<your-username>/sauce-demo-selenium-framework.git
cd sauce-demo-selenium-framework
python -m venv .venv
```

Activate the environment:

```bash
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

Install and run:

```bash
pip install -r requirements.txt
pytest
```

## Run options

| Command | Purpose |
|---|---|
| `pytest --headless` | Run without a browser window |
| `pytest -m login` | Login tests only |
| `pytest -m checkout` | Checkout tests only |
| `pytest -m smoke` | Smoke test only |
| `pytest -k CHECKOUT_001` | One case by its ID |
| `pytest --app-url <url>` | Test another deployment of the app |

## Reports

- HTML report: `reports/report.html`
- Failure screenshots: `reports/screenshots/`
- Allure: install the [Allure command line tool](https://allurereport.org/docs/install/), then run `allure serve reports/allure-results`

## Test data

Edit `test_data/sauce_demo_test_data.xlsx`. It has two sheets, `Login` and `Checkout`.

- `Test Case ID` must be unique.
- `Expected Result` is `success` or `failure`.
- `Expected Error` is the exact message shown by the site, for failure cases.
- Leave a cell empty to test a missing value.

The usernames and password in the file are the public demo credentials shown on the Sauce Demo login page.

## License

[MIT](LICENSE)
