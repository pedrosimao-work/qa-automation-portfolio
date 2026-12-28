# QA Automation Portfolio

[![QA Practice Tests](https://github.com/pedrosimao-work/qa-automation-portfolio/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/pedrosimao-work/qa-automation-portfolio/actions/workflows/tests.yml)

Automated tests for a small product catalogue, written in Python with pytest. The suite checks price validation, API access rules and database integrity. Everything runs locally without an external server, database or credentials.

## What the tests verify

| Area | Scenarios | Tests |
| --- | --- | --- |
| [Price validation](tests/test_price_validation.py) | Minimum price, decimal precision, invalid input, exception messages, Decimal return values and file isolation | 17 |
| [Products API](tests/test_products_api.py) | Product creation and retrieval, duplicate SKUs, invalid payloads, missing or invalid tokens, insufficient permissions and missing products | 12 |
| [SQLite database](tests/test_products_database.py) | Filtering, ordering, counts, unique IDs, rejected inserts and fixture isolation | 8 |

The API tests use FastAPI's `TestClient` with an in-memory product list and demo tokens. The SQLite tests exercise a separate in-memory database. They do not verify persistence through the API.

## Run the suite

From the repository root, create a virtual environment with Python 3.11.

**Windows PowerShell**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS or Linux**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

Install the dependencies and run all tests.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

To run one area, select its module.

```bash
python -m pytest -v tests/test_price_validation.py
python -m pytest -v tests/test_products_api.py
python -m pytest -v tests/test_products_database.py
```

## Example of a database integrity check

The duplicate-ID test tries to insert a laptop using the keyboard's ID. It expects SQLite to raise `IntegrityError`, then checks that six rows remain and that every field of the keyboard record is unchanged. Checking the count alone would miss a replacement.

The [database fixture](tests/conftest.py) creates a fresh database for each test. To check isolation, run the insertion test immediately before the initial-state test. The second test should find six products and no row with ID 7.

```bash
python -m pytest -v tests/test_products_database.py::test_insert_product_with_unique_id tests/test_products_database.py::test_products_database_starts_clean
```

## Continuous integration

The [GitHub Actions workflow](.github/workflows/tests.yml) installs the pinned dependencies and runs the full suite on Ubuntu with Python 3.11 for pushes and pull requests. [View workflow runs](https://github.com/pedrosimao-work/qa-automation-portfolio/actions/workflows/tests.yml).

## Planned work

- Verify SQL joins, updates, deletes and transaction rollback.
- Extend API tests to check the effects of rejected changes on stored data.
- Add browser tests with Playwright.
