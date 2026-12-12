# Mini Cloud Platform — Command Reference
Cumulative edition: Steps 1–5 (December 2026)

Commands run in Ubuntu unless marked PowerShell. Replace example paths and versions as needed. Commands that install software or modify system state should be reviewed first.

## Step 1 — Environment and Git
| Command | Purpose |
|---|---|
| `wsl --status` (PowerShell) | Show WSL configuration. |
| `wsl --list --verbose` (PowerShell) | List distributions, running states and WSL versions. |
| `wsl --version` (PowerShell) | Display WSL component versions. |
| `wsl --install -d Ubuntu` (PowerShell) | Install Ubuntu. |
| `wsl --set-default Ubuntu` (PowerShell) | Set the default distribution. |
| `wsl -d Ubuntu --cd ~` (PowerShell) | Enter Ubuntu in its home directory. |
| `wsl --shutdown` (PowerShell) | Stop all WSL distributions; interrupts running workloads. |
| `exit` | Leave the current shell. |
| `cd ~`, `cd ~/projects/mini-cloud-platform` | Navigate to home or project. |
| `pwd` | Print current working directory. |
| `uname -a`, `uname -sr`, `uname -m` | Show system information, kernel and architecture. |
| `cat /etc/os-release` | Identify Linux distribution. |
| `whoami`, `id` | Identify user and group memberships. |
| `mkdir -p path` | Create directories including missing parents. |
| `touch path` | Create empty file or update timestamps. |
| `nano FILE` | Edit a file in the terminal. |
| `code .` | Open current directory in VS Code; use WSL extension inside Ubuntu. |
| `ls -la` | List files, including hidden entries and metadata. |
| `ls -l /usr/bin/docker /usr/local/bin/docker` | Inspect Docker executable locations and symlinks. |
| `ls -l /var/run/docker.sock` | Inspect Docker Unix socket and permissions. |
| `ls -la /mnt/wsl/docker-desktop/` | Inspect Docker Desktop's shared resources. |
| `ls -l /mnt/wsl/docker-desktop/cli-tools/usr/bin/docker` | Inspect the shared Linux Docker binary. |
| `find . -maxdepth 3 -not -path './.git*'` | List repository entries to limited depth, excluding matching Git paths from output. |
| `command -v docker` | Show selected executable or shell command. |
| `type -a docker` | Show all shell resolutions of Docker. |
| `echo "$PATH" \| tr ':' '\n'` | Print PATH entries on separate lines. |
| `hash -r` | Clear Bash executable cache. |
| `docker --version` | Print Docker client version. |
| `docker version` | Show client and server versions. |
| `docker compose version` | Verify Compose plugin. |
| `docker context ls` | Inspect Docker contexts and endpoints. |
| `docker info` | Inspect engine configuration and connectivity. |
| `docker run --rm hello-world` | Run a test container and remove it when done. May pull an image. |
| `git --version` | Show Git version. |
| `git init -b main` | Initialize repository on main. |
| `git add .` | Stage current changes; inspect before committing. |
| `git status` | Show working tree and staging status. |
| `git commit -m "message"` | Commit staged changes. |
| `git log --oneline` | Show compact commit history. |

## Step 2 — Toolchain
| Command | Purpose |
|---|---|
| `sudo apt update` | Refresh package indexes. |
| `apt list --upgradable` | List available upgrades. |
| `sudo apt upgrade -y` | Upgrade packages without removing installed packages. |
| `sudo apt full-upgrade` | Upgrade with dependency changes that can remove packages; review carefully. |
| `sudo apt install -y PACKAGE` | Install packages and dependencies. |
| `sudo apt autoremove` | Remove unused automatically installed dependencies; review first. |
| `sudo apt clean` | Clear cached package archives. |
| `curl -fLO URL` | Fail on HTTP errors, follow redirects, save remote filename. |
| `curl -fsSL URL` | Fail on HTTP errors, quiet progress, show errors, follow redirects. |
| `curl -fL URL -o FILE` | Download into specified file. |
| `wget URL` | Download a file. |
| `grep PATTERN FILE` | Select matching lines. |
| `sha256sum -c FILE` | Verify files against expected hashes; signatures provide stronger provenance. |
| `unzip -q ARCHIVE` | Quietly extract ZIP archive. |
| `unzip -o ARCHIVE` | Extract and overwrite existing files. |
| `sudo install -m 0755 SOURCE /usr/local/bin/NAME` | Install executable with owner write and world read/execute permissions. |
| `sudo ./aws/install` | Execute extracted official AWS CLI installer. |
| `terraform version` | Display Terraform version. |
| `aws --version` | Display AWS CLI version. |
| `kubectl version --client` | Verify Kubernetes client without a cluster. |
| `kind version` | Verify kind. |
| `kind get clusters` | List local kind clusters. |
| `helm version` | Verify Helm. |
| `less FILE` | Read a file interactively; q exits. |
| `chmod 700 FILE` | Give only owner read/write/execute permissions. |
| `chmod +x FILE` | Add execute permission according to mode rules. |
| `bash -n FILE` | Parse Bash script without running it. |
| `shellcheck FILE` | Statically analyze shell script. |
| `./scripts/verify-toolchain.sh` | Run project verification checks. |
| `echo $?` | Print immediate preceding command's exit status. |
| `COMMAND > FILE 2>&1` | Overwrite file with standard output and standard error. |
| `docker info --format '{{.ServerVersion}}'` | Query engine version using Go template. |
| `python3 --version`, `jq --version`, `make --version`, `curl --version`, `shellcheck --version` | Verify supporting tools. |
| `tree` | Visualize directory hierarchy. |
| `git diff --cached --stat` | Summarize staged changes. |
| `git log --oneline -5` | Show five most recent commits. |

