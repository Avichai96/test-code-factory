"""Tests for the text routes."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_slug() -> None:
    response = client.post("/text/slug", json={"text": "Hello, World!"})
    assert response.json() == {"slug": "hello-world"}


def test_word_count() -> None:
    response = client.post("/text/word-count", json={"text": "one two  three"})
    assert response.json() == {"words": 3}


def test_palindrome() -> None:
    response = client.post(
        "/text/palindrome", json={"text": "A man, a plan, a canal: Panama"}
    )
    assert response.json() == {"palindrome": True}


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}
