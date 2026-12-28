"""Excel-driven login tests. Results are also written to reports/login_results.xlsx."""
from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "test_data" / "login_data.xlsx"
RESULTS_FILE = ROOT / "reports" / "login_results.xlsx"


def load_cases():
    workbook = load_workbook(DATA_FILE, read_only=True)
    try:
        rows = workbook.active.iter_rows(min_row=2, values_only=True)
        return [
            pytest.param(*("" if v is None else str(v) for v in row), id=str(row[0]))
            for row in rows
            if any(row)
        ]
    finally:
        workbook.close()


@pytest.fixture(scope="module")
def results():
    """Collect one row per test and save them all when the module finishes."""
    rows = []
    yield rows
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Results"
    sheet.append(["Test Case ID", "Username", "Expected", "Actual", "Status"])
    for row in rows:
        sheet.append(row)
    for column, width in zip("ABCDE", (16, 16, 30, 30, 10)):
        sheet.column_dimensions[column].width = width
    RESULTS_FILE.parent.mkdir(exist_ok=True)
    workbook.save(RESULTS_FILE)


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.mark.parametrize("case_id,username,password,expected", load_cases())
def test_login(request, driver, results, case_id, username, password, expected):
    wait = WebDriverWait(driver, 10)
    driver.get(request.config.getoption("--login-url"))
    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "submit").click()

    def outcome(browser):
        if "logged-in-successfully" in browser.current_url:
            return "Logged in"
        errors = browser.find_elements(By.ID, "error")
        return errors[0].text if errors and errors[0].is_displayed() else False

    actual = wait.until(outcome)
    results.append([case_id, username, expected, actual,
                    "PASS" if actual == expected else "FAIL"])

    assert actual == expected
