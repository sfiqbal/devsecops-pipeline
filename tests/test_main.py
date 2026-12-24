import pytest
from fastapi.testclient import TestClient

from app.main import app, notes

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_notes():
    notes.clear()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "broken"}


def test_create_and_read_note():
    created = client.post("/notes", json={"text": "hello"})
    assert created.status_code == 201
    assert created.json() == {"id": 1, "text": "hello"}
    assert client.get("/notes/1").json() == created.json()


def test_missing_note_returns_404():
    assert client.get("/notes/999").status_code == 404


@pytest.mark.parametrize("text", ["", "x" * 501])
def test_invalid_note_is_rejected(text):
    assert client.post("/notes", json={"text": text}).status_code == 422
