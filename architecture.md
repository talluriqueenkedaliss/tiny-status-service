# Tiny Status Service - Architecture

## 1. Overview

Tiny Status Service is a lightweight REST API built using Python and Flask.

It provides four endpoints to display service information, check application health, check readiness, and view configuration details.

## 2. Architecture Flow

```text
                 Browser / API Client
                         |
                         v
                  Flask Application
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
         /              /health        /ready
      Home Status     Health Check   Readiness Check
                         |
                         v
                  Application Status

                  /config
                     |
                     v
              Configuration Details
```

## 3. Components

- **Python:** Main programming language.
- **Flask:** Web framework used to build REST API endpoints.
- **Home Endpoint (/):** Displays welcome message and service status.
- **Health Endpoint (/health):** Returns application health information.
- **Readiness Endpoint (/ready):** Returns the current readiness status.
- **Configuration Endpoint (/config):** Displays environment and debug configuration.

## 4. Configuration

- Application name: tiny-status-service
- Environment variable: APP_ENV
- Default environment: development
- Port: 5000
- Debug mode: False

## 5. Expected Responses

| Endpoint | Expected HTTP Status |
|---|---|
| / | 200 OK |
| /health | 200 OK |
| /ready | 200 OK |
| /config | 200 OK |

## 6. Technology Stack

- Python 3.12
- Flask 3.1.3
- Docker

## 7. Deployment

The application is packaged into a Docker image and runs inside a Docker container.

The container exposes port 5000 to make the API accessible to clients.