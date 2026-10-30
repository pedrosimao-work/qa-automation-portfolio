import pytest

from decimal import Decimal
from pathlib import Path

from app.price_validation import validate_price


def test_validate_price_accepts_valid_price():
    actual_result = validate_price("19.99")
    expected_result = Decimal("19.99")

    assert expected_result == actual_result


def test_validate_price_rejects_negative_price():
    with pytest.raises(ValueError, match="Enter a valid price"):
        validate_price("-10.50")


def test_validate_price_rejects_comma_separator():
    with pytest.raises(ValueError, match="Enter a valid price"):
        validate_price("19,99")


def test_validate_price_using_fixture(raw_price, expected_valid_price):
    actual_result = validate_price(raw_price)
    expected_result = expected_valid_price

    assert expected_result == actual_result


@pytest.mark.parametrize(
    ("raw_price", "expected"),
    [
        ("5", Decimal("5")),
        ("0.01", Decimal("0.01")),
        ("19.99", Decimal("19.99")),
        ("100", Decimal("100")),
    ]
)
def test_validate_price_accepts_valid_values(raw_price, expected):
    assert validate_price(raw_price) == expected


@pytest.mark.parametrize(
    "raw_price",
    ["0", "-0.01", "12.999", "abc", "19,99"],
)
def test_validate_price_rejects_invalid_values(raw_price):
    with pytest.raises(ValueError, match="Enter a valid price"):
        validate_price(raw_price)


def test_price_file_mutation_is_isolated(price_file: Path):
    initial_content = price_file.read_text(encoding="utf-8")
    expected_content = "19.99"
    assert expected_content == initial_content

    price_file.write_text("99.99", encoding="utf-8")
    modified_content = price_file.read_text(encoding="utf-8")
    expected_content = "99.99"
    assert expected_content == modified_content


def test_price_file_starts_clean(price_file: Path):
    assert price_file.read_text(encoding="utf-8") == "19.99"
