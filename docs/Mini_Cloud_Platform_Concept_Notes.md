# Mini Cloud Platform — Concept Review Notes
Cumulative edition: Steps 1–10 (December 2026)

## 1. Platform foundations
- Platform engineering builds reusable internal capabilities that reduce cognitive load and operational friction for application teams. An internal developer platform (IDP) combines services, automation, policies and interfaces; it need not be a web portal.
- Developer self-service allows supported operations without manual infrastructure-team intervention. Golden paths provide recommended, supported workflows with sensible defaults and guardrails.
- Developer experience (DevEx) includes discoverability, clear feedback, reliable workflows and fast onboarding. Measure actual outcomes, not merely how many tools are installed.
- Separation of concerns: application code, Terraform, Kubernetes definitions, platform services, observability, operational scripts, tests and documentation have distinct responsibilities.
- Infrastructure as Code (IaC) describes and versions infrastructure, supporting repeatability, reviews and automation. Terraform uses providers, plans, configuration and state. State may contain sensitive attributes; do not commit it. Provider lock files should generally be tracked. Remote state requires access controls, encryption and appropriate locking.
- GitOps uses version-controlled desired state and automated reconciliation. CI can test/build artifacts while a GitOps controller reconciles deployments; not every Git-based CI pipeline is GitOps.
- Local-first development reduces cloud costs and speeds experiments but cannot perfectly reproduce cloud IAM, networking or managed services.

## 2. Linux, WSL and Docker
- WSL2 runs Linux using a virtualized Linux kernel. Windows files are available under /mnt/c; native Linux project files live under /home. Native storage often gives better Linux tool performance and permission behavior.
- VS Code WSL extension provides Windows UI with a Linux-side server, terminal and development tools. `code .` opens the current folder; verify WSL indicator and `pwd`.
- PATH is an ordered list of executable search locations. WSL can include Windows paths. `command -v` and `type -a` diagnose wrong executable selection. Bash can cache executable paths; `hash -r` clears the cache.
- Symbolic links refer to other filesystem entries. Unix domain sockets enable local interprocess communication. A socket's owner, group and permissions affect access. Docker socket access is highly privileged; do not make it world-writable.
- Docker client and engine are separate. Context selects an endpoint; a working CLI alone does not prove server connectivity. Docker Desktop exposes a Linux CLI and socket to integrated WSL distributions.
- Containers use OS-level isolation; namespaces isolate views of resources and cgroups account for and limit resources. Overlay filesystems layer container image contents. Docker images are immutable packaging artifacts in normal workflows; containers are running or stopped instances.

### Observed incident: Docker works in PowerShell but fails in Ubuntu
Evidence: Windows `docker info` succeeded. Ubuntu resolved a Windows Docker wrapper under /mnt/c; /usr/bin/docker and /var/run/docker.sock were absent. Shared native CLI existed under /mnt/wsl/docker-desktop/cli-tools/usr/bin/docker. Default WSL distro was docker-desktop at diagnosis, but that alone was not proven causal.
Resolution reported by user: enable WSL integration in Docker Desktop and select Ubuntu. Afterward /usr/bin/docker linked to the shared Linux CLI and /var/run/docker.sock existed with root:docker ownership and mode 660. Verify with `command -v docker`, `docker version`, `docker info`, and `docker run --rm hello-world`. No reinstall, factory reset or second Docker daemon required.
Diagnostic method: verify known-good client/engine, isolate environment, inspect executable selection, inspect socket and shared resources, change smallest relevant configuration, retest.

