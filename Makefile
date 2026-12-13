
SHELL := /bin/bash
.DEFAULT_GOAL := help

PROJECT_NAME := mini-cloud-platform
PROJECT_ROOT := $(CURDIR)

CONFIG_FILE ?= .env.example
VENV := .venv
PYTHON := $(VENV)/bin/python
API_REQUIREMENTS := apps/platform_api/requirements.txt

.PHONY: help info verify lint validate status \
	config-check test-config ci setup-api run-api test-api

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

config-check: ## Validate platform configuration
	@python3 scripts/validate_config.py --file "$(CONFIG_FILE)"

test-config: ## Run configuration unit tests
	@python3 -m unittest discover -s tests -p test_config.py -v

setup-api: ## Create the Python environment and install API dependencies
	@python3 -m venv $(VENV)
	@$(PYTHON) -m pip install -r $(API_REQUIREMENTS)
	@$(PYTHON) -m pip check

run-api: ## Start the Platform API with validated configuration
	@$(PYTHON) -m apps.platform_api.run --file "$(CONFIG_FILE)"

test-api: ## Run Platform API tests
	@$(PYTHON) -m unittest discover -s tests -p test_platform_api.py -v

ci: lint config-check test-config test-api ## Run portable CI validation checks
	@echo "Continuous integration checks passed."

validate: verify ci ## Run complete local environment validation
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
