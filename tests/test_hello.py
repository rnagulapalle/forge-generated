"""Tests for the GET /hello endpoint."""

from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_hello_returns_200() -> None:
    """GET /hello should return HTTP 200."""
    response = client.get("/hello")
    assert response.status_code == 200


def test_hello_returns_json_message() -> None:
    """GET /hello should return {"message": "hello"} as JSON body."""
    response = client.get("/hello")
    assert response.json() == {"message": "hello"}


def test_hello_content_type_is_json() -> None:
    """GET /hello response Content-Type should be application/json."""
    response = client.get("/hello")
    assert "application/json" in response.headers["content-type"]


def test_hello_post_not_allowed() -> None:
    """POST /hello should return 405 Method Not Allowed."""
    response = client.post("/hello")
    assert response.status_code == 405


def test_hello_put_not_allowed() -> None:
    """PUT /hello should return 405 Method Not Allowed."""
    response = client.put("/hello")
    assert response.status_code == 405


def test_hello_delete_not_allowed() -> None:
    """DELETE /hello should return 405 Method Not Allowed."""
    response = client.delete("/hello")
    assert response.status_code == 405


def test_hello_with_query_params() -> None:
    """GET /hello with query parameters should still return 200 with the same body."""
    response = client.get("/hello?foo=bar&baz=1")
    assert response.status_code == 200
    assert response.json() == {"message": "hello"}


def test_hello_patch_not_allowed() -> None:
    """PATCH /hello should return 405 Method Not Allowed."""
    response = client.patch("/hello")
    assert response.status_code == 405