## 3. Toolchain and software supply chain
- APT update refreshes metadata; upgrade changes installed packages. Full-upgrade may remove packages. Review changes for critical hosts. Ubuntu's report of 201 available upgrades is informational, not an error.
- A checksum detects mismatches against an expected digest; it does not independently prove publisher identity. Use trusted sources and signatures for stronger provenance. Review installer scripts and verify integrity where possible.
- Pin supported versions for repeatability. A version inventory records current state but does not enforce it. Kubernetes client/server version skew and chart compatibility should be checked before deployment.
- AWS CLI invokes AWS APIs; installation alone provisions nothing. Authentication and authorization differ: identity versus permitted actions. Later use least privilege and short-lived credentials where practical.
- Terraform provisions infrastructure; Kubernetes orchestrates workloads by reconciling desired state. kubectl is a client for the Kubernetes API. kind runs Kubernetes nodes as Docker containers, useful for reproducible local testing but not a substitute for AWS-specific tests.
- Helm packages Kubernetes resources into charts with values and templates; a release is an installed instance. Helm manages installation and upgrades, while Kubernetes controllers handle workload reconciliation.
- Docker packages and runs containers. Kubernetes manages scheduling, service networking, scaling and reconciliation across nodes; Docker Desktop is not itself the production Kubernetes architecture.
- Bash syntax validation detects parse errors; ShellCheck detects common bugs and unsafe patterns; runtime checks test actual behavior. Passing one layer does not imply passing all layers.
- Process exit status communicates success (0) or failure (nonzero). CI uses exit codes to gate later actions. Our verifier intentionally accumulates failures rather than exiting on first failure; it does not yet verify AWS or cluster connectivity.
- Bash quoting preserves arguments; `"$@"` maintains argument boundaries. `set -u` detects unset expansions, pipefail propagates pipeline failures. Standard output and standard error are separate streams; `> file 2>&1` combines them into a file.

## 4. Step 3 — Standardized workflows
- Make defines targets, prerequisites and recipes. Targets can represent generated files or operational tasks. `.PHONY` prevents a file with a matching name from suppressing task execution.
- Default target `help` makes the workflow discoverable. Our `##` comments are parsed by awk to generate command descriptions; this is a convention rather than Make syntax with special semantic meaning.
- A recipe normally starts with a tab. Each recipe line normally executes in a separate shell; use appropriate grouping if state must persist. `@` suppresses command echo, not command output. `$$` passes a dollar to Bash rather than letting Make expand it.
- `:=` expands the right side at assignment time. `$(CURDIR)` is Make's current working directory. Run our Makefile from repository root. `SHELL := /bin/bash` selects Bash for recipes.
- `validate: lint verify` defines two prerequisites. Both must succeed before the success recipe runs. With parallel Make, independent prerequisites may run concurrently; do not assume they run in sequence under `-j`.
- A nonzero recipe exit normally fails the target. A preview with `make -n` is helpful but not a universal security sandbox (recursive Make and expansion-time side effects can still occur).
- Standardized commands reduce onboarding friction and allow local and CI validation to share the same interface. Make is an abstraction layer, not a full IDP, cloud orchestrator or security boundary.
- Step 3 validation checks environment and script quality, not actual application deployments. `make status` is a read-only inspection of Git, Docker and kind, and should report no kind clusters in a fresh environment.


## Step 3 follow-up — ShellCheck and public repositories
- SC1128: the shebang must be the first line, with no leading blank line. Invoking `bash script` can hide a direct-execution interpreter issue. ShellCheck detected the defect and Make propagated its nonzero exit status. This demonstrates complementary static and runtime validation.
- Git remotes identify external repositories. Upstream tracking lets subsequent pushes use `git push` without repeating branch and remote names.
- Git ignore rules do not remove tracked files or erase history. Inspect tracked files and history before publication. Rotate any leaked credentials; deletion from the current tree is not sufficient.

