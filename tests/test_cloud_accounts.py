
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to FinOps360"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_application_info():
    response = client.get("/api/v1/info")

    assert response.status_code == 200
    assert response.json()["application"] == "FinOps360"


def test_get_cloud_accounts():
    response = client.get("/api/v1/cloud-accounts/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_cloud_account_validation():
    response = client.post(
        "/api/v1/cloud-accounts/",
        json={
            "account_name": "A",
            "provider": "AWS",
            "account_identifier": "AWS-TEST-100",
            "region": "ap-south-1"
        }
    )

    assert response.status_code == 422

