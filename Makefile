
SHELL := /bin/bash
.DEFAULT_GOAL := help

PROJECT_NAME := mini-cloud-platform
PROJECT_ROOT := $(CURDIR)

.PHONY: help info verify lint validate status

help: ## Display available developer commands
	@echo "Mini Cloud Platform"
	@echo ""
	@echo "Available commands:"
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  make %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

info: ## Display project and environment information
	@echo "Project: $(PROJECT_NAME)"
	@echo "Directory: $(PROJECT_ROOT)"
	@echo "User: $$(whoami)"
	@echo "Kernel: $$(uname -sr)"
	@echo "Architecture: $$(uname -m)"

verify: ## Verify the required platform engineering tools
	@bash scripts/verify-toolchain.sh

lint: ## Validate shell script syntax and quality
	@echo "Checking Bash syntax..."
	@bash -n scripts/verify-toolchain.sh
	@echo "Running ShellCheck..."
	@shellcheck scripts/verify-toolchain.sh
	@echo "All lint checks passed."

validate: lint verify ## Run all environment validation checks
	@echo "Platform validation completed successfully."

status: ## Display Git, Docker and local Kubernetes status
	@echo "=== Git Status ==="
	@git status --short --branch
	@echo ""
	@echo "=== Docker Status ==="
	@docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
	@echo ""
	@echo "=== Local Kubernetes Clusters ==="
	@kind get clusters