## Step 4 — Configuration management
- Separate application artifacts from environment-specific settings. The same artifact can be promoted across environments with different runtime configuration.
- A configuration contract defines recognized keys, allowed values and required settings. Validation catches malformed settings before deployment.
- A tracked `.env.example` is a safe onboarding template; an ignored `.env` holds local settings. Neither environment variables nor Git ignore rules are a secrets management system.
- Our simple parser treats KEY=VALUE as data; it does not execute shell code, expand variables, interpret quotes, or support inline comments. Unknown and duplicate keys are rejected. Full-line comments and blanks are accepted.
- Configuration precedence in this implementation: explicit process environment variables override file values. Missing values may be supplied by the environment. A present but empty override is invalid, not a fallback.
- Process-scoped assignment `KEY=value command` applies to that command and its descendants, not subsequent shell commands. `export` would persist in the shell and affect future child processes.
- Validation checks environment enum, log-level enum and integer port range 1–65535. Passing validation does not imply port availability or permission to bind privileged ports.
- Fail fast: invalid configuration produces nonzero status, stopping dependent Make or CI workflows.
- Unit tests use temporary directories and explicit environment mappings to isolate tests from machine configuration; positive and negative cases check success and failure behavior.
- Default Make validation uses the tracked template for CI reproducibility; local settings can be checked explicitly. Runtime configuration of future applications must deliberately integrate this loader or an equivalent mechanism; this step does not export settings or configure containers.
- Future mappings: Terraform variables configure infrastructure; Kubernetes ConfigMaps hold nonsecret configuration, Secrets require appropriate access and encryption controls, and Helm values parameterize charts. AWS secret stores can support credential lifecycle and controlled retrieval.

## Checkpoint 1 — Foundational CI (Step 5)

### Continuous integration and delivery
Continuous integration automatically validates changes in a shared repository. Continuous delivery keeps changes releasable; continuous deployment automatically releases qualifying changes. This project currently implements CI only. A successful test run does not prove that a deployment would succeed.

### Workflows, jobs, runners and steps
A workflow is an event-triggered automation definition in `.github/workflows/`. Jobs execute on runners; steps are individual actions or shell commands. GitHub-hosted runners provide disposable execution environments, independent of a developer's WSL installation. Selecting Ubuntu 24.04 limits OS release drift but does not freeze the runner image or package versions.

### Local versus portable checks
`make validate` checks the complete local toolchain plus code/configuration. `make ci` checks only portable source/configuration quality: Bash syntax, ShellCheck, tracked configuration template and six unit tests. A local Docker socket or AWS account is not a prerequisite for these checks. Both entry points share Make targets to reduce drift.

### Least privilege and supply chain
`permissions: contents: read` limits the workflow token to reading repository contents. `persist-credentials: false` avoids retaining checkout credentials for subsequent Git commands. Pull request workflows run untrusted proposed changes; do not supply deployment secrets to these jobs. A major-version action tag is convenient but mutable; pin trusted full commit SHAs for stronger reproducibility.

### Triggers and status checks
Push triggers validate committed code; pull_request triggers validate proposed merges into main; workflow_dispatch permits manual execution once available on the default branch. Failed shell commands produce nonzero exit codes and fail the relevant job. Green CI is evidence of the checks performed, not a guarantee of correctness. Branch protection is a separate policy that can require passing checks before merging.

### Diagnosis-first CI troubleshooting
Identify the failing workflow, job and step; read the earliest relevant error; reproduce with `make ci` locally; compare runner versions and dependency assumptions; correct and rerun. The earlier SC1128 incident illustrates a static-analysis failure that syntax-only checks miss. An intentionally invalid configuration on a disposable branch can verify that CI rejects bad changes without damaging main.

### Checkpoint synthesis
The foundation now combines Linux-native tooling, a Git-tracked repository, a reusable developer interface, restricted configuration parsing, automated unit tests and independent CI validation. Local environment verification and portable CI have distinct responsibilities. No AWS resources or Kubernetes clusters are required yet.

Next concept checkpoint: application and container foundations (approximately Step 10).


# Checkpoint 2 — Application and container foundations (Steps 6–10)

## Python application architecture
FastAPI provides ASGI application routing, request handling and OpenAPI schema generation. Uvicorn is the ASGI server that accepts network connections and invokes the application. HTTPX supports TestClient, which tests an ASGI app without binding a network port. Real HTTP integration tests exercise additional layers. HTTP 200 indicates a successful response; 404 means no matching resource, 405 means method unsupported, and 503 indicates service unavailable. OpenAPI describes API contracts; Swagger UI provides interactive documentation.

