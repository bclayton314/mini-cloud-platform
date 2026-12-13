
# Platform API

## Purpose

The Platform API is the initial application workload
for the Mini Cloud Platform.

It will be used to demonstrate containerization,
Kubernetes orchestration, AWS deployments,
CI/CD, observability and reliability engineering.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- HTTPX
- unittest

## Local Setup

From the repository root:

    make setup-api

## Start the Application

    make run-api

The service listens on:

    http://127.0.0.1:8000

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | / | Service metadata |
| GET | /health | Basic service health |
| GET | /docs | Interactive API documentation |
| GET | /openapi.json | OpenAPI schema |
| GET | /live | Application liveness |
| GET | /ready | Application readiness |

## Automated Testing

Run API tests:

    make test-api

Run all CI checks:

    make ci

## Dependency Management

requirements.in declares direct dependencies.

requirements.txt records resolved dependency versions.

The Python virtual environment is stored in .venv
and excluded from version control.

## Current Limitations

Runtime configuration, structured logging,
liveness and readiness endpoints are implemented.

Containerization, external dependency checks,
authentication and centralized observability
will be introduced in later phases.

See [Application Runtime](application-runtime.md)
for runtime configuration and logging details.

## Application Runtime

The Platform API supports validated runtime
configuration, structured JSON logging, and
separate liveness and readiness endpoints.

Start with local configuration:

    make run-api CONFIG_FILE=.env

Override the application port:

    APP_PORT=9000 make run-api

See [Application Runtime Documentation](docs/application-runtime.md)
for configuration, logging and health endpoint details.
