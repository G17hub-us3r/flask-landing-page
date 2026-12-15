# Flask Landing Page

A responsive, accessible landing page web application built with **Python** and **Flask**, featuring a modular frontend (`templates/` and `static/`), a contact/waitlist JSON endpoint, a `/health` probe, and automated `pytest` tests.

## Project Structure

- `app.py`: Flask application factory, routes (`/`, `/health`, `/api/contact`), and input validation.
- `templates/index.html`: Semantic HTML5 landing page template.
- `static/css/styles.css`: Responsive layout, design tokens, and accessible contrast styling.
- `static/js/main.js`: Mobile navigation toggle, interactive FAQ state, and form submission handler.
- `static/img/favicon.svg`: Vector brand icon.
- `tests/test_app.py`: Automated route and API validation tests using `pytest`.
- `pyproject.toml`: Pytest configuration (`pythonpath` and `testpaths`).
- `Dockerfile` & `.dockerignore`: Simple `python:3.12-slim` container setup exposing port `5000`.
- `stack.yml`: Docker Swarm stack definition with Traefik HTTPS routing (`alvaro.byronrm.com`).
- `.github/workflows/ci-cd.yml`: GitHub Actions CI/CD pipeline (`pytest`, GHCR image build/push, SCP `stack.yml`, and Swarm stack deploy via SSH).
- `requirements.txt`: Pinned Python dependencies (`Flask==3.1.3`, `pytest==9.2.0`).

## Local Setup

```bash
cd flask-landing-page
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the App

```bash
source .venv/bin/activate
python app.py
```

Open `http://localhost:5000` in your browser. You can override the port with the `PORT` environment variable:

```bash
PORT=8080 python app.py
```

## Running Tests

```bash
source .venv/bin/activate
pytest -v
```

## Docker

```bash
docker build -t flask-landing-page .
docker run --rm -p 5000:5000 flask-landing-page
```
