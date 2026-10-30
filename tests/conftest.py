from collections.abc import Iterator
from pathlib import Path
from decimal import Decimal

import pytest


@pytest.fixture(scope="function")
def price_file(tmp_path: Path) -> Iterator[Path]:
    file_path = tmp_path / "price.txt"
    file_path.write_text("19.99", encoding="utf-8")

    yield file_path

    file_path.unlink()


@pytest.fixture
def raw_price(price_file: Path) -> str:
    return price_file.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def expected_valid_price():
    return Decimal("19.99")
