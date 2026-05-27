def test_register_user(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "max@example.com",
            "password": "123456",
            "firstName": "Max",
            "lastName": "Mustermann"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["email"] == "max@example.com"


def test_login_success(client):
    # Erst registrieren
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "max@example.com",
            "password": "123456",
            "firstName": "Max",
            "lastName": "Mustermann"
        }
    )

    # Dann einloggen
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "max@example.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "max@example.com",
            "password": "123456",
            "firstName": "Max",
            "lastName": "Mustermann"
        }
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "max@example.com",
            "password": "falsch"
        }
    )

    assert response.status_code == 401


def test_protected_route(client):
    # User registrieren
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "max@example.com",
            "password": "123456",
            "firstName": "Max",
            "lastName": "Mustermann"
        }
    )

    # Login
    login = client.post(
        "/api/v1/auth/login",
        json={
            "email": "max@example.com",
            "password": "123456"
        }
    )

    token = login.json()["access_token"]

    # Geschützte Route testen
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "max@example.com"
