import pytest
from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to HireSense AI API"}

def test_paste_jd():
    response = client.post(
        "/api/jobs/paste",
        json={"title": "Test JD", "text": "We need a Python developer."}
    )
    assert response.status_code == 200
    assert "jd_id" in response.json()

def test_list_jobs():
    response = client.get("/api/jobs/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
