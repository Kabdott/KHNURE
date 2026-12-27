import pytest
from LB3 import app, items


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def auth():
    return {"Authorization": "Basic S2FiZG90OjEyMzEyMw=="}

def test_items_without_auth(client):
    response = client.get("/items")
    assert response.status_code == 401
    assert response.get_json() == {"message": "Ви не авторизовані"}


def test_get_items_with_auth(client):
    response = client.get("/items", headers=auth())
    assert response.status_code == 200
    assert "1" in response.get_json()
    assert response.get_json()["1"]["name"] == "Phone"


def test_post_item_with_auth(client):
    response = client.post(
        "/items",
        headers=auth(),
        json={"name": "Tablet", "price": 700, "color": "Gray"},
    )
    assert response.status_code == 201
    assert response.get_json() == {"name": "Tablet", "price": 700, "color": "Gray"}

def test_auth_wrong_password(client):
    response = client.get(
        "/items",
        headers={"Authorization": "Basic S2FiZG90Ondyb25n"},
    )
    assert response.status_code == 401


