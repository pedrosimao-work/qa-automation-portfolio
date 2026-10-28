from collections.abc import Iterator
from pathlib import Path

import pytest


@pytest.fixture
def price_file(tmp_path: Path) -> Iterator[Path]:
    file_path = tmp_path / "price.txt"
    file_path.write_text("19.99", encoding="utf-8")

    yield file_path

    file_path.unlink()


@pytest.fixture
def raw_price(price_file: Path) -> str:
    # TODO: Read and return the file contents.
    return price_file.read_text(encoding="utf-8")
