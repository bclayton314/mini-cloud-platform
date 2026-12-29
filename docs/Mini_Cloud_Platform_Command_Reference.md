# Mini Cloud Platform — Command Reference
Cumulative edition: Steps 1–11 (December 2026)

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

## Step 6 — First FastAPI microservice
| Command | Purpose |
|---|---|
| `mkdir -p apps/platform_api` | Create the Python service directory and any missing parents. |
| `touch apps/__init__.py apps/platform_api/__init__.py` | Create package marker files without overwriting existing contents. |
| `python3 -m venv .venv` | Create an isolated Python environment. |
| `source .venv/bin/activate` | Activate the virtual environment in the current Bash shell. |
| `command -v python` | Identify the interpreter selected through PATH. |
| `python -m pip --version` | Verify pip belongs to the selected interpreter. |
| `python -m pip install --upgrade pip` | Update pip inside the selected environment. |
| `python -m pip install -r apps/platform_api/requirements.in` | Install the declared direct dependencies and resolve transitive dependencies. |
| `python -m pip check` | Check installed packages for incompatible or missing declared dependencies. |
| `python -m pip freeze > apps/platform_api/requirements.txt` | Capture installed package versions in a requirements file; this is an environment snapshot, not a universal lockfile. |
| `python -m uvicorn apps.platform_api.main:app --host 127.0.0.1 --port 8000` | Start the ASGI server using the application object in the specified module. |
| `curl -fsS http://127.0.0.1:8000/` | Request service metadata and fail on HTTP errors. |
| `curl -i http://127.0.0.1:8000/health` | Inspect HTTP response headers, status and body. |
| `curl -fsS http://127.0.0.1:8000/openapi.json` | Retrieve generated OpenAPI schema. |
| `ss -ltnp` | Inspect listening TCP sockets and process information when available. |
| `python -m unittest discover -s tests -p test_platform_api.py -v` | Run API tests verbosely with the active interpreter. |
| `deactivate` | Restore the shell's original PATH after virtual environment use. |
| `make setup-api` | Create the service virtual environment and install recorded dependencies. |
| `make run-api` | Start the local API through the standardized Make interface. |
| `make test-api` | Execute API tests using the explicit virtual environment interpreter. |
| `make ci` | Run existing portable checks plus API tests after Step 6. |
| `git check-ignore .venv/` | Confirm the virtual environment is excluded from version control. |

Operational note: Ctrl+C stops the foreground Uvicorn server. Run curl from a second terminal while the server is running. The local server binds to loopback only; Docker networking and external binding are introduced later. GitHub Actions must install the service dependencies before invoking the expanded CI target. Use the same Python minor version in CI as the environment that produced requirements.txt.

## Step 6 follow-up — Git review and shutdown

| Command | Purpose |
|---|---|
| `git add .` | Stage additions, modifications and deletions under the current directory, subject to ignore rules. Prefer explicit staging for this project. |
| `git add -A` | Stage changes throughout the repository. |
| `git add -u` | Stage changes and deletions to tracked files. |
| `git add -p` | Select individual diff hunks interactively. |
| `git diff --cached --stat` | Summarize staged file changes; check scope and unexpected files. |
| `git diff --cached --check` | Detect newly introduced whitespace errors and conflict markers; not a secret scanner. |
| `git diff --cached` | Review actual staged changes against HEAD. |
| `git diff HEAD` | Compare tracked working-tree content against HEAD. |
| `git show HEAD` | Inspect latest commit metadata and patch. |
| `git status -sb` | Compact branch and working-tree status. |
| `git restore --staged path/to/file` | Unstage a file without discarding its local changes. |
| `git restore --staged .` | Unstage changes under the current directory without discarding local edits. |
| `ss -ltnp` | Inspect listening TCP sockets; confirm the application has stopped after Ctrl+C. |
| `wsl --shutdown` (PowerShell) | Stop all WSL distributions after saving work and quitting Docker Desktop; interrupts workloads but does not delete files. |
| `wsl -d Ubuntu --cd ~` (PowerShell) | Enter Ubuntu in its Linux home directory. |
| `code .` | Open current Linux project directory in WSL-connected VS Code. |

Restart: start Docker Desktop, enter Ubuntu, open the repository, then run `git status`, `make status`, and `make validate`. Local shutdown does not stop future AWS resources.

## Step 7 — Runtime configuration, logging and probes

