#!/usr/bin/env python3
"""Sample what a running product costs the machine: bytes written (to disk and logically), bytes read, memory footprint, CPU, wakeups.

usage: usage.py <name, regex, or pid> [<name or pid> ...] [--minutes N] [--interval S]
Every process whose command line matches a target is summed, except this sampler and the shells that started it,
so helpers, XPC services and VMs count with the app; the matched processes are listed first. A process that starts
during the sample counts from its start for every figure; one that exits counts until its last sample.
"""
import argparse
import ctypes
import os
import platform
import re
import subprocess
import sys
import time

RUSAGE_INFO_V4 = 4
FIELDS = (
    "user_time system_time pkg_idle_wkups interrupt_wkups pageins wired_size resident_size phys_footprint "
    "proc_start_abstime proc_exit_abstime child_user_time child_system_time child_pkg_idle_wkups "
    "child_interrupt_wkups child_pageins child_elapsed_abstime diskio_bytesread diskio_byteswritten "
    "cpu_time_qos_default cpu_time_qos_maintenance cpu_time_qos_background cpu_time_qos_utility "
    "cpu_time_qos_legacy cpu_time_qos_user_initiated cpu_time_qos_user_interactive billed_system_time "
    "serviced_system_time logical_writes lifetime_max_phys_footprint instructions cycles billed_energy "
    "serviced_energy interval_max_phys_footprint runnable_time"
).split()


class RusageV4(ctypes.Structure):
    _fields_ = [("ri_uuid", ctypes.c_uint8 * 16)] + [(name, ctypes.c_uint64) for name in FIELDS]


def ancestors():
    seen, pid = set(), os.getpid()
    while pid > 1 and pid not in seen:
        seen.add(pid)
        out = subprocess.run(["ps", "-o", "ppid=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
        pid = int(out) if out.isdigit() else 0
    return seen


def processes(targets, skip):
    table = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True).stdout.splitlines()
    found = {}
    for row in table:
        pid_text, _, command = row.strip().partition(" ")
        if not pid_text.isdigit() or int(pid_text) in skip:
            continue
        pid = int(pid_text)
        for target in targets:
            if (target.isdigit() and pid == int(target)) or (not target.isdigit() and re.search(target, command)):
                found[pid] = command
                break
    return found


def cpu_seconds(pids):
    if not pids:
        return {}
    out = subprocess.run(["ps", "-o", "pid=,time=", "-p", ",".join(map(str, pids))], capture_output=True, text=True).stdout
    result = {}
    for line in out.splitlines():
        pid_text, clock_text = line.split()
        days, _, clock = clock_text.rpartition("-")
        parts = [float(x) for x in clock.split(":")]
        while len(parts) < 3:
            parts.insert(0, 0.0)
        result[int(pid_text)] = (int(days) if days else 0) * 86400 + parts[0] * 3600 + parts[1] * 60 + parts[2]
    return result


def read_darwin(pids):
    libc = ctypes.CDLL("/usr/lib/libSystem.dylib")
    libc.proc_pid_rusage.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.POINTER(RusageV4)]
    counters, footprint = {}, 0
    for pid in pids:
        info = RusageV4()
        if libc.proc_pid_rusage(pid, RUSAGE_INFO_V4, ctypes.byref(info)) != 0:
            continue
        counters[pid] = (info.diskio_byteswritten, info.logical_writes, info.diskio_bytesread, info.pkg_idle_wkups + info.interrupt_wkups)
        footprint += info.phys_footprint
    return counters, footprint


def read_linux(pids):
    counters, footprint = {}, 0
    for pid in pids:
        try:
            io = dict(line.split(": ") for line in open(f"/proc/{pid}/io").read().splitlines())
            rss = [line for line in open(f"/proc/{pid}/status") if line.startswith("VmRSS")]
        except OSError:
            continue
        counters[pid] = (int(io["write_bytes"]), int(io["wchar"]), int(io["read_bytes"]), 0)
        footprint += int(rss[0].split()[1]) * 1024 if rss else 0
    return counters, footprint


def delta(after, before):
    zero = (0,) * len(next(iter(after.values()), (0, 0, 0, 0)))
    total = [0] * len(zero)
    for pid, values in after.items():
        base = before.get(pid, zero)
        for i, value in enumerate(values):
            total[i] += max(0, value - base[i])
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("targets", nargs="+")
    ap.add_argument("--minutes", type=float, default=10)
    ap.add_argument("--interval", type=float, default=60)
    a = ap.parse_args()
    read = read_darwin if platform.system() == "Darwin" else read_linux
    skip = ancestors()
    matched = processes(a.targets, skip)
    if not matched:
        print(f"no process matches {' '.join(a.targets)}")
        return 1
    print(f"# {' '.join(a.targets)}: sampling {a.minutes:g} min every {a.interval:g} s\n")
    for pid, command in sorted(matched.items()):
        print(f"- {pid} {command[:140]}")
    print("\n| Time | Disk written MB/min | Logical writes MB/min | Read MB/min | Footprint MB | CPU % | Wakeups/s | Processes |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|", flush=True)
    before, _ = read(matched)
    cpu_before, t0 = cpu_seconds(list(matched)), time.time()
    start = t0
    totals = [0, 0, 0, 0]
    peak = 0
    live, exited, empty = set(matched), [], 0
    while time.time() - start < a.minutes * 60:
        time.sleep(a.interval)
        current = processes(a.targets, skip)
        for pid, command in current.items():
            if pid not in matched:
                print(f"- started {pid} {command[:120]}", flush=True)
        for pid in [p for p in live if p not in current]:
            exited.append(pid)
            print(f"- exited {pid}; its writes since the last row are lost", flush=True)
        live = set(current)
        if not current:
            empty += 1
        matched.update(current)
        after, footprint = read(current)
        cpu_after, t1 = cpu_seconds(list(current)), time.time()
        span = t1 - t0
        step = delta(after, before)
        cpu = sum(max(0.0, cpu_after[p] - cpu_before.get(p, 0.0)) for p in cpu_after)
        totals = [x + y for x, y in zip(totals, step)]
        peak = max(peak, footprint)
        print(f"| {time.strftime('%H:%M:%S')} | {step[0] / 1e6 / span * 60:.1f} | {step[1] / 1e6 / span * 60:.1f} | {step[2] / 1e6 / span * 60:.1f} | {footprint / 1e6:.0f} | {cpu / span * 100:.1f} | {step[3] / span:.0f} | {len(after)} |", flush=True)
        before = {**before, **after}
        cpu_before, t0 = {**cpu_before, **cpu_after}, t1
    elapsed = time.time() - start
    per_day = lambda value: value / elapsed * 86400 / 1e9
    print(f"\nDisk written {totals[0] / 1e6:.0f} MB and logical writes {totals[1] / 1e6:.0f} MB in {elapsed / 60:.1f} min ({per_day(totals[0]):.1f} and {per_day(totals[1]):.1f} GB per day at this rate); read {totals[2] / 1e6:.0f} MB; peak footprint {peak / 1e6:.0f} MB; {totals[3] / elapsed:.0f} wakeups per second.", flush=True)
    if exited or empty:
        print(f"Incomplete sample: {len(exited)} processes exited and {empty} rows matched nothing, so these figures undercount; sample again while the product stays up.", flush=True)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
