# Tiny Status Service – Architecture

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
     +----------+----------+
     |          |          |
     v          v          v
     /        /health    /ready
   Home      Health     Readiness
   Status    Check      Check
                           |
                           v
                    Dependency Status

                /config
                   |
                   v
           Configuration Details
```

## 3. Components

- Python: Main programming language.
- Flask: REST API framework.
- Home (/): Displays welcome message and service status.
- Health (/health): Reports application health.
- Ready (/ready): Reports application readiness.
- Config (/config): Displays application configuration.

## 4. Configuration

- Application name: tiny-status-service
- Environment: APP_ENV
- Default environment: development
- Dependency file: data/dependency.txt
- Local Docker port: 5000
- Render port: Dynamically assigned using PORT
- Debug mode: False

## 5. Expected HTTP Responses

| Endpoint | HTTP Status |
|---|---|
| / | 200 OK |
| /health | 200 OK |
| /ready | 200 OK when ready |
| /config | 200 OK |

## 6. Technology Stack

- Python 3.12
- Flask 3.1.3
- Gunicorn
- Docker
- GitHub Actions
- Render

## 7. Deployment

The application is packaged into a Docker image and deployed on Render.

GitHub is used for source code management and GitHub Actions is used for automated testing.

The application uses a dynamic PORT environment variable for cloud deployment.
