
#!/usr/bin/env bash

set -uo pipefail

PASS_COUNT=0
FAIL_COUNT=0

check_command() {
    local name="$1"
    shift

    printf '\nChecking %s...\n' "$name"

    if "$@"; then
        printf '[PASS] %s\n' "$name"
        ((PASS_COUNT += 1))
    else
        printf '[FAIL] %s\n' "$name"
        ((FAIL_COUNT += 1))
    fi
}

echo "========================================"
echo " Mini Cloud Platform"
echo " Toolchain Verification"
echo "========================================"

check_command "Linux environment" uname -sr
check_command "Git" git --version
check_command "Python" python3 --version
check_command "Docker CLI" docker --version
check_command "Docker Compose" docker compose version
check_command "Docker Engine" docker info --format '{{.ServerVersion}}'
check_command "Terraform" terraform version
check_command "AWS CLI" aws --version
check_command "kubectl" kubectl version --client
check_command "kind" kind version
check_command "Helm" helm version
check_command "jq" jq --version
check_command "curl" curl --version
check_command "Make" make --version
check_command "ShellCheck" shellcheck --version

echo
echo "========================================"
echo " Verification Summary"
echo "========================================"

printf 'Passed: %d\n' "$PASS_COUNT"
printf 'Failed: %d\n' "$FAIL_COUNT"

if ((FAIL_COUNT > 0)); then
    echo "Toolchain verification failed."
    exit 1
fi

echo "All toolchain checks passed."
exit 0
