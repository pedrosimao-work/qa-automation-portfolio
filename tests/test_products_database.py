import sqlite3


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
) -> None :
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


def test_count_all_products(
        products_db: sqlite3.Connection
) -> None:
    products_count = products_db.execute(
        "SELECT COUNT(*) AS total FROM products",
    ).fetchone()["total"]

    assert products_count == 6


def test_count_inactive_products(
        products_db: sqlite3.Connection
) -> None:
    inactive_products_count = products_db.execute(
        "SELECT COUNT(*) AS total FROM products WHERE active = ?",
        (0,),
    ).fetchone()["total"]

    assert inactive_products_count == 2
