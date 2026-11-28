from fastapi.testclient import TestClient

from app.main import app, DASHBOARD_MESSAGE

# TestClient lets us call our FastAPI app in tests without starting a real server.
client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_api_message():
    response = client.get("/api/message")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["message"] == DASHBOARD_MESSAGE


def test_home_page_contains_message():
    response = client.get("/")
    assert response.status_code == 200
    assert "My Simple CI/CD Dashboard" in response.text
    assert DASHBOARD_MESSAGE in response.text
