
# Platform Engineering Toolchain

## Development Environment

- Windows 11
- Ubuntu 26.04 LTS through WSL2
- Visual Studio Code with WSL integration
- Docker Desktop with Ubuntu integration

## Infrastructure Tools

| Tool | Responsibility |
|------|----------------|
| Terraform | Infrastructure provisioning |
| AWS CLI v2 | AWS service interaction |
| kubectl | Kubernetes resource management |
| kind | Local Kubernetes clusters |
| Helm | Kubernetes application packaging |
| Docker | Container image and runtime management |
| Git | Version control |
| Bash | Operational automation |
| Python | Application and platform development |

## Environment Verification

Run the following command from the repository root:

```bash
./scripts/verify-toolchain.sh
```

The script returns exit code 0 when all checks pass
and exit code 1 when one or more checks fail.

## Static Analysis

```bash
bash -n scripts/verify-toolchain.sh
shellcheck scripts/verify-toolchain.sh
```

## Development Principles

- Use Linux-native development tools.
- Verify tool availability before provisioning resources.
- Automate repetitive operational tasks.
- Never commit cloud credentials or Terraform state.
- Validate locally before deploying to AWS.
- Prefer reproducible infrastructure configurations.

## Known Setup Issues

### Docker Desktop WSL Integration

Symptoms:

- Docker works from Windows but fails inside Ubuntu.
- Native Linux Docker executable is missing.
- /var/run/docker.sock is missing.

Resolution:

Enable Docker Desktop WSL integration and select Ubuntu.

Verification:

```bash
command -v docker
ls -l /var/run/docker.sock
docker info
```
