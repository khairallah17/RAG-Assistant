from fastapi.testclient import TestClient

from app.core.config import Settings
from main import app, get_settings

client = TestClient(app)

def get_settings_overrides():
    return Settings(creator_email="med.khairallah3@gmail.com", creator_github="khairallah17")

app.dependency_overrides[get_settings] = get_settings_overrides

def test_app():
    response = client.get("/")
    data = response.json()
    assert data == {
                "app_name": "RAG Assistant",
                "creator_email": "med.khairallah3@gmail.com",
                "creator_github": "khairallah17"
            }
