#!/bin/sh
# Clears cargo's debug output once it passes a cap, unless a build, a test run or a program started from it is using it.
# usage: trim-target.sh [target directory] [cap in GB]
set -eu
target="${1:-target}"
cap_gb="${2:-10}"
case "$cap_gb" in '' | *[!0-9]* | 0?*) echo "trim-target: the cap is a whole number of GB, not $cap_gb" >&2; exit 2 ;; esac
[ -f "$target/debug/.cargo-lock" ] || exit 0
named=$(cd "$target" && pwd -L)
real=$(cd "$target" && pwd -P)
if [ "$real" != "$(cd "$(dirname "$named")" && pwd -P)/$(basename "$named")" ] || [ -L "$real/debug" ] || [ ! -f "$real/CACHEDIR.TAG" ]; then
    echo "trim-target: $target is a link or not a folder cargo made; left it alone" >&2
    exit 0
fi
debug="$real/debug"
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
# Cargo holds the lock while it compiles, but not while tests run or after `cargo run` hands over to the program, so
# running programs are checked too. The output moves aside before the second check, so that nothing can start from it
# between that check and the delete. A check that cannot see this very shell proves nothing and counts as in use.
# It sees the programs of the account that runs it. Working inside the folder keeps the delete there if its path changes.
if hold sh -c '
    idle() {
        pgrep -x "cargo|cargo-nextest" >/dev/null && return 1
        [ $? -eq 1 ] || return 1
        if [ -e "/proc/$$/exe" ]; then
            programs=$(for link in /proc/[0-9]*/exe; do printf "p%s\nn%s\n" "$(basename "${link%/exe}")" "$(readlink "$link" 2>/dev/null)"; done)
        else
            programs=$(lsof -a -u "$(id -u)" -d txt -Fpn 2>/dev/null) || :
        fi
        printf "%s\n" "$programs" | grep -qx "p$$" || return 1
        ! printf "%s\n" "$programs" | grep -qF "n$1/"
    }
    cd "${1:?}" && [ "$(pwd -P)" = "$1" ] || exit 1
    idle "$1" || exit 1
    rm -rf ./.trim
    mkdir .trim
    for part in deps incremental build .fingerprint; do
        [ ! -e "$part" ] || mv "$part" .trim/
    done
    if idle "$1"; then
        rm -rf ./.trim
    else
        for part in .trim/* .trim/.fingerprint; do
            [ ! -e "$part" ] || mv "$part" ./
        done
        rmdir .trim
        exit 1
    fi
' sh "$debug"; then
    echo "trim-target: cleared $((size_kb / 1048576)) GB from $debug"
else
    echo "trim-target: cargo or a program from $debug is running, or that cannot be checked; left it alone" >&2
fi
