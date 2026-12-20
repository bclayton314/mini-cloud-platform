
# Platform API Containerization

## Purpose

The Platform API is packaged as a portable Docker
image for local development and future Kubernetes
and AWS deployments.

## Image

Default image:

    platform-api:0.2.0

Dockerfile:

    apps/platform_api/Dockerfile

The repository root is used as the build context.

## Build

    make build-image

## Run

    make run-container

The application is available at:

    http://127.0.0.1:8000

## Health Endpoints

    curl -fsS http://127.0.0.1:8000/health
    curl -fsS http://127.0.0.1:8000/live
    curl -fsS http://127.0.0.1:8000/ready

Docker health status is based on the liveness endpoint.

## Logs

    make container-logs

Application logs are written to stdout as JSON.
Uvicorn server logs retain their standard format.

## Stop and Remove

    make stop-container
    make remove-container

Removing a container does not remove its image.

## Configuration

The container includes a safe configuration template.
Process environment variables override template values.

Example host port override:

    make run-container HOST_PORT=8080

## Security and Build Practices

- Slim Python base image.
- Pinned Python package versions.
- Non-root runtime user with UID 10001.
- Explicit source file copying.
- Sensitive files excluded from the build context.
- Dependency installation before source copying.
- Exec-form startup command.
- Loopback-only host port publishing for local use.

## Current Limitations

- Base image is version-tagged, not digest-pinned.
- Test dependencies are still included in the image.
- Automated vulnerability scanning is not yet implemented.
- Automated container integration tests are upcoming.
- Images are not yet published to a registry.
- Kubernetes deployment is not yet implemented.

## Integration Testing

Build and test the container image:

    make build-image && make test-container

See [Container Integration Testing](container-testing.md)
for validation coverage and troubleshooting.

## Continuous Integration

GitHub Actions automatically builds and validates
the Platform API container image.

CI images use commit-based tags for source traceability.

Images are not yet published to a container registry.

See [CI Documentation](ci.md) for additional details.
