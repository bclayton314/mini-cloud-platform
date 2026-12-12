
# Continuous Integration

## Purpose

The Mini Cloud Platform uses GitHub Actions to
automatically validate repository changes.

Continuous integration provides early feedback
and helps prevent invalid changes from entering
the main development branch.

## Workflow

Workflow definition:

.github/workflows/ci.yml

The workflow executes on:

- Pushes to the main branch.
- Pull requests targeting the main branch.
- Manual workflow dispatch.

## Execution Environment

- GitHub-hosted Ubuntu 24.04 runner.
- GNU Make.
- Python 3.
- ShellCheck.
- No AWS credentials required.

## Validation Stages

1. Check out the repository.
2. Install CI dependencies.
3. Display environment information.
4. Validate Bash script syntax.
5. Perform ShellCheck static analysis.
6. Validate platform configuration.
7. Execute configuration unit tests.

## Local Reproduction

Run the same CI validation locally:

```bash
make ci
```

Run complete local environment validation:

```bash
make validate
```

## Troubleshooting

When a workflow fails:

1. Open the GitHub Actions tab.
2. Select the failed workflow run.
3. Identify the failed job and step.
4. Inspect the relevant error messages.
5. Reproduce the failure locally.
6. Correct the underlying issue.
7. Validate, commit and push the correction.

## Security Principles

- Use least-privilege workflow permissions.
- Avoid exposing deployment credentials.
- Do not commit sensitive configuration.
- Minimize unnecessary dependencies.
- Review external actions and their versions.

## Current Scope

The workflow implements continuous integration.

Automated deployments, container builds,
infrastructure provisioning and GitOps will
be introduced in subsequent project phases.
