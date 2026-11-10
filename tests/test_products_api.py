import pytest


def test_create_product_success(client, editor_headers):
    payload = {
        "sku": "ICE-101",
        "name": "First Ice Bath",
        "price": 129.99,
        "stock": 5,
    }

    response = client.post(
        "/products",
        json=payload,
        headers=editor_headers,
    )

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert isinstance(data["id"], int)
    assert data["sku"] == payload["sku"]
    assert data["name"] == payload["name"]
    assert data["price"] == payload["price"]
    assert data["stock"] == payload["stock"]


def test_get_product_success(client, editor_headers):
    payload = {
        "sku": "ICE-101",
        "name": "First Ice Bath",
        "price": 129.99,
        "stock": 5,
    }

    # Arrange: create a product
    post_response = client.post(
        "/products",
        json=payload,
        headers=editor_headers,
    )
    assert post_response.status_code == 201

    product_id = post_response.json()["id"]

    # Act: retrieve stored products
    response = client.get("/products")

    # Assert: verify retrieval and stored values
    assert response.status_code == 200

    products_list = response.json()

    assert isinstance(products_list, list)
    assert len(products_list) == 1

    stored_product = products_list[0]

    assert stored_product["id"] == product_id
    assert stored_product["sku"] == payload["sku"]
    assert stored_product["name"] == payload["name"]
    assert stored_product["price"] == payload["price"]
    assert stored_product["stock"] == payload["stock"]


def test_create_product_duplicate_sku(client, editor_headers):
    first_payload = {
        "sku": "ICE-101",
        "name": "First Ice Bath",
        "price": 129.99,
        "stock": 5,
    }

    first_post_response = client.post(
        url="/products",
        json=first_payload,
        headers=editor_headers,
    )
    assert first_post_response.status_code == 201
    initial_product = first_post_response.json()

    assert "id" in initial_product
    assert isinstance(initial_product["id"], int)
    assert initial_product["sku"] == first_payload["sku"]
    assert initial_product["name"] == first_payload["name"]
    assert initial_product["price"] == first_payload["price"]
    assert initial_product["stock"] == first_payload["stock"]

    get_response = client.get(url="/products")
    assert get_response.status_code == 200
    products_list = get_response.json()
    assert products_list == [initial_product]
    products_count = len(products_list)

    second_payload = {
        "sku": "ICE-101",
        "name": "Second Ice Bath",
        "price": 249.99,
        "stock": 20,
    }

    second_post_response = client.post(
        url="/products",
        json=second_payload,
        headers=editor_headers,
    )
    assert second_post_response.status_code == 409

    duplicate_product_response = second_post_response.json()
    assert duplicate_product_response == {
        "detail": "SKU 'ICE-101' already exists"
    }

    second_get_response = client.get(url="/products")
    assert second_get_response.status_code == 200
    second_products_list = second_get_response.json()

    assert len(second_products_list) == products_count
    assert second_products_list == products_list


def test_create_product_missing_name(client, editor_headers):
    payload = {
        "sku": "ICE-101",
        "price": 129.99,
        "stock": 5,
    }

    response = client.post(
        url="/products",
        json=payload,
        headers=editor_headers,
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "name"]

    get_response = client.get(url="/products")

    assert get_response.status_code == 200
    assert get_response.json() == []


def test_create_product_empty_sku(client, editor_headers):
    payload = {
        "sku": "",
        "name": "First Ice Bath",
        "price": 129.99,
        "stock": 5
    }

    response = client.post(
        url="/products",
        json=payload,
        headers=editor_headers,
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "sku"]

    get_response = client.get(url="/products")

    assert get_response.status_code == 200
    assert get_response.json() == []


def test_create_product_zero_price(client, editor_headers):
    payload = {
        "sku": "ICE-101",
        "name": "First Ice Bath",
        "price": 0,
        "stock": 5,
    }

    response = client.post(
        url="/products",
        json=payload,
        headers=editor_headers,
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "price"]

    get_response = client.get(url="/products")

    assert get_response.status_code == 200
    assert get_response.json() == []


@pytest.mark.parametrize(
    "invalid_stock",
    [-1, 2.5],
)
def test_create_product_invalid_stock(client, invalid_stock, editor_headers):
    payload = {
        "sku": "ICE-101",
        "name": "First Ice Bath",
        "price": 129.99,
        "stock": invalid_stock
    }

    response = client.post(
        url="/products",
        json=payload,
        headers=editor_headers,
    )

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "stock"]

    get_response = client.get(url="/products")

    assert get_response.status_code == 200
    assert get_response.json() == []


def test_create_product_without_token_returns_401(client):
    payload = {
        "sku": "AUTH-101",
        "name": "Test Product",
        "price": 25.99,
        "stock": 5,
    }

    initial_get_response = client.get(url="/products")
    assert initial_get_response.status_code == 200

    post_response = client.post(url="/products", json=payload)
    assert post_response.status_code == 401

    last_get_response = client.get(url="/products")
    assert last_get_response.status_code == 200
    assert last_get_response.json() == initial_get_response.json()


def test_create_product_invalid_token_returns_401(client):
    headers = {
        "Authorization": "Bearer invalid-demo-token"
    }

    payload = {
        "sku": "AUTH-101",
        "name": "Test Product",
        "price": 25.99,
        "stock": 5,
    }

    initial_get_response = client.get(url="/products")
    assert initial_get_response.status_code == 200

    post_response = client.post(url="/products", json=payload, headers=headers)
    assert post_response.status_code == 401

    final_get_response = client.get(url="/products")
    assert final_get_response.status_code == 200
    assert final_get_response.json() == initial_get_response.json()


def test_create_product_viewer_returns_403(client):
    headers = {
        "Authorization": "Bearer demo-viewer-token"
    }

    payload = {
        "sku": "AUTH-101",
        "name": "Test Product",
        "price": 25.99,
        "stock": 5,
    }

    initial_get_response = client.get(url="/products")
    assert initial_get_response.status_code == 200

    post_response = client.post(url="/products", headers=headers, json=payload)
    assert post_response.status_code == 403

    final_get_response = client.get(url="/products")
    assert final_get_response.status_code == 200
    assert final_get_response.json() == initial_get_response.json()


def test_get_nonexistent_product_returns_404(client):
    headers = {
        "Authorization": "Bearer demo-editor-token"
    }

    payload = {
        "sku": "AUTH-101",
        "name": "Test Product",
        "price": 25.99,
        "stock": 5,
    }

    valid_product_response = client.post(url="/products", headers=headers, json=payload)
    assert valid_product_response.status_code == 201
    valid_product_id = valid_product_response.json()["id"]

    valid_get_response = client.get(url=f"/products/{valid_product_id}")
    assert valid_get_response.status_code == 200
    assert valid_get_response.json()["id"] == valid_product_id

    invalid_get_response = client.get(url="/products/9999")
    assert invalid_get_response.status_code == 404
    assert invalid_get_response.json() == {"detail": "Product not found"}
