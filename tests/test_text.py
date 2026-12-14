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


def test_reverse() -> None:
    response = client.post("/text/reverse", json={"text": "hello"})
    assert response.status_code == 200
    assert response.json() == {"text": "olleh"}


def test_reverse_empty() -> None:
    response = client.post("/text/reverse", json={"text": ""})
    assert response.status_code == 200
    assert response.json() == {"text": ""}


def test_reverse_unicode() -> None:
    response = client.post("/text/reverse", json={"text": "שלום ä"})
    assert response.status_code == 200
    assert response.json() == {"text": "ä םולש"}


def test_reverse_missing_text() -> None:
    response = client.post("/text/reverse", json={})
    assert response.status_code == 422


def test_upper() -> None:
    response = client.get("/text/upper", params={"text": "hello"})
    assert response.status_code == 200
    assert response.json() == {"text": "HELLO"}


def test_upper_empty() -> None:
    response = client.get("/text/upper", params={"text": ""})
    assert response.status_code == 200
    assert response.json() == {"text": ""}


def test_upper_missing_text() -> None:
    response = client.get("/text/upper")
    assert response.status_code == 422


def test_lower() -> None:
    response = client.get("/text/lower", params={"text": "HeLLo"})
    assert response.status_code == 200
    assert response.json() == {"text": "hello"}


def test_lower_empty() -> None:
    response = client.get("/text/lower", params={"text": ""})
    assert response.status_code == 200
    assert response.json() == {"text": ""}


def test_lower_missing_text() -> None:
    response = client.get("/text/lower")
    assert response.status_code == 422


def test_stats() -> None:
    response = client.get("/text/stats", params={"text": "Hello World"})
    assert response.status_code == 200
    assert response.json() == {"words": 2, "characters": 11, "lines": 1}


def test_stats_empty() -> None:
    response = client.get("/text/stats", params={"text": ""})
    assert response.status_code == 200
    assert response.json() == {"words": 0, "characters": 0, "lines": 0}


def test_stats_hebrew() -> None:
    response = client.get("/text/stats", params={"text": "שלום עולם"})
    assert response.status_code == 200
    assert response.json() == {"words": 2, "characters": 9, "lines": 1}


def test_stats_multiline() -> None:
    response = client.get(
        "/text/stats", params={"text": "one two\nthree\nfour five six"}
    )
    assert response.status_code == 200
    assert response.json() == {"words": 6, "characters": 27, "lines": 3}


def test_stats_missing_text() -> None:
    response = client.get("/text/stats")
    assert response.status_code == 422


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}
