#!/bin/sh
# Clears cargo's debug output once it passes a cap, unless a build, a test run or a program started from it is using it.
# usage: trim-target.sh [target directory] [cap in GB]
set -eu
target="${1:-target}"
cap_gb="${2:-10}"
case "$cap_gb" in '' | *[!0-9]*) echo "trim-target: the cap is a whole number of GB, not $cap_gb" >&2; exit 2 ;; esac
[ -f "$target/debug/.cargo-lock" ] || exit 0
if [ -L "$target" ] || [ -L "$target/debug" ] || [ ! -f "$target/CACHEDIR.TAG" ]; then
    echo "trim-target: $target is a link or not a folder cargo made; left it alone" >&2
    exit 0
fi
debug=$(cd "$target/debug" && pwd -P)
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
# Cargo locks the folder while it compiles and releases it while tests run or `cargo run` hands over to the program,
# so the lock alone is not enough. Only pgrep's 1 means that nothing matched; any other status is a match or an error.
if hold sh -c '
    pgrep -x "cargo|cargo-nextest" >/dev/null && exit 1
    [ $? -eq 1 ] || exit 1
    if [ -d /proc/self ]; then running=$(ls -l /proc/[0-9]*/exe 2>/dev/null || :); else running=$(lsof -a -u "$(id -u)" -d txt -Fn 2>/dev/null) || [ -n "$running" ] || exit 1; fi
    printf "%s\n" "$running" | grep -qF "$1/" && exit 1
    rm -rf "${1:?}/deps" "${1:?}/incremental" "${1:?}/build" "${1:?}/.fingerprint"
' sh "$debug"; then
    echo "trim-target: cleared $((size_kb / 1048576)) GB from $debug"
else
    echo "trim-target: cargo or a program from $debug is running; left it alone" >&2
fi
