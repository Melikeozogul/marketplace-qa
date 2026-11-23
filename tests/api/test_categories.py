import pytest

from config.endpoints import CATEGORIES, PRODUCTS_BY_CATEGORY


@pytest.mark.api
def test_get_categories(api_client):

    # Arrange
    # API istemcisi fixture üzerinden hazır geliyor.

    # Act
    response = api_client.get(CATEGORIES)

    # Assert
    assert response.status_code == 200

    categories = response.json()

    assert isinstance(categories, list)

from config.endpoints import CATEGORIES


def test_get_categories(api_client):
    response = api_client.get(CATEGORIES)

    assert response.status_code == 200

    categories = response.json()

    assert isinstance(categories, list)
    assert len(categories) > 0

    first_category = categories[0]

    assert "slug" in first_category
    assert "name" in first_category
    assert "url" in first_category

from config.endpoints import CATEGORIES, PRODUCTS_BY_CATEGORY


def test_get_products_by_category(api_client):
    # Önce mevcut kategorileri al
    categories_response = api_client.get(CATEGORIES)
    assert categories_response.status_code == 200

    categories = categories_response.json()
    category_slug = categories[0]["slug"]

    # İlk kategorideki ürünleri getir
    response = api_client.get(
        PRODUCTS_BY_CATEGORY.format(category=category_slug)
    )

    assert response.status_code == 200

    data = response.json()

    assert "products" in data
    assert len(data["products"]) > 0

    for product in data["products"]:
        assert product["category"] == category_slug