
# Platform Configuration Management

## Purpose

Platform configuration is separated from application
code to support reproducible deployments across
different environments.

## Configuration Files

- `.env.example`: Version-controlled configuration template.
- `.env`: Private local configuration, excluded from Git.

Initialize local configuration from the repository root:

```bash
cp .env.example .env
```

## Supported Settings

| Setting | Default | Description |
|---------|---------|-------------|
| PLATFORM_ENV | development | Deployment environment |
| APP_PORT | 8000 | Application listening port |
| LOG_LEVEL | DEBUG | Application logging verbosity |

## Configuration Precedence

1. Process environment variables take highest precedence.
2. Values from the selected configuration file are used otherwise.

The validator rejects missing, unknown, duplicate,
or invalid settings.

The file format supports simple KEY=VALUE entries,
blank lines, and full-line comments.

## Validation

Validate the committed template:

```bash
make config-check
```

Validate local configuration:

```bash
make config-check CONFIG_FILE=.env
```

Run configuration unit tests:

```bash
make test-config
```

Run all platform validation checks:

```bash
make validate
```

## Security Principles

- Never commit credentials or sensitive configuration.
- Environment variables are not a dedicated secrets store.
- Do not execute untrusted configuration as shell code.
- Use dedicated secret-management services in production.

## Current Scope

Configuration validation is implemented locally.
Runtime application configuration and cloud integration
will be introduced in subsequent project phases.

## Future Integrations

- Terraform input variables
- Kubernetes ConfigMaps
- Kubernetes Secrets
- Helm values
- AWS Systems Manager Parameter Store
- AWS Secrets Manager
- GitHub Actions environments
