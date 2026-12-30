# QA API Automation Assessment

Python API automation project for the [Restful Booker API](https://restful-booker.herokuapp.com) using **pytest** and **Requests**.

## Coverage

- Authentication token generation using the assessment's demo credentials.
- PATCH request without a token is expected to be rejected with HTTP 403.
- Booking creation and retrieval with assertions for all booking fields and data types.
- Booking price calculation using nightly rate × number of nights, including 89.95 × 4 = 359.80.
- Placeholder price rule: a total price of `9999` is treated as a placeholder.

## Project structure

```text
qa-api-automation/
├── README.md
├── requirements.txt
├── pytest.ini
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── helpers.py
    ├── test_booking_api.py
    └── test_rules.py
```

## Setup

Python 3.9 or newer is recommended.

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install dependencies and run the tests:

```bash
python -m pip install -r requirements.txt
pytest
```

## Notes and risks

- Each API test creates its own booking rather than relying on fixed booking IDs.
- The tests depend on the public demo service at `https://restful-booker.herokuapp.com`; network availability and service behaviour are outside this project's control.
- The demo API may reset or clear booking data.
- The unauthenticated PATCH test expects HTTP 403; update this assertion if the API contract changes.
- The project has not been claimed as passing against a live API. Run `pytest` in an environment with network access to verify it.
- The placeholder-price rule is explicitly defined as `totalprice == 9999`.