| Command | Purpose |
|---|---|
| `make run-api CONFIG_FILE=.env` | Start the API using private local configuration; process environment overrides file values. |
| `APP_PORT=9000 LOG_LEVEL=INFO make run-api` | Supply temporary runtime port and logging-level overrides. |
| `APP_PORT=70000 make run-api` | Intentionally reject an invalid port before binding a socket. |
| `.venv/bin/python -m apps.platform_api.run --file .env.example` | Invoke the application launcher directly using the isolated Python interpreter. |
| `curl -i http://127.0.0.1:8000/live` | Inspect liveness status and response headers. |
| `curl -i http://127.0.0.1:8000/ready` | Inspect readiness status; HTTP 503 means not ready. |
| `curl -fsS http://127.0.0.1:9000/health` | Verify the configured port is actually used. |
| `curl -i http://127.0.0.1:8000/unknown` | Generate a 404 response for logging inspection. |
| `make test-api` | Run API tests, including startup, liveness and readiness. |
| `make ci` | Execute portable configuration, lint and API checks. |
| `make validate` | Execute local toolchain and portable CI checks. |

Stop the foreground server with Ctrl+C before starting another instance on the same port. JSON application logs are written to stdout; Uvicorn lifecycle logs remain separate. Readiness is currently an in-process startup/shutdown flag, not an external dependency check. Kubernetes will consume these endpoints later.

## Step 8 — Production-oriented Docker image

Run from the repository root in Ubuntu. Match the Python minor version to Step 6 and CI. Stop the local Uvicorn server before publishing port 8000.

| Command | Purpose |
|---|---|
| `docker build --pull -f apps/platform_api/Dockerfile -t platform-api:0.2.0 .` | Build a tagged image using the repository as context; check for a newer base image. |
| `docker build --build-arg PYTHON_VERSION=3.14 -f apps/platform_api/Dockerfile -t platform-api:0.2.0 .` | Override the build-time Python minor version. |
| `docker image ls platform-api` | List local image tags and sizes. |
| `docker image history platform-api:0.2.0` | Inspect image layer history and sizes. |
| `docker image inspect --format '{{.Config.User}}' platform-api:0.2.0` | Inspect configured runtime user; expect 10001:10001. |
| `docker run -d --name platform-api -p 127.0.0.1:8000:8000 -e PLATFORM_ENV=production -e LOG_LEVEL=INFO platform-api:0.2.0` | Start a named detached container with loopback-only host port publishing and runtime configuration. |
| `docker ps --filter name=platform-api` | List matching running containers and health status. |
| `docker ps -a --filter name=platform-api` | Include stopped containers during troubleshooting. |
| `docker inspect --format '{{.State.Health.Status}}' platform-api` | Inspect Docker health status (starting, healthy, unhealthy). |
| `docker inspect --format '{{json .State.Health}}' platform-api` | Inspect health-check details and recent results. |
| `docker exec platform-api id` | Confirm actual Linux user/group IDs inside the running container. |
| `docker exec platform-api python -c 'import os; print(os.getpid(), os.getuid())'` | Inspect PID and UID of a newly executed process. |
| `docker port platform-api` | Display published port mappings. |
| `docker logs --tail 20 platform-api` | Inspect recent application and server output. |
| `docker logs -f platform-api` | Follow container output; Ctrl+C stops following, not the container. |
| `docker stop --time 10 platform-api` | Request graceful termination, with forced termination after the timeout if necessary. |
| `docker rm platform-api` | Remove the stopped named container without removing its image. |
| `docker run --rm -d --name platform-api-alt -p 127.0.0.1:9000:9000 -e APP_PORT=9000 platform-api:0.2.0` | Run the same image with an alternative internal and published port. |
| `curl -fsS http://127.0.0.1:8000/ready \| jq` | Verify HTTP readiness through the published port. |
| `make build-image` | Build the versioned Platform API image. |
| `make run-container` | Start the named local container. |
| `make container-logs` | Inspect recent container logs. |
| `make stop-container` | Gracefully stop the named container. |
| `make remove-container` | Remove the stopped named container. |

Dockerfile instructions: FROM selects base; ARG supplies build-time configuration; ENV sets defaults; WORKDIR sets working directory; RUN builds layers; COPY includes selected files; USER sets runtime identity; EXPOSE documents the intended port; HEALTHCHECK probes runtime health; exec-form CMD starts the process directly. Docker health status alone does not restart an unhealthy container. The image tag is not immutable; digest pinning and dependency separation remain future improvements. Never include private .env, credentials, or Terraform state in the build context. Keep the final !.env.example exception after broader ignore patterns.


