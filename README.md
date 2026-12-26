[![Tiny Status Service CI]
[![Tiny Status Service CI](https://github.com/talluriqueenkedaliss/tiny-status-service/actions/workflows/ci.yml/badge.svg)](https://github.com/talluriqueenkedaliss/tiny-status-service/actions/workflows/ci.yml)
(https://github.com/talluriqueenkedaliss/tiny-status-service/actions/workflows/ci.yml/badge.svg)](https://github.com/talluriqueenkedaliss/tiny-status-service/actions/workflows/ci.yml)
# Tiny Status Service

## Project Description
Tiny Status Service is a lightweight REST API built using Python and Flask. It provides health checks, readiness checks, and application configuration details.

## Features
- Home API
- Health API
- Readiness API
- Configuration API
- Automated testing using Pytest
- Docker containerization

## Technologies Used
- Python 3.12
- Flask 3.1.3
- Pytest
- Docker

## Project Structure
```text
tiny-status-service/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .env.example
├── .gitignore
├── README.md
├── architecture.md
├── data/
└── tests/
    └── test_app.py
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
python app.py
```

Application URL:

`http://127.0.0.1:5000`

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Home |
| GET | /health | Health check |
| GET | /ready | Readiness check |
| GET | /config | Configuration |

## Run Automated Tests

```bash
python -m pytest -v
```

Expected result: 4 tests passed.

## Docker Instructions

Build Docker image:

```bash
docker build -t tiny-status-service .
```

Run Docker container:

```bash
docker run -d --name tiny-status-container -p 5000:5000 tiny-status-service
```

Check running containers:

```bash
docker ps
```

## Docker Application URL

`http://127.0.0.1:5000`

## Project Outcome

Successfully developed and tested a Flask REST API with automated tests and Docker containerization.
## API Endpoints

| Endpoint | Description |
|---|---|
| / | Welcome message |
| /health | Checks application health |
| /ready | Checks application readiness |
| /config | Displays application configuration |
## Docker Verification

The application was successfully tested inside a Docker container.

- Container started successfully.
- Port mapping: 5000:5000
- Health endpoint: Passed
- Readiness endpoint: Passed
- Configuration endpoint: Passed
## Live Deployment

The Tiny Status Service is deployed on Render.

Live URL:
https://tiny-status-service.onrender.com

## API Endpoints

| Endpoint | Description |
|---|---|
| / | Home page |
| /health | Health status |
| /ready | Readiness status |
| /config | Application configuration |

## Deployment Platform
- Platform: Render
- Runtime: Docker
- Region: Singapore
- Status: Live

## Testing
All four API endpoints were successfully tested.