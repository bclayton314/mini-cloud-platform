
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

The service currently provides basic metadata and
health endpoints.

Runtime configuration, structured logging,
readiness checks, containerization, authentication
and observability will be introduced in later phases.