## Step 9 — Container integration testing

| Command | Purpose |
|---|---|
| `docker create -p 127.0.0.1::8000 IMAGE` | Create a stopped container with a dynamically allocated loopback host port when started. |
| `docker start CONTAINER` | Start a previously created container. |
| `docker port CONTAINER 8000/tcp` | Discover the published host address and port. |
| `docker inspect --format '{{.State.Running}}' CONTAINER` | Verify the container process is running. |
| `docker inspect --format '{{.State.ExitCode}}' CONTAINER` | Inspect the process exit status. |
| `docker wait CONTAINER` | Wait for termination and print the container exit status. |
| `timeout 15s docker wait CONTAINER` | Bound waiting time; timeout normally returns 124 if exceeded. |
| `curl -fsS --max-time 5 URL` | Bound HTTP request time and fail on HTTP errors. |
| `curl -sS -o /dev/null -w '%{http_code}' URL` | Print HTTP status without response body. |
| `jq -e FILTER` | Return failure for false/null or no result; useful for assertions. |
| `jq -Rse FILTER` | Read raw text, slurp into one string and use result-sensitive exit status. |
| `docker exec CONTAINER id -u` | Check effective UID of a newly executed process. |
| `docker exec CONTAINER id -g` | Check effective GID of a newly executed process. |
| `docker rm -f CONTAINER` | Force-remove a specifically identified test container; do not use on unrelated workloads. |
| `trap cleanup EXIT` | Execute cleanup when the shell exits, including ordinary failures. |
| `trap 'exit 130' INT` | Convert Ctrl+C into a shell exit so cleanup runs. |
| `set -Eeuo pipefail` | Enable error propagation, unset-variable checking and pipeline failure detection. |
| `SECONDS` | Bash elapsed-time variable used for bounded polling. |
| `make test-container` | Test an existing image using the integration script. |
| `make test-container IMAGE_TAG=0.2.0` | Select the image tag to test. |
| `WAIT_SECONDS=120 make test-container` | Extend readiness and health polling deadlines. |
| `make build-image && make test-container` | Build and test the current source as a container artifact. |

The test script owns only the container IDs it creates. It preserves images and unrelated containers, prints diagnostics on failure, and uses temporary host ports. Docker health checks and HTTP readiness are distinct. A configuration failure must exit 1 and report the expected validation message. A graceful shutdown requires the shutdown log and an acceptable process exit status (0 or 143 for this launcher). EXIT traps cannot run after SIGKILL or a machine power loss.


## Step 10 — Container CI and build traceability

| Command or setting | Purpose |
|---|---|
| `git rev-parse HEAD` | Print full commit identifier for checked-out source. |
| `git rev-parse --short HEAD` | Print abbreviated commit identifier. |
| `IMAGE_TAG="sha-$(git rev-parse --short HEAD)"` | Assign a source-derived tag to a shell variable. |
| `make build-image IMAGE_TAG="$IMAGE_TAG"` | Build image under a selected tag. |
| `make test-container IMAGE_TAG="$IMAGE_TAG"` | Validate that same tagged image. |
| `docker image inspect "platform-api:$IMAGE_TAG"` | Inspect local image metadata, including ID, runtime configuration and layers. |
| `docker image history "platform-api:$IMAGE_TAG"` | Inspect build history. |
| `mkdir -p reports` | Create diagnostic report directory. |
| `make build-image 2>&1 \| tee reports/build.log` | Display combined output and save it to a report; use pipefail to preserve build failure. |
| `set -o pipefail` | Return a nonzero pipeline status when any pipeline component fails. |
| `git rev-parse HEAD > reports/source-commit.txt` | Record the checked-out revision. |
| `docker image rm "platform-api:$IMAGE_TAG"` | Remove the selected local tag when no longer needed; avoid deleting images used by workloads. |
| `needs: validate` | GitHub Actions job dependency; normally skip dependent job if prerequisite fails. |
| `shell: bash` | Explicit GitHub Actions Bash shell enables fail-fast and pipefail. |
| `if: ${{ !cancelled() }}` | Run report upload after success or failure, unless workflow cancelled. |
| `actions/upload-artifact@v4` | Preserve workflow files for download; not a container registry. |

