def test_register(client):
    response = client.post(
        "/api/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "testpass123"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["username"] == "testuser"
    assert "id" in data


def test_register_duplicate_email(client):
    client.post(
        "/api/auth/register",
        json={"email": "dupe@example.com", "username": "user1", "password": "testpass123"},
    )
    response = client.post(
        "/api/auth/register",
        json={"email": "dupe@example.com", "username": "user2", "password": "testpass123"},
    )
    assert response.status_code == 400


def test_login(client):
    client.post(
        "/api/auth/register",
        json={"email": "login@example.com", "username": "loginuser", "password": "testpass123"},
    )
    response = client.post(
        "/api/auth/login",
        json={"email": "login@example.com", "password": "testpass123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={"email": "wrong@example.com", "username": "wronguser", "password": "testpass123"},
    )
    response = client.post(
        "/api/auth/login",
        json={"email": "wrong@example.com", "password": "wrongpassword"},
    )
    assert response.status_code == 401


def test_get_current_user(client):
    client.post(
        "/api/auth/register",
        json={"email": "me@example.com", "username": "meuser", "password": "testpass123"},
    )
    login_response = client.post(
        "/api/auth/login",
        json={"email": "me@example.com", "password": "testpass123"},
    )
    token = login_response.json()["access_token"]

    response = client.get("/api/users/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["email"] == "me@example.com"


def test_get_current_user_unauthorized(client):
    response = client.get("/api/users/me")
    assert response.status_code == 401
