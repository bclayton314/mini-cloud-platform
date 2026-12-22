
# Container Integration Testing

## Purpose

Container integration tests validate the actual
packaged Platform API rather than only its
application source code.

## Test Script

    scripts/verify-container.sh

## Build and Test

    make build-image
    make test-container

Build and test in sequence:

    make build-image && make test-container

## Validation Coverage

The integration suite verifies:

1. Docker engine and image availability.
2. Application readiness through published ports.
3. HTTP response contracts and expected error responses.
4. Docker container health.
5. Non-root runtime identity.
6. Expected container filesystem boundaries.
7. Structured application logging.
8. Graceful application shutdown.
9. Alternative runtime configuration.
10. Rejection of invalid startup configuration.

## Test Isolation

Temporary containers are created specifically
for each test execution.

Docker dynamically assigns host ports.

Published ports are restricted to the loopback
interface.

Existing application containers are not removed
or modified by the test script.

## Cleanup

The script tracks created container IDs and
uses Bash traps to remove test resources when
execution succeeds, fails, or is interrupted
normally.

Container state and recent logs are displayed
when a test fails.

Images are retained for subsequent test runs.

## Configuration

Select an image tag:

    make test-container IMAGE_TAG=0.2.0

Increase the polling deadline:

    WAIT_SECONDS=120 make test-container

## Troubleshooting

When integration tests fail:

1. Identify the last successful check.
2. Inspect the displayed container state.
3. Review container logs.
4. Verify image configuration.
5. Reproduce the relevant failure manually.
6. Correct the underlying problem.
7. Rebuild the image and rerun the tests.

## Current Scope

Container integration tests execute locally and
within GitHub Actions.

The CI pipeline builds a commit-tagged image
and runs the same integration test script used
in the local development environment.

Diagnostic reports are uploaded as workflow artifacts.

See [CI Documentation](ci.md) for workflow details.
