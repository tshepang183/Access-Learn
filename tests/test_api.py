from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_get_courses():
    response = client.get("/api/courses")
    assert response.status_code == 200
