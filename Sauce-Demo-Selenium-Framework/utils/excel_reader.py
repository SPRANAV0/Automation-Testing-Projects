"""Turns rows of the Excel test data into pytest parameters."""
from pathlib import Path

import pytest
from openpyxl import load_workbook

DATA_FILE = Path(__file__).resolve().parent.parent / "test_data" / "sauce_demo_test_data.xlsx"


def load_cases(sheet_name):
    """Return one pytest.param per row, using the Test Case ID as the test name.

    Each case is a dict keyed by the column headers. Empty cells become "".
    """
    workbook = load_workbook(DATA_FILE, read_only=True, data_only=True)
    try:
        rows = workbook[sheet_name].iter_rows(values_only=True)
        headers = next(rows)
        cases = [
            {key: "" if value is None else str(value) for key, value in zip(headers, row)}
            for row in rows
            if any(row)
        ]
    finally:
        workbook.close()
    return [pytest.param(case, id=case["Test Case ID"]) for case in cases]
