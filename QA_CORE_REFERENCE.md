# QA Core Reference

## 1. ISTQB Terminology

## 2. Manual Testing

## 3. Pytest

### 3.1. assert

- Used to verify that an actual result matches the expected result.
- If the assertion evaluates to `True`, the check passes.
- If it evaluates to `False`, pytest reports a failure.
- Assertions should verify meaningful behaviour to avoid false positives.

Example:

```python
assert actual == expected
```

### 3.2. pytest.raises

- Used to verify that a specific exception is raised.
- The test fails if the expected exception is not raised.
- Useful for testing invalid inputs and error handling.

Example:

```python
with pytest.raises(ValueError):
    # Call the function expected to raise ValueError.
```

### 3.3. Test Discovery

- Pytest automatically discovers tests following its naming conventions.
- Test files should be named `test_*.py` or `*_test.py`.
- Test functions should start with `test_`.
- Tests can be collected without executing them.

Command:

```powershell
python -m pytest --collect-only -q
```

### 3.4. Test Naming Conventions

- Use descriptive names that explain the behaviour being tested.
- Start test function names with `test_`.
- Prefer names that describe the expected outcome.
- Each test should have a clear purpose.

Examples:

```python
test_validate_price_accepts_valid_price
test_validate_price_rejects_negative_price
```

### 3.5. SQLite Database Testing

- Use an in-memory SQLite database for isolated database tests.
- Use function-scoped fixtures to provide fresh data for each test.
- Use `yield` to provide the connection and `close()` for teardown.
- Use parameterized queries with `?` placeholders.
- Use `sqlite3.Row` to access columns by name.

```python
connection = sqlite3.connect(":memory:")
connection.row_factory = sqlite3.Row
```

#### SQL execution and retrieval

| Method | Purpose |
|---|---|
| `execute()` | Execute a single SQL statement |
| `executescript()` | Execute multiple SQL statements |
| `fetchone()` | Retrieve one row or None |
| `fetchall()` | Retrieve all remaining rows |
| `close()` | Close the connection |

#### Essential SQL

| Clause / Function | Purpose |
|---|---|
| SELECT | Retrieve specified columns |
| FROM | Specify the source table |
| WHERE | Filter records |
| ORDER BY | Sort query results |
| ASC / DESC | Ascending or descending order |
| COUNT(*) | Count matching records |
| AS | Assign a column alias |

#### Database assertions

- Verify expected stored values and relevant data types.
- Use `sorted()` on both lists when order is irrelevant.
- Use direct list equality when order is required.
- Preserve duplicates when verifying complete result sets.
- SQL does not guarantee result ordering without ORDER BY.
- Include boundary values in test data when verifying filters.

```python
assert sorted(actual) == sorted(expected)
assert actual == expected  # When order matters
```

## 4. Common Commands

## 5. Lessons Learned