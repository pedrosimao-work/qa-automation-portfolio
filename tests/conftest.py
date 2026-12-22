from collections.abc import Iterator
from pathlib import Path
from decimal import Decimal

from fastapi.testclient import TestClient
from app.products_api import app, products

import pytest
import sqlite3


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


@pytest.fixture
def client():
    products.clear()
    yield TestClient(app)
    products.clear()


@pytest.fixture
def editor_headers():
    return {
        "Authorization": "Bearer demo-editor-token"
    }


@pytest.fixture
def products_db() -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row

    connection.executescript("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price_cents INTEGER NOT NULL,
            active INTEGER NOT NULL
        );

        INSERT INTO products (id, name, price_cents, active)
        VALUES
            (1, 'Keyboard', 4999, 1),
            (2, 'Mouse', 1999, 1),
            (3, 'Monitor', 15999, 1),
            (4, 'Webcam', 3999, 0),
            (5, 'Headset', 7999, 1),
            (6, 'USB Cable', 999, 0);
    """)

    yield connection

    connection.close()
