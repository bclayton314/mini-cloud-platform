
# Application Runtime

## Configuration

The Platform API consumes validated configuration
through an immutable Settings data class.

Configuration precedence:

1. Process environment variables.
2. Selected configuration file.

Start with the default configuration:

    make run-api

Start with private local configuration:

    make run-api CONFIG_FILE=.env

Override configuration at runtime:

    APP_PORT=9000 LOG_LEVEL=INFO make run-api

Invalid configuration prevents application startup.

## Health Endpoints

| Endpoint | Purpose |
|----------|---------|
| /health | Basic service health |
| /live | Application liveness |
| /ready | Application readiness |

The readiness endpoint returns HTTP 503 when
the application is marked as not ready.

## Structured Logging

Application logs are emitted as JSON to stdout.

Log fields include:

- UTC timestamp
- Severity level
- Service name
- Logger name
- Event message
- Deployment environment
- HTTP method
- Route template
- Response status code
- Request duration in milliseconds

Request bodies, authorization headers and query
strings are not included in request logs.

## Application Lifecycle

1. Validate runtime configuration.
2. Initialize structured logging.
3. Mark the application ready.
4. Process incoming HTTP requests.
5. Mark the application not ready during shutdown.
6. Record the application shutdown event.

## Validation

    make test-api
    make ci
    make validate

## Current Limitations

- Readiness reflects local application state.
- External dependency checks are not yet implemented.
- Centralized log collection is not yet implemented.
- Request middleware logs completed responses.
- Uvicorn server logs retain their standard format.
- The local server binds to the loopback interface.

## Future Integrations

- Kubernetes liveness and readiness probes
- Kubernetes ConfigMaps
- AWS CloudWatch
- Prometheus metrics
- Centralized logging
- Distributed tracing
