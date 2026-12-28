"""Command line options shared by the API and UI tests."""
import pytest
import requests

def pytest_addoption(parser):
    parser.addoption("--api-url", default="https://jsonplaceholder.typicode.com",
                     help="Address of the API under test.")
    parser.addoption("--login-url",
                     default="https://practicetestautomation.com/practice-test-login/",
                     help="Address of the login page under test.")
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window.")
    parser.addoption("--ollama-model",help = "Ask this local Ollama model to explain failures.")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    report = (yield).get_result()
    model = item.config.getoption("--ollama-model")
    if not (model and report.when == "call" and report.failed):
        return
    prompt = ("A pytest test failed. In under 5 lines, give the likely cause "
              "and what to check next.\n\n" + report.longreprtext[-4000:])
    
    try:
        reply = requests.post("http://localhost:11434/api/generate",json = {"moedl": model, "prompt": prompt, "stream": False},
                              timeout=120)
        reply.raise_for_status()
        report.sections.append(("Ollama analysis", reply.json()["response"]))
    except requests.RequestException as error:
        report.sections.append(("Ollama analysis",f"Skipped: {error}"))
        