import pytest
from config.endpoints import LOGIN
from config.settings import TEST_USER_USERNAME, TEST_USER_PASSWORD
from config.endpoints import PROFILE


@pytest.mark.api
def test_login_with_valid_credentials(api_client):
    payload = {
        "username": TEST_USER_USERNAME,
        "password": TEST_USER_PASSWORD
    }

    response = api_client.post(LOGIN, json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["username"] == TEST_USER_USERNAME
    assert "accessToken" in data
    assert "refreshToken" in data


@pytest.mark.api
def test_login_with_wrong_password(api_client):
    payload = {
        "username": TEST_USER_USERNAME,
        "password": TEST_USER_PASSWORD + "_wrong"
    }

    response = api_client.post(LOGIN, json=payload)

    assert response.status_code == 400
    assert response.json()["message"] == "Invalid credentials"

from config.endpoints import PROFILE


@pytest.mark.api
def test_get_current_user_with_valid_token(api_client):
    # 1. Giriş yap
    login_response = api_client.post(
        LOGIN,
        json={
            "username": TEST_USER_USERNAME,
            "password": TEST_USER_PASSWORD
        }
    )

    assert login_response.status_code == 200

    # 2. Access token'ı al
    token = login_response.json()["accessToken"]

    # 3. Token'ı API istemcisine ekle
    api_client.set_token(token)

    # 4. Kullanıcı profilini getir
    response = api_client.get(PROFILE)

    assert response.status_code == 200

    user = response.json()

    assert user["id"] == 1
    assert user["username"] == TEST_USER_USERNAME