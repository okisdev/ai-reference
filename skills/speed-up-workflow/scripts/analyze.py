"""Read GitHub Actions timings for the current repository and emit JSON seconds."""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, wait
from datetime import date, datetime, timedelta, timezone
from statistics import median
from urllib.parse import quote, urlencode


def gh(*args):
    env = {**os.environ, "GH_PROMPT_DISABLED": "1"}
    env.pop("GH_REPO", None)
    with subprocess.Popen(["gh", *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, env=env) as process:
        try:
            output, error = process.communicate(timeout=40)
        except subprocess.TimeoutExpired as exc:
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
            raise RuntimeError("gh timed out after 40s") from exc
        if process.returncode:
            raise RuntimeError(error.strip()[:300] or "gh failed")
        return json.loads(output)


def pages(endpoint, field=None):
    data = gh("api", "--paginate", "--slurp", endpoint + "?per_page=100")
    return [item for page in data for item in (page[field] if field else page)]


def collect(keys, fetch, label, errors, deadline):
    values = {}
    if keys and time.monotonic() >= deadline:
        errors.append(f"Time budget reached, {len(keys)} {label} omitted")
        return values
    with ThreadPoolExecutor(max_workers=4) as pool:
        pending = {pool.submit(fetch, key): key for key in keys}
        while pending:
            print(f"{label}: {len(pending)} remaining", file=sys.stderr)
            done, _ = wait(pending, timeout=10)
            for future in done:
                key = pending.pop(future)
                try:
                    values[key] = future.result()
                except (RuntimeError, KeyError, ValueError) as exc:
                    errors.append(f"{label} {key}: {exc}")
            if pending and time.monotonic() >= deadline:
                for future in pending:
                    future.cancel()
                errors.append(f"Time budget reached, {len(pending)} {label} omitted")
                break
    return values


def seconds(start, end):
    if start and end:
        delta = (datetime.fromisoformat(end.replace("Z", "+00:00")) -
                 datetime.fromisoformat(start.replace("Z", "+00:00"))).total_seconds()
        if delta >= 0:
            return int(delta)
    return None


def stats(values):
    data = sorted(v for v in values if v is not None)
    if not data:
        return {"n": 0}
    return {"n": len(data), "p50": median(data), "p90": data[math.ceil(.9 * len(data)) - 1],
            "sum": sum(data)}


def cohort_labels(labels, run_id, attempt):
    # A version alone can select a toolchain. Collapse only a complete, run-bound release tuple.
    run = f"run-{run_id}-{attempt}"
    metadata = [v for v in labels if v.startswith(("run-", "version-", "packages-"))]
    if (len(metadata) == 3 and len(labels) > 3 and run in metadata
            and any(re.fullmatch(r"version-\d+\.\d+\.\d+(?:-[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*)?", v)
                    for v in metadata)
            and any(re.fullmatch(r"packages-[a-z0-9][a-z0-9-]*(?:[._][a-z0-9][a-z0-9-]*)*", v)
                    for v in metadata)):
        return sorted(v for v in labels if v not in metadata)
    return sorted(labels)


def job_record(job):
    steps = [{"name": s["name"], "result": s["conclusion"], "start": s["started_at"], "end": s["completed_at"],
              "seconds": seconds(s["started_at"], s["completed_at"])}
             for s in job.get("steps") or [] if s["conclusion"] != "skipped"]
    created, start, end = job.get("created_at"), job["started_at"], job["completed_at"]
    ran_step = any(s["result"] == "success" or s["seconds"] for s in steps)
    if job.get("runner_id") or job.get("runner_name") or ran_step:
        allocation = "assigned"
    elif "runner_id" in job and "runner_name" in job:
        allocation = "unassigned"
    else:
        allocation = "unknown"
    return {"name": job["name"], "id": job["id"], "labels": job.get("labels") or [],
            "runner_id": job.get("runner_id"), "runner_group": job.get("runner_group_name"),
            "allocation": allocation,
            "result": job["conclusion"], "created": created, "start": start, "end": end,
            "pre_start_s": seconds(created, start) if allocation == "assigned" else None,
            "unassigned_s": seconds(created, end) if allocation == "unassigned" else None,
            "seconds": seconds(start, end) if allocation == "assigned" else None, "steps": steps}


def attempt_record(run, attempt, jobs):
    active = [job_record(j) for j in jobs if j["conclusion"] != "skipped"]
    assigned = [j for j in active if j["allocation"] == "assigned"]
    current = run["run_attempt"] == attempt
    result = (run["conclusion"] or run["status"]) if current else "earlier_attempt"
    created = run["created_at"] if attempt == 1 else None
    row = {"run": run["id"], "url": run["html_url"], "attempt": attempt,
           "workflow": run["path"], "event": run["event"], "sha": run["head_sha"],
           "result": result, "created": created, "jobs": active,
           "skipped_jobs": len(jobs) - len(active), "observed_runner_s": sum(j["seconds"] or 0 for j in assigned),
           "allocations": Counter(j["allocation"] for j in active),
           "untimed_jobs": sum(not j["end"] or (j["seconds"] is None and j["allocation"] != "unassigned")
                               for j in active)}
    failures = [j["end"] for j in active if j["end"] and j["result"] in ("failure", "timed_out")]
    if failures:
        row["first_failed_job_s"] = seconds(created, min(failures))
    if active and all(j["end"] for j in active):
        end = max(j["end"] for j in active)
        row["to_last_job_s"] = seconds(created, end)
        row["last_jobs"] = [j["name"] for j in active if j["end"] == end]
    if not assigned or row["untimed_jobs"]:
        return row
    start = min(j["start"] for j in assigned)
    row["to_first_job_s"] = seconds(created, start)
    intervals = sorted((j["start"], j["end"]) for j in assigned)
    busy = 0
    cursor = start
    for left, right in intervals:
        if right > cursor:
            busy += seconds(max(cursor, left), right)
            cursor = right
    row["overlap_runner_s"] = row["observed_runner_s"] - busy
    return row


def summarize(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["workflow"], row["event"]].append(row)
    summaries = []
    for (workflow, event), group in groups.items():
        success = [r for r in group if r["result"] == "success" and r["attempt"] == 1]
        costs = Counter()
        allocations = Counter()
        jobs = defaultdict(list)
        steps = defaultdict(list)
        for row in group:
            costs[row["result"]] += row["observed_runner_s"]
            allocations.update(row["allocations"])
        for row in success:
            for job in row["jobs"]:
                if job["allocation"] != "assigned":
                    continue
                labels = cohort_labels(job["labels"], row["run"], row["attempt"])
                key = (job["name"], tuple(labels), job["runner_group"], len(labels) < len(job["labels"]))
                jobs[key].append(job)
                for step in job["steps"]:
                    steps[key, step["name"]].append(step["seconds"])
        summaries.append({
            "workflow": workflow, "event": event,
            "attempts": Counter(r["result"] for r in group),
            "observed_runner_s": costs,
            "allocations": allocations,
            "unassigned_s": stats(j["unassigned_s"] for r in group for j in r["jobs"]),
            "no_active_jobs": sum(not r["jobs"] for r in group),
            "untimed_jobs": sum(r["untimed_jobs"] for r in group),
            "first_failed_job_s": stats(r.get("first_failed_job_s") for r in group),
            "success_first_attempt": {
                "to_first_job_s": stats(r.get("to_first_job_s") for r in success),
                "to_last_job_s": stats(r.get("to_last_job_s") for r in success),
                "runner_s": stats(r["observed_runner_s"] for r in success
                                  if r["allocations"]["assigned"] and not r["untimed_jobs"]),
                "last_jobs": Counter(name for r in success for name in r.get("last_jobs", [])),
                "jobs": [{"name": name, "labels": labels, "runner_group": pool, "release": release,
                          "pre_start_s": stats(j["pre_start_s"] for j in values),
                          **stats(j["seconds"] for j in values)}
                         for (name, labels, pool, release), values in jobs.items()],
                "steps": [{"job": name, "labels": labels, "runner_group": pool, "release": release,
                           "step": step, **stats(values)}
                          for ((name, labels, pool, release), step), values in steps.items()]}})
    return summaries


def requirements(root, branch):
    ref = quote(branch, safe="")
    gates = set()
    gaps = []
    for source, endpoint in [
        ("rulesets", f"{root}/rules/branches/{ref}"),
        ("protection", f"{root}/branches/{ref}/protection/required_status_checks"),
    ]:
        try:
            if source == "rulesets":
                for rule in pages(endpoint):
                    if rule["type"] == "required_status_checks":
                        for check in rule["parameters"]["required_status_checks"]:
                            gates.add((check["context"], check.get("integration_id")))
            else:
                data = gh("api", endpoint)
                checks = data.get("checks") or [{"context": name} for name in data["contexts"]]
                gates.update((c["context"], c.get("app_id")) for c in checks)
        except (RuntimeError, KeyError, ValueError) as exc:
            gaps.append(f"{source}: {exc}")
    return {"checks": sorted(gates, key=str), "gaps": gaps}


def gate_record(required, checks):
    unresolved = {}
    ends = {}
    counts = Counter(name for name, _ in required)
    for name, app in required:
        matches = [c for c in checks if c["name"] == name and
                   (app in (None, -1) or (c.get("app") or {}).get("id") == app)]
        if len(matches) == 1:
            app = (matches[0].get("app") or {}).get("id")
        label = name
        if counts[name] > 1:
            label = f"{name} (app {app})"
            while label in counts:
                label += f" (app {app})"
        if len(matches) != 1:
            unresolved[label] = "missing" if not matches else "ambiguous"
            continue
        check = matches[0]
        if check["conclusion"] not in ("success", "neutral", "skipped") or not check["completed_at"]:
            unresolved[label] = check["conclusion"] or check["status"]
        else:
            ends[label] = check["completed_at"]
    row = {"unresolved": unresolved, "observed_finishes": ends}
    if ends and not unresolved:
        last = max(ends.values())
        row["last_observed"] = [name for name, end in ends.items() if end == last]
        if len(ends) > 1:
            row["lead_over_next_s"] = seconds(sorted(ends.values())[-2], last)
    return row


def pull_heads(runs, associated):
    heads = defaultdict(list)
    for run in runs:
        if run["event"] != "pull_request":
            continue
        prs = run["pull_requests"]
        if not prs:
            source = (run.get("head_repository") or {}).get("id")
            prs = [pr for pr in associated.get(run["head_sha"], [])
                   if pr["head"]["ref"] == run["head_branch"]
                   and source and (pr["head"].get("repo") or {}).get("id") == source
                   and pr["created_at"] <= run["created_at"]
                   and (not pr["closed_at"] or run["created_at"] <= pr["closed_at"])]
        if len(prs) == 1:
            pr = prs[0]
            heads[pr["number"], pr["base"]["ref"], run["head_sha"]].append(run["id"])
    return heads


def analyze(args):
    now = datetime.now(timezone.utc)
    since = args.since.isoformat() if args.since else (now - timedelta(days=args.days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    repo = gh("repo", "view", "--json", "nameWithOwner")["nameWithOwner"]
    root = "repos/" + repo
    workflow = "workflows/" + quote(args.workflow, safe="") + "/" if args.workflow else ""
    params = {"per_page": args.limit, "created": ">=" + since}
    if args.event:
        params["event"] = args.event
    query = urlencode(params)
    listing = gh("api", f"{root}/actions/{workflow}runs?{query}")
    runs = listing["workflow_runs"]
    errors = []
    deadline = time.monotonic() + 300
    attempts = [(r["id"], n) for r in runs for n in range(1, r["run_attempt"] + 1)]

    def fetch_attempt(key):
        run_id, attempt = key
        return pages(f"{root}/actions/runs/{run_id}/attempts/{attempt}/jobs", "jobs")

    records = collect(attempts, fetch_attempt, "attempts", errors, deadline)
    rows = []
    for run in runs:
        previous = set()
        for attempt in range(1, run["run_attempt"] + 1):
            jobs = records.get((run["id"], attempt))
            if jobs is None:
                continue
            # Partial reruns can give completed jobs new IDs while retaining their original execution.
            fresh = []
            executions = set()
            for job in jobs:
                runner = job.get("runner_id") or job.get("runner_name")
                if runner and job["started_at"] and job["completed_at"] and job["conclusion"] != "skipped":
                    key = (job["name"], runner, job["started_at"], job["completed_at"])
                    if key in previous:
                        continue
                    executions.add(key)
                fresh.append(job)
            previous.update(executions)
            row = attempt_record(run, attempt, fresh)
            row["carried_jobs"] = len(jobs) - len(fresh)
            rows.append(row)
    missing = sorted({r["head_sha"] for r in runs if r["event"] == "pull_request" and not r["pull_requests"]})
    associated = collect(missing, lambda sha: pages(f"{root}/commits/{sha}/pulls"),
                         "PR associations", errors, deadline)
    heads = pull_heads(runs, associated)
    rules = collect(sorted({base for _, base, _ in heads}), lambda b: requirements(root, b),
                    "branches", errors, deadline)
    shas = sorted({sha for _, base, sha in heads if rules.get(base, {}).get("checks")})
    checks = collect(shas, lambda sha: pages(f"{root}/commits/{sha}/check-runs", "check_runs"),
                     "heads", errors, deadline)
    pr_rows = []
    for (number, base, sha), ids in heads.items():
        row = {"pr": number, "base": base, "sha": sha, "runs": ids}
        if sha in checks and base in rules:
            row.update(gate_record(rules[base]["checks"], checks[sha]))
        pr_rows.append(row)
    return {"repo": repo, "since_utc": since, "sampled_at": now.isoformat(),
            "matching_runs": listing["total_count"], "sampled_runs": len(runs),
            "sampled_attempts": len(attempts), "errors": errors,
            "unlinked_pr_runs": sum(r["event"] == "pull_request" for r in runs) - sum(map(len, heads.values())),
            "rules": rules, "heads": pr_rows, "summary": summarize(rows), "records": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    window = parser.add_mutually_exclusive_group()
    window.add_argument("--days", type=int, default=14)
    window.add_argument("--since", type=date.fromisoformat)
    parser.add_argument("--workflow", help="Workflow file name or numeric ID")
    parser.add_argument("--event", help="Trigger such as pull_request, merge_group or push")
    parser.add_argument("--limit", type=int, default=50, help="Latest runs to sample (1 to 100)")
    args = parser.parse_args()
    if not 1 <= args.limit <= 100 or not 1 <= args.days <= 3650:
        parser.error("Use 1 to 100 runs and 1 to 3650 days")
    try:
        report = analyze(args)
    except (OSError, ValueError, RuntimeError, KeyError) as exc:
        sys.exit(f"Cannot read CI history: {exc}")
    json.dump(report, sys.stdout, indent=2)
    print()
    if report["errors"]:
        sys.exit("Partial sample. Inspect errors before using timings.")


if __name__ == "__main__":
    main()
