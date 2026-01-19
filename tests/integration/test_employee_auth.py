import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

def get_token(client):
    response = client.post(
        "/api/auth/login",
        json={"username": "tester"}
    )
    return response.get_json()["token"]

def test_create_employee_unauthorized(client):
    response = client.post(
        "/api/employees/",
        json={
            "name": "Unauthorized",
            "email": "unauth@corp.com"
        }
    )
    assert response.status_code == 401

def test_list_employees(client):
    token = get_token(client)
    response = client.get(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200


def test_create_employee_authorized(client):
    token = get_token(client)

    response = client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Authorized User",
            "email": "auth@corp.com",
            "department": "HR",
            "role": "Manager"
        }
    )

    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Authorized User"

def test_get_invalid_employee_id(client):
    token = get_token(client)

    response = client.get(
        "/api/employees/999/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404
