"""Command line options shared by the API and UI tests."""


def pytest_addoption(parser):
    parser.addoption("--api-url", default="https://jsonplaceholder.typicode.com",
                     help="Address of the API under test.")
    parser.addoption("--login-url",
                     default="https://practicetestautomation.com/practice-test-login/",
                     help="Address of the login page under test.")
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window.")
