from app import app


def test_index():
    response = app.test_client().get("/")
    data = response.get_json()
    assert response.status_code == 200
    assert data["message"] == "Hello DevSecOps"
    assert data["pod"]


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
