#!/bin/sh
# Clears cargo's debug output once it passes a cap, unless a build or a test run is using it.
# usage: trim-target.sh [target directory] [cap in GB]
set -eu
debug="${1:-target}/debug"
cap_gb="${2:-10}"
[ -f "$debug/.cargo-lock" ] || exit 0
size_kb=$(du -sk "$debug" | cut -f1)
[ "$size_kb" -gt $((cap_gb * 1048576)) ] || exit 0
if command -v lockf >/dev/null 2>&1; then
    hold() { lockf -knst 0 "$debug/.cargo-lock" "$@"; }
elif command -v flock >/dev/null 2>&1; then
    hold() { flock -n "$debug/.cargo-lock" "$@"; }
else
    echo "trim-target: neither lockf nor flock is available; $debug is $((size_kb / 1048576)) GB" >&2
    exit 0
fi
# Cargo locks the folder while it compiles and releases it while tests run, so holding the lock is not enough.
if hold sh -c '! pgrep -x "cargo|cargo-nextest" >/dev/null && rm -rf "${1:?}/deps" "${1:?}/incremental" "${1:?}/build" "${1:?}/.fingerprint"' sh "$debug"; then
    echo "trim-target: cleared $((size_kb / 1048576)) GB from $debug"
else
    echo "trim-target: cargo is running; left $debug alone" >&2
fi
