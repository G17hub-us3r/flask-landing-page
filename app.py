"""Flask application entry point for the Meridian landing page."""

import os
import re
from typing import Any

from flask import Flask, Response, jsonify, render_template, request

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MAX_NAME_LENGTH = 100
MAX_EMAIL_LENGTH = 254
MAX_MESSAGE_LENGTH = 1000


def _validate_contact_payload(payload: Any) -> tuple[dict[str, str] | None, str | None]:
    """Validate and normalize incoming contact form JSON payload."""
    if not isinstance(payload, dict):
        return None, "Request body must be a JSON object."

    name = payload.get("name")
    email = payload.get("email")
    message = payload.get("message", "")

    if not isinstance(name, str) or not name.strip():
        return None, "Please enter your name."
    if not isinstance(email, str) or not email.strip():
        return None, "Please enter a valid email address."
    if not isinstance(message, str):
        return None, "Message must be a text string."

    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_message = message.strip()

    if len(clean_name) > MAX_NAME_LENGTH:
        return None, f"Name must be {MAX_NAME_LENGTH} characters or fewer."
    if len(clean_email) > MAX_EMAIL_LENGTH or not EMAIL_PATTERN.match(clean_email):
        return None, "Please enter a valid email address."
    if len(clean_message) > MAX_MESSAGE_LENGTH:
        return None, f"Message must be {MAX_MESSAGE_LENGTH} characters or fewer."

    return {
        "name": clean_name,
        "email": clean_email,
        "message": clean_message,
    }, None


def create_app() -> Flask:
    """Create and configure the Flask application instance."""
    flask_app = Flask(__name__)

    @flask_app.get("/")
    def index() -> str:
        """Render the main landing page."""
        return render_template("index.html")

    @flask_app.get("/health")
    def health() -> tuple[Response, int]:
        """Expose a lightweight health check endpoint."""
        return jsonify({"status": "ok", "service": "flask-landing-page"}), 200

    @flask_app.post("/api/contact")
    def api_contact() -> tuple[Response, int]:
        """Validate and acknowledge a landing page contact/early-access request."""
        payload = request.get_json(silent=True)
        cleaned, error = _validate_contact_payload(payload)
        if error or cleaned is None:
            return jsonify({"error": error or "Invalid request."}), 400

        return jsonify(
            {
                "status": "received",
                "name": cleaned["name"],
                "email": cleaned["email"],
                "message": (
                    f"Thanks, {cleaned['name']}! "
                    f"We've received your request for {cleaned['email']}."
                ),
            }
        ), 201

    return flask_app


app = create_app()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    debug_mode = os.getenv("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
