# Automation Testing Projects

A collection of Python automation testing projects covering Selenium UI testing,
REST API testing, pytest, regular expressions, Excel-driven test data, and
GitHub Actions.

## Projects

| Project | Description | Stack |
|---|---|---|
| [API Testing Basics](API-Testing-Basics/) | REST API CRUD tests and Excel-driven UI login tests | Python, pytest, requests, Selenium |
| [Python Regex and API Testing](Python-Regex-And-API-Testing/) | Regex examples and a pytest suite for a local Flask banking API | Python, pytest, Flask |
| [Sauce Demo Selenium Framework](Sauce-Demo-Selenium-Framework/) | Page Object Model Selenium framework for an e-commerce demo site | Python, Selenium, pytest, openpyxl |

## Prerequisites

- Python 3.10 or later
- Google Chrome for Selenium projects
- `pip`

## Getting Started

Clone the repository and enter the project you want to run:

```bash
git clone https://github.com/SPRANAV0/Automation-Testing-Projects.git
cd Automation-Testing-Projects

cd Sauce-Demo-Selenium-Framework
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

For Windows, activate the virtual environment with:

```powershell
.venv\Scripts\activate
```

The steps are the same for the other projects; change to that project's
directory and install its `requirements.txt` before running `pytest`.

## Running Tests

### API Testing Basics

```bash
cd API-Testing-Basics
pip install -r requirements.txt
pytest
pytest api_tests
pytest ui_tests
pytest --headless
```

### Python Regex and API Testing

```bash
cd Python-Regex-And-API-Testing
pip install -r requirements.txt
python regex_examples/01_re_match.py
pytest
```

### Sauce Demo Selenium Framework

```bash
cd Sauce-Demo-Selenium-Framework
pip install -r requirements.txt
pytest
pytest --headless
pytest -m login
pytest -m checkout
```

## Repository Structure

```text
Automation-Testing-Projects/
├── API-Testing-Basics/
├── Python-Regex-And-API-Testing/
└── Sauce-Demo-Selenium-Framework/
```

Each project has its own README with setup instructions, test coverage, and
project-specific commands.

## License

Each project is available under the [MIT License](API-Testing-Basics/LICENSE),
as indicated by the license files in the project directories.
