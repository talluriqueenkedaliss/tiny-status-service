
from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "running"

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_ready():
    client = app.test_client()
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json["status"] == "ready"

def test_config():
    client = app.test_client()
    response = client.get("/config")
    assert response.status_code == 200
    assert response.json["service"] == "tiny-status-service"
