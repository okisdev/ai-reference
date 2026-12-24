#!/bin/sh
# Fails when a shipped file or folder is missing or larger than its limit. Pass stripped files, as they ship.
# usage: check-size.sh <path> <limit in bytes> [<path> <limit in bytes> ...]
set -eu
[ $# -ge 2 ] && [ $(($# % 2)) -eq 0 ] || { echo "usage: check-size.sh <path> <limit in bytes> ..." >&2; exit 2; }
failed=0
while [ $# -gt 0 ]; do
    if [ ! -e "$1" ]; then
        echo "check-size: $1 is missing" >&2
        failed=1
    else
        size=$(($(find "$1" -type f -exec cat {} + | wc -c)))
        if [ "$size" -gt "$2" ]; then
            echo "check-size: $1 is $size bytes, over its limit of $2 by $((size - $2)); shrink it, or raise the limit with the reason in the commit" >&2
            failed=1
        else
            echo "check-size: $1 is $size bytes of $2"
        fi
    fi
    shift 2
done
exit "$failed"
