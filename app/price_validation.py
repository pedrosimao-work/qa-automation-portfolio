from decimal import Decimal, InvalidOperation


def validate_price(raw_price: str) -> Decimal:
    """Validate a product price or raise ValueError."""
    if not raw_price or raw_price.strip() == "":
        raise ValueError("Enter a valid price")


    try:
        validated_price = Decimal(raw_price)
    except InvalidOperation:
        raise ValueError("Enter a valid price")

    if validated_price <= 0:
        raise ValueError("Enter a valid price")

    if "." in raw_price and len(raw_price.split(".")[1]) > 2:
        raise ValueError("Enter a valid price")

    return validated_price
