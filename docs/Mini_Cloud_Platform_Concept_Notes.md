# Mini Cloud Platform — Concept Review Notes
Cumulative edition: Steps 1–5 (December 2026)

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
