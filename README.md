# Mini Cloud Platform
[![Platform CI](https://github.com/bclayton314/mini-cloud-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/bclayton314/mini-cloud-platform/actions/workflows/ci.yml)

A miniature Internal Developer Platform designed to
demonstrate modern Cloud, DevOps, and Platform
Engineering practices.

## Objectives

- Provision reproducible cloud infrastructure.
- Deploy containerized applications to Kubernetes.
- Automate testing, building, and deployment.
- Implement infrastructure as code using Terraform.
- Monitor application and infrastructure health.
- Provide standardized developer deployment workflows.
- Practice systematic infrastructure troubleshooting.

## Technology Stack

- Linux
- Python
- Docker
- Kubernetes
- Terraform
- AWS
- GitHub Actions
- Helm
- Prometheus
- Grafana
- Argo CD

## Developer Workflows

The platform provides standardized development
and operational commands through GNU Make.

| Command | Description |
|---------|-------------|
| `make help` | List available commands |
| `make info` | Display environment information |
| `make verify` | Verify required tools |
| `make lint` | Validate shell scripts |
| `make validate` | Run all environment checks |
| `make status` | Inspect local infrastructure |
| `make config-check` | Validate platform configuration |
| `make test-config` | Run configuration unit tests |
| `make ci` | Run portable continuous integration checks |
| `make setup-api` | Install Platform API dependencies |
| `make run-api` | Start the Platform API locally |
| `make test-api` | Run automated API tests |
| `make build-image` | Build the Platform API Docker image |
| `make run-container` | Start the local API container |
| `make container-logs` | Inspect container logs |
| `make stop-container` | Gracefully stop the container |
| `make remove-container` | Remove the stopped container |
| `make test-container` | Run container integration tests |

### Getting Started

After installing the required toolchain, run:

```bash
make validate
```

All validation checks should pass before beginning
application development or infrastructure provisioning.

See [Toolchain Documentation](docs/toolchain.md)
for additional environment information.

## Configuration Management

Initialize local configuration:

```bash
cp .env.example .env
```

Validate local configuration:

```bash
make config-check CONFIG_FILE=.env
```

Run configuration tests:

```bash
make test-config
```

Configuration templates are tracked in Git.
Local configuration and sensitive values are excluded.

See [Configuration Documentation](docs/configuration.md)
for supported settings and configuration precedence.


## Continuous Integration

GitHub Actions automatically validates changes
pushed to main and pull requests targeting main.

The pipeline consists of two dependent jobs:

1. Source code and configuration validation.
2. Docker image build and container integration testing.

CI validates:

- Bash syntax and ShellCheck.
- Platform configuration.
- 18 automated Python tests.
- 10 container integration checks.

Container images are tagged with the Git commit SHA
for build traceability.

Build logs, image metadata and integration test
reports are retained as workflow artifacts.

Reproduce the validation locally:

    make ci
    make build-image
    make test-container

See [CI Documentation](docs/ci.md) for additional
workflow and troubleshooting information.


## Platform API

The Platform API is a lightweight FastAPI service
used as the initial workload for our infrastructure.

Install application dependencies:

    make setup-api

Start the service:

    make run-api

Run automated API tests:

    make test-api

Interactive API documentation is available at:

http://localhost:8000/docs

See [Platform API Documentation](docs/platform-api.md)
for additional information.

## Containerization

Build and run the Platform API using Docker:

    make build-image
    make run-container

Inspect container logs:

    make container-logs

Stop and remove the container:

    make stop-container
    make remove-container

The image runs as a non-root user and supports
runtime configuration, structured logging,
and container health checks.

See [Containerization Documentation](docs/containerization.md)
for additional information.

## Container Integration Testing

Build and validate the packaged Platform API:

    make build-image && make test-container

The integration suite verifies container
networking, HTTP responses, health checks,
runtime permissions, logging, configuration
overrides and graceful shutdown.

Temporary test containers are automatically
removed after execution.

See [Container Testing Documentation](docs/container-testing.md)
for additional information.

## Project Status

Phase 1: Environment and foundations.

- [x] Project foundation
- [x] Platform Engineering toolchain
- [x] Standardized developer workflows
- [x] Configuration and environment management
- [x] Foundational CI pipeline

Phase 2: Application and containerization.

- [x] First FastAPI microservice
- [x] Application configuration and logging
- [x] Production-oriented Docker image
- [x] Container integration and testing
- [ ] Container image CI pipeline