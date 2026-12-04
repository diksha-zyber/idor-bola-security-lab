
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_user_a_can_access_own_record():
    response = client.get(
        "/api/students/101",
        headers={"Authorization": "Bearer token-user-a"}
    )

    assert response.status_code == 200
    assert response.json()["student"]["id"] == 101


def test_user_a_cannot_access_user_b_record():
    response = client.get(
        "/api/students/104",
        headers={"Authorization": "Bearer token-user-a"}
    )

    assert response.status_code == 403


def test_user_b_can_access_own_record():
    response = client.get(
        "/api/students/104",
        headers={"Authorization": "Bearer token-user-b"}
    )

    assert response.status_code == 200
    assert response.json()["student"]["id"] == 104


def test_user_b_cannot_access_user_a_record():
    response = client.get(
        "/api/students/101",
        headers={"Authorization": "Bearer token-user-b"}
    )

    assert response.status_code == 403
def test_access_without_token():
    response = client.get("/api/students/101")

    assert response.status_code == 401


def test_access_with_invalid_token():
    response = client.get(
        "/api/students/101",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401


def test_access_nonexistent_student():
    response = client.get(
        "/api/students/999",
        headers={"Authorization": "Bearer token-user-a"}
    )

    assert response.status_code == 404