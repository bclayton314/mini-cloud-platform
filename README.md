# Mini Cloud Platform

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

### Getting Started

After installing the required toolchain, run:

```bash
make validate
```

All validation checks should pass before beginning
application development or infrastructure provisioning.

See [Toolchain Documentation](docs/toolchain.md)
for additional environment information.

## Project Status

Phase 1: Environment and foundations.
