#!/usr/bin/env bash
set -Eeuo pipefail

IMAGE=${1:-platform-api:0.2.0}
WAIT_SECONDS=${WAIT_SECONDS:-90}
containers=()
passed=0
cid=""
base=""

fail() {
    printf '[FAIL] %s\n' "$*" >&2
    exit 1
}

pass() {
    printf '[PASS] %s\n' "$*"
    ((passed += 1))
}

cleanup() {
    local rc=$? container
    trap - EXIT

    for container in "${containers[@]}"; do
        if (( rc != 0 )); then
            docker inspect --format '{{json .State}}' "$container" >&2 || true
            docker logs --tail 40 "$container" >&2 || true
        fi

        if ! docker rm -f "$container" >/dev/null; then
            printf 'Cleanup failed for %s\n' "$container" >&2
            rc=1
        fi
    done

    if (( rc == 0 )); then
        printf 'All %d checks passed; test containers removed.\n' "$passed"
    fi

    exit "$rc"
}

trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

for tool in docker curl jq timeout; do
    command -v "$tool" >/dev/null || fail "Missing tool: $tool"
done

[[ "$WAIT_SECONDS" =~ ^[1-9][0-9]*$ ]] || fail 'Invalid WAIT_SECONDS'

docker info >/dev/null || fail 'Docker engine unavailable'
docker image inspect "$IMAGE" >/dev/null || fail "Image not found: $IMAGE"

pass 'Docker engine and image available'

create_container() {
    cid=$(docker create "$@" "$IMAGE")
    containers+=("$cid")
    docker start "$cid" >/dev/null
}

start_api() {
    local environment=$1 port=$2 mapping deadline

    create_container -p "127.0.0.1::${port}" \
        -e "PLATFORM_ENV=$environment" \
        -e "APP_PORT=$port" \
        -e LOG_LEVEL=INFO

    mapping=$(docker port "$cid" "${port}/tcp")

    [[ "$mapping" =~ ^127\.0\.0\.1:[0-9]+$ ]] \
        || fail 'Unexpected port mapping'

    base="http://$mapping"

    printf 'Testing %s at %s\n' "$environment" "$base"

    deadline=$((SECONDS + WAIT_SECONDS))

    while (( SECONDS < deadline )); do
        [[ $(docker inspect --format '{{.State.Running}}' "$cid") == true ]] \
            || fail 'Container exited before readiness'

        if curl -fsS --max-time 2 "$base/ready" 2>/dev/null \
            | jq -e '.status == "ready"' >/dev/null; then
            return 0
        fi

        sleep 1
    done

    fail 'Readiness deadline exceeded'
}

check_json() {
    curl -fsS --max-time 5 "$base$1" \
        | jq -e "$2" >/dev/null
}

wait_healthy() {
    local deadline=$((SECONDS + WAIT_SECONDS)) status

    while (( SECONDS < deadline )); do
        [[ $(docker inspect --format '{{.State.Running}}' "$cid") == true ]] \
            || fail 'Container stopped during health check'

        status=$(docker inspect --format '{{.State.Health.Status}}' "$cid")

        [[ "$status" != unhealthy ]] || fail 'Docker reports unhealthy'

        if [[ "$status" == healthy ]]; then
            return 0
        fi

        sleep 1
    done

    fail 'Docker health deadline exceeded'
}

check_log() {
    docker logs "$cid" 2>&1 | jq -Rse \
        "split(\"\\n\") | map(fromjson?) | any($1)" >/dev/null
}

# Test the default application port.

start_api production 8000
pass 'Default-port container is ready'

check_json / '.service == "platform-api" and .version == "0.2.0"'
check_json /health '.status == "healthy"'
check_json /live '.status == "alive"'
check_json /ready '.status == "ready"'

[[ $(curl -sS --max-time 5 -o /dev/null -w '%{http_code}' "$base/unknown") == 404 ]]

pass 'HTTP response contracts and 404'

wait_healthy
pass 'Docker health check'

[[ $(docker exec "$cid" id -u) == 10001 ]]
[[ $(docker exec "$cid" id -g) == 10001 ]]

pass 'Non-root runtime identity'

docker exec "$cid" sh -c \
    'test -f /app/.env.example && test ! -e /app/.env && test ! -e /app/.git && test ! -e /app/.venv'

pass 'Expected filesystem boundaries'

check_log '.message == "application_started" and .environment == "production"'
check_log '.message == "request_completed" and .status_code == 404'

pass 'Structured startup and HTTP logs'

docker stop --time 10 "$cid" >/dev/null

exit_code=$(docker inspect --format '{{.State.ExitCode}}' "$cid")

[[ "$exit_code" == 0 || "$exit_code" == 143 ]] \
    || fail "Unexpected shutdown exit: $exit_code"

check_log '.message == "application_stopped"'

pass 'Graceful shutdown event and exit status'

# Test an alternative runtime configuration.

start_api staging 9000

check_json /ready '.status == "ready"'
check_log '.message == "application_started" and .environment == "staging"'

wait_healthy

pass 'Alternative runtime configuration and health'

docker stop --time 10 "$cid" >/dev/null

# Test rejection of invalid configuration.

create_container -e APP_PORT=70000

exit_code=$(timeout 15s docker wait "$cid")

[[ "$exit_code" == 1 ]] \
    || fail "Expected invalid configuration exit 1, got $exit_code"

logs=$(docker logs "$cid" 2>&1)

[[ "$logs" == *'Configuration validation failed'* && "$logs" == *'APP_PORT'* ]]

pass 'Invalid configuration rejected at startup'