### Dependency isolation and reproducibility
A virtual environment isolates Python packages from the system interpreter. Use `python -m pip` to ensure pip belongs to the selected interpreter. requirements.in lists direct dependencies; requirements.txt from pip freeze snapshots installed packages, including transitive dependencies. This is not a fully portable or hash-verified lockfile. Python minor version, platform architecture and dependency wheels matter. CI and Docker should use compatible Python versions. Runtime/test dependency separation, hashes and base image digest pinning remain future improvements. `pip check` checks installed dependency consistency, not vulnerabilities.

## Runtime configuration and lifecycle
Configuration values should vary by environment without changing application source. The project's restricted KEY=VALUE parser accepts known keys, blank lines and full-line comments; process environment overrides file values. Settings is a frozen dataclass; this prevents normal field reassignment. Validate before serving requests (fail fast), including valid port range, environment and log level. A port setting must also reach the actual server binding. The launcher connects application configuration to Uvicorn. Application factories create independent app instances; lifespan manages startup/shutdown. Tests must enter TestClient's context to execute lifespan. The global logger is adequate for the current single-service exercise but not full multi-application isolation.

## Logging and observability
Structured JSON logs encode timestamp, severity, service, environment, method, route template, HTTP status and duration. UTC timestamps simplify correlation; monotonic perf_counter measures elapsed time. Logging route templates rather than raw paths helps avoid leaking identifiers and high cardinality. Do not log credentials, authorization headers or request bodies. stdout enables container log collection. Uvicorn server messages still use its own format; completed-response middleware does not capture every exception. Logs, metrics and traces are complementary signals, not interchangeable.

## Health semantics
Liveness asks whether the process remains responsive; repeated failures in Kubernetes can cause a restart. Readiness asks whether a Pod should receive service traffic; failure typically removes it from ready endpoints, not restart it. Startup probes can delay other probes during slow initialization. The current /live endpoint checks responsiveness; /ready reflects local initialization state only and returns 503 when unready. It does not check external dependencies. Docker HEALTHCHECK is distinct from Kubernetes probes; an unhealthy Docker container is not automatically restarted solely due to its health status. Avoid liveness checks that depend on transient external outages and cause restart cascades.

## Container construction
Images package filesystem layers plus metadata; containers are isolated runtime instances with a writable layer. Removing a container does not remove its image. Build context is the set of files available to Docker build; Dockerfile location does not define the context. .dockerignore filters context independently of .gitignore; last matching rule wins, so the final !.env.example exception matters. Explicit COPY limits what enters the image. Never copy secrets into layers: deleting them in a later layer does not erase earlier contents. Dependency-first COPY allows source changes to reuse dependency installation layers. --pull refreshes the base tag; a tag is mutable. A slim base reduces unnecessary packages but does not guarantee security. pip --no-cache-dir reduces unnecessary package cache in the image. Single-stage build currently includes HTTPX/test dependencies; later consider multi-stage builds and runtime-only dependencies.

### Runtime security and process handling
USER 10001:10001 configures non-root execution. Verify using image inspect and docker exec id; non-root is defense in depth, not a complete boundary. Numeric IDs are useful in Kubernetes security contexts. Exec-form CMD avoids a wrapping shell and lets the main process receive signals directly. docker stop normally sends SIGTERM followed by SIGKILL after timeout; graceful shutdown logs indicate lifecycle hooks executed. Exit 143 commonly denotes SIGTERM (128+15); the integration test accepts 0 or 143 together with a shutdown log. EXPOSE is metadata, not a firewall or publishing instruction.

