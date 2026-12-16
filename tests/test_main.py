
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_view_employees():
    response = client.get("/employees")
    assert response.status_code == 200


def test_add_employee():
    employee = {
        "emp_id": 999,
        "name": "Test User",
        "department": "IT",
        "salary": 30000
    }

    response = client.post("/employees", json=employee)

    assert response.status_code == 201
    assert response.json()["employee"]["name"] == "Test User"


def test_search_employee():
    response = client.get("/employees/999")

    assert response.status_code == 200
    assert response.json()["name"] == "Test User"


def test_update_employee():
    employee = {
        "name": "Updated User",
        "department": "Development",
        "salary": 40000
    }

    response = client.put("/employees/999", json=employee)

    assert response.status_code == 200


def test_delete_employee():
    response = client.delete("/employees/999")

    assert response.status_code == 200


def test_search_nonexistent_employee():
    response = client.get("/employees/999")

    assert response.status_code == 404
