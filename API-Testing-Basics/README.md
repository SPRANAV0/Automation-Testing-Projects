# API Testing Basics

Beginner-friendly test automation in Python:

- **API tests:** GET, POST, PUT, PATCH and DELETE against [JSONPlaceholder](https://jsonplaceholder.typicode.com/), using requests and pytest.
- **UI tests:** Excel-driven login tests against [Practice Test Automation](https://practicetestautomation.com/practice-test-login/), using Selenium.

## Setup

You need Python 3.10 or later. The UI tests also need Google Chrome.

```bash
git clone https://github.com/<your-username>/api-testing-basics.git
cd api-testing-basics
pip install -r requirements.txt
```

## Run

| Command | Runs |
|---|---|
| `pytest` | All tests |
| `pytest api_tests` | API tests only |
| `pytest ui_tests` | UI tests only |
| `pytest --headless` | All tests, without a browser window |

## Test data

The login cases are in `test_data/login_data.xlsx`. Add a row to add a case. `Expected Result` is either `Logged in` or the exact error message. The credentials are the public ones shown on the practice page.

After a UI run, PASS or FAIL for each case is saved to `reports/login_results.xlsx`.

## License

[MIT](LICENSE)
