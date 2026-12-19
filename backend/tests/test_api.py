import os

# Fake settings for the test. Port 9 has nothing listening, so "search is down."
os.environ.setdefault("MEILI_URL", "http://127.0.0.1:9")
os.environ.setdefault("MEILI_SEARCH_KEY", "test-key")

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_search_rejects_empty_query():
    response = client.get("/search", params={"q": ""})
    assert response.status_code == 422


def test_search_returns_502_when_meilisearch_is_down():
    response = client.get("/search", params={"q": "docker"})
    assert response.status_code == 502
    assert response.json() == {"detail": "Search is unavailable"}
