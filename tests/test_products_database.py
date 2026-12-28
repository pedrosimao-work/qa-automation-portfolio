import sqlite3

import pytest


def test_get_product_by_id(
        products_db: sqlite3.Connection
) -> None:
    product = products_db.execute(
        "SELECT id, name, price_cents, active FROM products WHERE id = ?",
        (2,),
    ).fetchone()

    assert product is not None
    assert product["id"] == 2
    assert product["name"] == "Mouse"
    assert product["price_cents"] == 1999
    assert product["active"] == 1


def test_get_active_product_names(
        products_db: sqlite3.Connection
) -> None:
    active_products = products_db.execute(
        "SELECT name FROM products WHERE active = ?",
        (1,),
    ).fetchall()

    names = [item["name"] for item in active_products]

    assert sorted(names) == sorted(["Keyboard", "Mouse", "Monitor", "Headset"])


def test_get_products_below_40_euros(
        products_db: sqlite3.Connection
) -> None:
    products_under_40 = products_db.execute(
        "SELECT name FROM products WHERE price_cents < ?",
        (4000,)
    ).fetchall()

    names = [item["name"] for item in products_under_40]

    assert sorted(names) == sorted(["Mouse", "Webcam", "USB Cable"])


def test_get_products_ordered_by_price_ascending(
        products_db: sqlite3.Connection
) -> None:
    products = products_db.execute(
        "SELECT name, price_cents FROM products ORDER BY price_cents ASC",
    ).fetchall()

    products_asc_price = [(item['name'], item['price_cents']) for item in products]

    assert products_asc_price == [
        ("USB Cable", 999),
        ("Mouse", 1999),
        ("Webcam", 3999),
        ("Keyboard", 4999),
        ("Headset", 7999),
        ("Monitor", 15999),
    ]


def test_products_database_starts_clean(
        products_db: sqlite3.Connection
) -> None:
    products_count = products_db.execute(
        "SELECT COUNT(*) AS total FROM products",
    ).fetchone()["total"]

    assert products_count == 6

    id_7_product = products_db.execute(
        "SELECT id FROM products WHERE id = ?",
        (7,),
    ).fetchone()

    assert id_7_product is None


def test_count_inactive_products(
        products_db: sqlite3.Connection
) -> None:
    inactive_products_count = products_db.execute(
        "SELECT COUNT(*) AS total FROM products WHERE active = ?",
        (0,),
    ).fetchone()["total"]

    assert inactive_products_count == 2


def test_insert_product_with_unique_id(
        products_db: sqlite3.Connection
) -> None:
    with products_db:
        products_db.execute(
            """
            INSERT INTO products (id, name, price_cents, active)
            VALUES (?, ?, ?, ?)
            """,
            (7, 'Charger', 1999, 1),
        )

    row = products_db.execute(
        "SELECT id, name, price_cents, active FROM products WHERE id = ?",
        (7,),
    ).fetchone()

    assert row is not None
    assert tuple(row) == (7, "Charger", 1999, 1)

    products_count = products_db.execute(
        "SELECT COUNT(*) AS total FROM products",
    ).fetchone()["total"]

    assert products_count == 7


def test_insert_product_rejects_duplicate_id(
        products_db: sqlite3.Connection
) -> None:
    with pytest.raises(sqlite3.IntegrityError):
        with products_db:
            products_db.execute(
                """
                INSERT INTO products (id, name, price_cents, active)
                VALUES (?, ?, ?, ?)
                """,
                (1, "Laptop", 20999, 1),
            )

    products_count = products_db.execute(
        "SELECT COUNT(*) AS total FROM products"
    ).fetchone()["total"]

    assert products_count == 6

    original_product = products_db.execute(
        "SELECT id, name, price_cents, active FROM products WHERE id = ?",
        (1,),
    ).fetchone()

    assert original_product is not None
    assert tuple(original_product) == (1, "Keyboard", 4999, 1)
