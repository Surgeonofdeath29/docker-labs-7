def test_get_users_empty(client):
    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert response.json() == []


def test_create_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Ivan", "age": 25, "male": True}
    )

    assert response.status_code == 201
    assert isinstance(response.json(), int)


def test_get_existed_user(client):
    create_response = client.post(
        "/api/v1/users/",
        json={"name": "Ivan", "age": 25, "male": True}
    )
    user_id = create_response.json()

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 200
    assert response.json() == {
        "id": user_id,
        "name": "Ivan",
        "age": 25,
        "male": True
    }


def test_get_unexisted_user(client):
    response = client.get("/api/v1/users/999")

    assert response.status_code == 404


def test_update_user(client):
    create_response = client.post(
        "/api/v1/users/",
        json={"name": "Ivan", "age": 25, "male": True}
    )
    user_id = create_response.json()

    response = client.put(
        f"/api/v1/users/{user_id}",
        json={"name": "Petr", "age": 30}
    )

    assert response.status_code == 204

    updated_response = client.get(f"/api/v1/users/{user_id}")

    assert updated_response.json() == {
        "id": user_id,
        "name": "Petr",
        "age": 30,
        "male": True
    }


def test_delete_user(client):
    create_response = client.post(
        "/api/v1/users/",
        json={"name": "Ivan", "age": 25, "male": True}
    )
    user_id = create_response.json()

    response = client.delete(f"/api/v1/users/{user_id}")

    assert response.status_code == 204

    get_response = client.get(f"/api/v1/users/{user_id}")

    assert get_response.status_code == 404