GitHub Actions reports are available under the workflow run's Artifacts section. Source validation and container validation use independent runners. An image built in one job is not automatically present in another job. The commit tag identifies source, not necessarily identical image bytes. The CI image is not pushed to a registry in Step 10. Review reports for sensitive content before uploading them; do not log credentials.


## Step 11 — Kubernetes architecture and local kind cluster

Run from the repository root in WSL Ubuntu. Our cluster is named mini-cloud; its context is kind-mini-cloud. The project-specific kubeconfig is .kube/config (ignored by Git and sensitive). All kubectl commands below explicitly select both that file and context, rather than relying on the active global context.

| Command | Purpose |
|---|---|
| `kind version` | Inspect the installed kind version. |
| `kubectl version --client` | Inspect kubectl without contacting any cluster. |
| `kind get clusters` | List kind clusters on the selected container provider. |
| `docker info --format 'CPUs: {{.NCPU}}, Memory: {{.MemTotal}} bytes'` | Inspect Docker engine resource capacity. |
| `free -h` | Show Linux memory usage in human-readable units. |
| `install -d -m 700 .kube` | Create a private directory for cluster access configuration. |
| `git check-ignore .kube/config` | Verify kubeconfig is ignored before creating it. |
| `kind create cluster --name mini-cloud --config infrastructure/kubernetes/kind-config.yaml --kubeconfig "$PWD/.kube/config" --wait 5m` | Provision the named multi-node cluster and wait for control-plane readiness. |
| `chmod 600 .kube/config` | Restrict kubeconfig permissions to its owner. |
| `kind get nodes --name mini-cloud` | List Docker containers acting as Kubernetes nodes. |
| `docker ps --filter label=io.x-k8s.kind.cluster=mini-cloud` | Inspect only the named kind cluster's containers. |
| `kubectl --kubeconfig .kube/config config get-contexts` | Inspect contexts in the project-specific config. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud version` | Compare client and API server versions. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud cluster-info` | Display cluster endpoints. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud get --raw=/readyz` | Request API server readiness. Expect ok. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud wait --for=condition=Ready nodes --all --timeout=180s` | Wait for all cluster nodes to become Ready. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud get nodes -o wide` | Inspect node roles, status, versions, IPs and runtime. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud get pods -A -o wide` | Inspect Pods across every namespace, including placement and Pod IPs. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud -n kube-system rollout status deployment/coredns --timeout=180s` | Wait for CoreDNS deployment availability; this does not prove DNS resolution end-to-end. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud describe node mini-cloud-worker` | Inspect worker conditions, capacity, allocated resources and events. |
| `kubectl --kubeconfig .kube/config --context kind-mini-cloud get events -A --sort-by=.lastTimestamp` | Review cluster events in timestamp order where available. |
| `docker exec mini-cloud-worker crictl ps` | Inspect running CRI-managed containers on the worker node. |
| `docker network inspect kind` | Inspect kind's Docker bridge network; distinct from the Pod and Service networks. |
| `kind export logs reports/kind --name mini-cloud` | Export local node diagnostics; inspect for sensitive data and do not publish unreviewed. |
| `KUBECONFIG="$PWD/.kube/config" kind delete cluster --name mini-cloud` | Destroy only this local cluster and its workloads, including ephemeral state. |
| `make cluster-up` | Create the project cluster using its version-controlled configuration. |
| `make cluster-status` | Inspect project node and Pod status with explicit kubeconfig/context. |
| `make cluster-check` | Verify API readiness, node readiness and CoreDNS deployment rollout. |
| `make cluster-down` | Destroy the named local cluster; this is not a pause operation. |
| `make -n cluster-up` | Preview the cluster creation recipe. |

The configuration pins node image v1.37.0 by the digest published for kind v0.33.0. kubectl should be within one minor release of the API server. A control-plane node runs core control-plane components; a worker hosts application workloads. kind uses Docker containers as nodes and containerd inside them to run Kubernetes workloads. The host Docker bridge, Pod network and Service virtual IP space are distinct. API readiness, node Ready status and CoreDNS deployment availability are useful baseline checks but do not prove all workload networking paths. No application Pods are deployed in Step 11.

For shutdown in this disposable phase, run make cluster-down before quitting Docker Desktop and WSL. Deletion loses cluster-local workload state. Recreate with make cluster-up and check with make cluster-check; normal Docker images and Git source remain available. Do not include cluster-dependent targets in portable make ci or make validate yet.