## Step 3 — Make workflows
| Command | Purpose |
|---|---|
| `make`, `make help` | Display documented targets. |
| `make info` | Display project and environment details. |
| `make verify` | Run toolchain verification. |
| `make lint` | Run Bash syntax checks and ShellCheck. |
| `make validate` | Run lint and verification prerequisites. |
| `make status` | Inspect Git, Docker and kind state. |
| `make -n validate` | Preview recipes without normally executing them (recursive make and some expansion-time operations are exceptions). |
| `git status --short --branch` | Show compact status and current branch. |
| `docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'` | List running containers with selected fields. |
| `awk 'BEGIN {FS = ":.*## "} ...'` | Process structured text; our Makefile uses it to generate help. |
| `git diff` | Show unstaged tracked changes. |
| `git diff --cached` | Review staged changes before committing. |

## Shell syntax reference
- `#!/usr/bin/env bash`: select Bash through PATH.
- `set -u`: error on unset variable expansion; `set -o pipefail`: report failure in a pipeline.
- `local`, `shift`, `"$@"`: function-local variables, positional argument shift, preserve argument boundaries.
- `printf`, `((...))`: formatted output and arithmetic evaluation.
- `exit 0`, `exit 1`: success and failure.
- `$(command)`: command substitution in Bash; Make uses similar syntax for variables, so recipes escape dollars as `$$`.
- `&&`: run next command only if preceding command succeeds.


## Step 3 follow-up — Lint incident and GitHub publication
| Command | Purpose |
|---|---|
| `head -n 5 scripts/verify-toolchain.sh` | Inspect the first five lines; the shebang must occupy line one. |
| `git ls-files` | List tracked files for a pre-publication review. |
| `git branch --show-current` | Display current branch. |
| `git remote -v` | Inspect remote fetch and push URLs. |
| `git remote add origin https://github.com/YOUR_USERNAME/mini-cloud-platform.git` | Associate the local repository with GitHub. |
| `git push -u origin main` | Push main and set upstream tracking. |
| `git push` | Publish subsequent commits to the configured upstream. |

## Step 4 — Configuration and environment management
| Command | Purpose |
|---|---|
| `cp .env.example .env` | Initialize private local configuration from a tracked template; overwrites destination if it exists. |
| `git check-ignore .env` | Confirm local configuration is ignored. |
| `python3 scripts/validate_config.py --file .env.example` | Validate the tracked example configuration. |
| `python3 scripts/validate_config.py --file .env` | Validate local configuration. |
| `APP_PORT=9000 python3 scripts/validate_config.py --file .env` | Supply a process-scoped environment override. |
| `APP_PORT=70000 python3 scripts/validate_config.py --file .env` | Deliberately test rejection of an invalid port. |
| `python3 -m unittest discover -s tests -p test_config.py -v` | Discover and run configuration unit tests verbosely. |
| `make config-check` | Validate the default tracked configuration template. |
| `make config-check CONFIG_FILE=.env` | Validate the private local configuration. |
| `make test-config` | Run configuration unit tests. |
| `make validate` | Run lint, toolchain, configuration and configuration tests after Step 4. |
| `git diff --cached --check` | Check staged changes for whitespace errors. |

## Step 5 — Foundational continuous integration
| Command | Purpose |
|---|---|
| `make ci` | Run portable lint, configuration validation and configuration tests without local infrastructure checks. |
| `make -n ci` | Preview CI recipes without normally executing them. |
| `sudo apt-get update` | Refresh runner package metadata. |
| `sudo apt-get install -y --no-install-recommends make shellcheck python3` | Install CI prerequisites without optional recommended packages. |
| `git switch -c ci/verify-failure` | Create and switch to a temporary branch for a controlled CI failure experiment. |
| `git push -u origin ci/verify-failure` | Publish the experiment branch and set its upstream. |
| `git switch main` | Return to the main branch. |
| `git branch -D ci/verify-failure` | Force-delete the local disposable experiment branch; only use after confirming its changes are unwanted. |
| `git push origin --delete ci/verify-failure` | Delete the remote experiment branch. |
| `git diff -- scripts/verify-toolchain.sh` | Inspect unstaged changes to the verification script, including mode changes. |
| `git diff --ignore-space-at-eol -- scripts/verify-toolchain.sh` | Ignore end-of-line whitespace differences when investigating changes. |

GitHub Actions: inspect the Actions tab, select a workflow run and expand the failed step to examine logs. The workflow uses push, pull_request and workflow_dispatch events; no cloud credentials are required.
