# Python Regex and API Testing

Two things in one repository:

1. **Regex examples:** 21 short, standalone Python scripts.
2. **Banking API tests:** a demo Flask API with an automated pytest suite.

## Setup

You need Python 3.10 or later.

```bash
git clone https://github.com/<your-username>/python-regex-and-api-testing.git
cd python-regex-and-api-testing
pip install -r requirements.txt
```

## Regex examples

The examples need only the standard library.

```bash
python regex_examples/01_re_match.py
```

| File | Topic |
|---|---|
| [01_re_match.py](regex_examples/01_re_match.py) | `re.match` |
| [02_re_search.py](regex_examples/02_re_search.py) | `re.search` |
| [03_re_findall.py](regex_examples/03_re_findall.py) | `re.findall` |
| [04_re_sub.py](regex_examples/04_re_sub.py) | `re.sub` |
| [05_re_split.py](regex_examples/05_re_split.py) | `re.split` |
| [06_dot_character.py](regex_examples/06_dot_character.py) | Dot character |
| [07_plus_quantifier.py](regex_examples/07_plus_quantifier.py) | `+` quantifier |
| [08_asterisk_quantifier.py](regex_examples/08_asterisk_quantifier.py) | `*` quantifier |
| [09_curly_braces_quantifier.py](regex_examples/09_curly_braces_quantifier.py) | `{n}` quantifier |
| [10_extract_numbers.py](regex_examples/10_extract_numbers.py) | Extract numbers |
| [11_extract_words.py](regex_examples/11_extract_words.py) | Extract words |
| [12_extract_uppercase_letters.py](regex_examples/12_extract_uppercase_letters.py) | Extract uppercase letters |
| [13_word_boundary.py](regex_examples/13_word_boundary.py) | Word boundary |
| [14_validate_phone_number.py](regex_examples/14_validate_phone_number.py) | Validate a phone number |
| [15_validate_email.py](regex_examples/15_validate_email.py) | Validate an email |
| [16_validate_password.py](regex_examples/16_validate_password.py) | Validate a password |
| [17_capturing_groups.py](regex_examples/17_capturing_groups.py) | Capturing groups |
| [18_greedy_and_non_greedy.py](regex_examples/18_greedy_and_non_greedy.py) | Greedy and non-greedy matching |
| [19_regex_flags.py](regex_examples/19_regex_flags.py) | Flags |
| [20_validate_transaction_id.py](regex_examples/20_validate_transaction_id.py) | Validate a transaction ID |
| [21_extract_http_error_codes.py](regex_examples/21_extract_http_error_codes.py) | Extract HTTP error codes from logs |

## Banking API tests

```bash
pytest
```

The tests start the API on a free local port, so you don't need to run the server first.

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/login` | POST | Log in and get a token |
| `/api/accounts/<id>/balance` | GET | Account balance |
| `/api/beneficiaries` | GET, POST | List and add beneficiaries |
| `/api/beneficiaries/<id>` | DELETE | Delete a beneficiary |
| `/api/transfers` | POST | Transfer money |
| `/api/transactions` | GET | Transaction history |

The tests cover login, authorisation, beneficiary handling and transfer validation (invalid amounts, insufficient balance, unknown beneficiary).

To try the API by hand, run `python banking_api/bank_app.py`. It listens on `http://127.0.0.1:5001`.

The username, password and token in the code are made-up demo values. The app keeps data in memory and is for practice only.

## License

[MIT](LICENSE)
