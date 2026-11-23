import pytest

from config.endpoints import (
    PRODUCTS,
    PRODUCT_SEARCH,
    PRODUCT_DETAIL,
    PRODUCT_ADD
)

@pytest.mark.api
def test_get_products(api_client):

    # 1. API'ye istek gönder
    response = api_client.get(PRODUCTS)

    # 2. Status code kontrolü
    assert response.status_code == 200

    # 3. Response verisini al
    data = response.json()

    # 4. Ürün listesi var mı?
    assert "products" in data

    # 5. Ürün listesi gerçekten liste mi?
    assert isinstance(data["products"], list)

    # 6. Ürün geliyor mu?
    assert len(data["products"]) > 0

    # 7. Sayfalama bilgileri var mı?
    assert "total" in data
    assert "limit" in data
    assert "skip" in data

    # 8. İlk ürünün gerekli alanlarını kontrol et
    first_product = data["products"][0]

    assert "id" in first_product
    assert "title" in first_product
    assert "price" in first_product

@pytest.mark.api
def test_search_products(api_client):

    # Arrange: Arama kelimesini belirle
    search_term = "phone"

    # Act: API'ye arama isteği gönder
    response = api_client.get(
        PRODUCT_SEARCH,
        params={"q": search_term}
    )

    # Assert: Sonucu kontrol et
    assert response.status_code == 200

    data = response.json()

    assert "products" in data
    assert isinstance(data["products"], list)
    assert data["total"] > 0

@pytest.mark.api
def test_get_product_detail(api_client):

    # Arrange
    product_id = 1

    # Act
    endpoint = PRODUCT_DETAIL.format(
        product_id=product_id
    )

    response = api_client.get(endpoint)

    # Assert
    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id
    assert "title" in data
    assert "price" in data
    assert "description" in data

    assert isinstance(data["price"], (int, float))

@pytest.mark.api
def test_get_nonexistent_product(api_client):

    # Arrange
    product_id = 999999

    # Act
    endpoint = PRODUCT_DETAIL.format(
        product_id=product_id
    )

    response = api_client.get(endpoint)

    # Assert
    assert response.status_code == 404

@pytest.mark.api
def test_add_product(api_client):

    # Arrange: Oluşturulacak ürün
    payload = {
        "title": "QA Test Laptop",
        "price": 1500,
        "description": "Test için oluşturulan ürün",
        "category": "laptops"
    }

    # Act: POST isteği gönder
    response = api_client.post(
        PRODUCT_ADD,
        json=payload
    )

    # Assert: Sonucu doğrula
    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["title"] == payload["title"]
    assert data["price"] == payload["price"]

@pytest.mark.api
def test_update_product_with_put(api_client):

    # Arrange
    product_id = 1

    payload = {
        "title": "Updated Laptop",
        "description": "Updated description",
        "price": 2000,
        "category": "laptops"
    }

    # Act
    endpoint = PRODUCT_DETAIL.format(
        product_id=product_id
    )

    response = api_client.put(
        endpoint,
        json=payload
    )

    # Assert
    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id
    assert data["title"] == payload["title"]
    assert data["price"] == payload["price"]

@pytest.mark.api
def test_update_product_with_patch(api_client):

    # Arrange
    product_id = 1

    payload = {
        "title": "New Product Title"
    }

    # Act
    endpoint = PRODUCT_DETAIL.format(
        product_id=product_id
    )

    response = api_client.patch(
        endpoint,
        json=payload
    )

    # Assert
    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id
    assert data["title"] == payload["title"]

def test_delete_product(api_client):
    response = api_client.delete(
        PRODUCT_DETAIL.format(product_id=1)
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["isDeleted"] is True
    assert "deletedOn" in data