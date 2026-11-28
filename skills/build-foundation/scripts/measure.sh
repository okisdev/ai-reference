#!/bin/bash
# usage: measure.sh <label> <command> [args...]
# Runs one command and prints one line: wall seconds, exit status, bytes the internal disk wrote and read while it ran,
# the change in entries under $TMPDIR, the one minute load before and after, and the heavy processes that shared the
# machine, so every pass records the same figures and names its contamination. The command's output goes to a log
# under the user cache, outside $TMPDIR, whose path the line prints.
set -uo pipefail

[ "$#" -ge 2 ] || { echo "usage: measure.sh <label> <command> [args...]" >&2; exit 64; }
label=$1
shift

disk() {
  if [ "$(uname)" = Darwin ]; then
    ioreg -c IOBlockStorageDriver -r -w0 -d1 | awk -F'"Bytes \\(Write\\)"=|"Bytes \\(Read\\)"=' '
      { split($0, a, /"Bytes \(Write\)"=/); split($0, b, /"Bytes \(Read\)"=/) }
      { w = a[2] + 0; r = b[2] + 0; if (w > mw) { mw = w; mr = r } }
      END { print mw, mr }'
  else
    awk '$3 ~ /^(nvme[0-9]+n[0-9]+|sd[a-z]|vd[a-z])$/ { w += $10 * 512; r += $6 * 512 } END { print w, r }' /proc/diskstats
  fi
}
load() { if [ "$(uname)" = Darwin ]; then sysctl -n vm.loadavg | awk '{print $2}'; else cut -d' ' -f1 /proc/loadavg; fi; }
tmp_entries() { ls -A "${TMPDIR:-/tmp}" 2>/dev/null | wc -l | tr -d ' '; }
cores() { getconf _NPROCESSORS_ONLN 2>/dev/null || sysctl -n hw.ncpu; }
now() { perl -MTime::HiRes=time -e 'printf "%.1f", time'; }
others() {
  ps -axo pcpu=,comm= | awk -v me="$$" '$1 >= 50 { sub(/.*\//, "", $2); printf "%s %.0f%%, ", $2, $1 }' | sed 's/, $//'
}

if [ -d "$HOME/Library/Caches" ]; then logs="$HOME/Library/Caches/build-foundation"; else logs="${XDG_CACHE_HOME:-$HOME/.cache}/build-foundation"; fi
mkdir -p "$logs"
log="$logs/measure-$(printf '%s' "$label" | tr -c 'A-Za-z0-9' '-')-$$.log"
read -r w0 r0 <<EOF
$(disk)
EOF
l0=$(load)
t0=$(tmp_entries)
s0=$(now)
"$@" > "$log" 2>&1
status=$?
s1=$(now)
read -r w1 r1 <<EOF
$(disk)
EOF
l1=$(load)
t1=$(tmp_entries)
busy=$(others)
dirty=$(awk -v a="$l0" -v b="$l1" -v c="$(cores)" 'BEGIN { if (a > c || b > c) print ", CONTAMINATED (load above " c " cores)" }')
printf '%s: %ss, exit %s, disk wrote %s MB read %s MB, TMPDIR %+d entries, load %s to %s%s, log %s\n' \
  "$label" "$(awk -v a="$s0" -v b="$s1" 'BEGIN { printf "%.1f", b - a }')" "$status" "$(( (w1 - w0) / 1000000 ))" "$(( (r1 - r0) / 1000000 ))" "$((t1 - t0))" "$l0" "$l1" \
  "${busy:+, also busy: $busy}$dirty" "$log"
exit "$status"