## Container networking
Loopback inside a container is distinct from host loopback. Bind Uvicorn to 0.0.0.0 inside a container to receive traffic via its network interface. Publish 127.0.0.1:8000:8000 to restrict the host mapping to loopback. Host port and container port may differ. APP_PORT controls the internal listener and health-check target. Dynamic host allocation via 127.0.0.1::8000 avoids ordinary port conflicts; docker port discovers the actual mapping. Troubleshoot in layers: process, listening socket, container health, published mapping, host HTTP request. A ping or running container alone does not prove HTTP service health.

## Integration testing and Bash automation
Source checks detect syntax, lint and logical errors; integration tests validate the actual built artifact, filesystem, user, network, HTTP response, health, configuration and shutdown. Step 9 runs ten grouped checks across temporary production-like, staging-like and invalid-config containers. These are local simulations, not real cloud environments. Use bounded polling instead of fixed sleeps; use curl timeouts and jq -e for response assertions. Docker wait prints a container exit status; the CLI's own exit status is distinct. GNU Make reports recipe failures with its own nonzero exit status, commonly 2. An expected failure is a passing negative test only when the intended failure and evidence match. Bash set -e has conditional exceptions; pipefail prevents earlier pipeline failures being hidden by successful final commands. EXIT traps preserve cleanup on normal failure and ordinary interruption, but cannot run after SIGKILL or power loss. Remove only owned resource IDs. Avoid global prune commands in tests. Capture container state and logs before deletion. The earlier SC1128 error proved lint catches issues syntax checks alone do not.

## Git and operational discipline
Explicit staging limits scope but can omit intended fixes (as with the shebang correction); review staged and unstaged state. git diff --cached --stat inventories changes; --check detects whitespace and conflict markers, not secrets or correctness; full staged diff reveals actual changes. Never commit .env, Terraform state, credentials or private keys. .gitignore does not untrack already tracked files. Stop Uvicorn or project containers before shutting down Docker Desktop/WSL. Closing a laptop does not stop cloud resources. Retain images for subsequent builds; no need to delete them during ordinary shutdown.

## Step 10 — CI artifact validation and traceability
CI now has a source-validation job and a container-validation job. `needs` gates image building on successful source checks. Hosted jobs have independent filesystems and Docker daemons; do not assume images transfer between jobs. Both jobs check out the workflow revision; pull requests typically test a synthetic merge commit. Full github.sha tags associate builds with the tested revision, but tags can be overwritten and mutable dependencies can change bytes. A registry manifest digest is content-addressed; local image ID and registry manifest digest are not necessarily the same thing. A report artifact is a downloadable collection of logs and metadata, not a published Docker image. A future deployment should consume the exact tested image rather than silently rebuild it. CI currently builds/tests without registry push, cloud credentials or deployment. Explicit Bash shell in GitHub Actions enables pipefail so tee cannot hide a failed build or test. Upload diagnostics on ordinary success/failure, unless cancelled; short retention limits storage. Report logs must not contain secrets; public repository reports may be accessible to repository readers. Least-privilege contents: read and disabled persisted checkout credentials remain in force. Major action tags are retained for continuity, not immutable supply-chain pins.

### Diagnostic playbook
If source validation fails: inspect earliest relevant error, reproduce make ci, compare Python/dependency versions and fix. If image build fails: inspect build.log for missing context files, pip errors, base image or network failures. If container tests fail: identify last passing assertion and examine state/logs printed by cleanup; distinguish readiness timeout, unexpected exit, health failure, wrong permissions or HTTP contract. Use the exact source revision to reproduce; rebuild and retest before pushing. Green CI establishes evidence for the specific checked revision and checks, not production reliability or security guarantees. Branch protection, scanning, image signing, registry publication and deployment are future work.

### Checkpoint synthesis
The platform now has a reusable local developer interface, validated runtime settings, HTTP service with health endpoints, JSON logging, non-root container packaging, isolated integration tests and CI validation of source and image. The next phase moves from individual containers to declaratively managed Kubernetes workloads, Services, configuration and orchestration. The next concept checkpoint is approximately Step 20.
