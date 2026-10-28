import pytest

from decimal import Decimal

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


def test_validate_price_using_fixture(raw_price):
    actual_result = validate_price(raw_price)
    expected_result = Decimal("19.99")

    assert expected_result == actual_result