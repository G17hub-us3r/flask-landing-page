"""Route and API validation tests for the Flask landing page application."""

import pytest

from app import MAX_MESSAGE_LENGTH, MAX_NAME_LENGTH, create_app


@pytest.fixture()
def client():
    """Provide a configured Flask test client."""
    test_app = create_app()
    test_app.config["TESTING"] = True
    with test_app.test_client() as test_client:
        yield test_client


def test_index_renders_landing_page(client) -> None:
    """Verify GET / returns the landing page HTML with key sections."""
    response = client.get("/")
    assert response.status_code == 200
    assert b"Meridian" in response.data
    assert b"static/css/styles.css" in response.data
    assert b"static/js/main.js" in response.data
    assert b'id="contact-form"' in response.data


def test_static_assets_served(client) -> None:
    """Verify stylesheet, script, and favicon are served cleanly."""
    for asset_path in (
        "/static/css/styles.css",
        "/static/js/main.js",
        "/static/img/favicon.svg",
    ):
        response = client.get(asset_path)
        assert response.status_code == 200


def test_health_endpoint(client) -> None:
    """Verify GET /health reports service health."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok", "service": "flask-landing-page"}


def test_contact_submission_valid(client) -> None:
    """Verify POST /api/contact accepts and normalizes a valid payload."""
    response = client.post(
        "/api/contact",
        json={
            "name": "  Alex Rivera  ",
            "email": "  ALEX@Company.com ",
            "message": "Interested in early access.",
        },
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["status"] == "received"
    assert data["name"] == "Alex Rivera"
    assert data["email"] == "alex@company.com"
    assert "Alex Rivera" in data["message"]


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"name": "   ", "email": "alex@company.com"},
        {"name": "Alex", "email": "not-an-email"},
        {"name": "Alex", "email": ""},
        {"name": "A" * (MAX_NAME_LENGTH + 1), "email": "alex@company.com"},
        {"name": "Alex", "email": "alex@company.com", "message": 123},
        {
            "name": "Alex",
            "email": "alex@company.com",
            "message": "x" * (MAX_MESSAGE_LENGTH + 1),
        },
    ],
)
def test_contact_submission_invalid_payloads(client, payload: dict) -> None:
    """Verify POST /api/contact rejects malformed or out-of-bounds payloads."""
    response = client.post("/api/contact", json=payload)
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_contact_submission_requires_json_object(client) -> None:
    """Verify POST /api/contact rejects non-JSON or non-object payloads."""
    response = client.post("/api/contact", data="plain text", content_type="text/plain")
    assert response.status_code == 400
    assert "error" in response.get_json()
