"""Check CI timing arithmetic and GitHub metadata joins without network access."""
import json
import sys
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/speed-up-workflow/scripts"))
import analyze


def stamp(second):
    return f"2026-01-01T00:00:{second:02d}Z"


def job(name, start, end, result="success"):
    return dict(id=start, name=name, runner_id=42, started_at=stamp(start),
                completed_at=None if end is None else stamp(end), conclusion=result)


def run(**overrides):
    return dict(dict(id=1, path="ci.yml", html_url="https://example.org/1", event="pull_request",
                     head_sha="abc", head_branch="topic", head_repository={"id": 42}, pull_requests=[], created_at=stamp(0),
                     run_attempt=1, conclusion="success"), **overrides)


class TimingTests(unittest.TestCase):
    def test_cancelled_before_assignment_keeps_wait_but_no_execution(self):
        cancelled = dict(job("wait", 1, 51, "cancelled"), created_at=stamp(1),
                         runner_id=None, runner_name=None, steps=[])
        row = analyze.attempt_record(run(conclusion="cancelled"), 1, [cancelled])
        self.assertEqual(row["observed_runner_s"], 0)
        self.assertEqual(row["to_last_job_s"], 51)
        self.assertNotIn("to_first_job_s", row)
        self.assertIsNone(row["jobs"][0]["seconds"])
        self.assertEqual(analyze.summarize([row])[0]["unassigned_s"]["sum"], 50)
        placeholder = dict(cancelled, steps=[job("placeholder", 51, 51, "cancelled")])
        self.assertEqual(analyze.job_record(placeholder)["allocation"], "unassigned")
        running = dict(job("build", 10, 22, "cancelled"), created_at=stamp(4))
        both = analyze.attempt_record(run(conclusion="cancelled"), 1, [cancelled, running])
        self.assertEqual(both["to_first_job_s"], 10)
        self.assertEqual(both["jobs"][1]["pre_start_s"], 6)
        self.assertEqual(both["observed_runner_s"], 12)
        self.assertEqual(both["overlap_runner_s"], 0)

    def test_queued_sibling_keeps_the_observation_partial(self):
        queued = dict(job("waiting", 2, None, None), runner_id=None, runner_name=None, started_at=None)
        row = analyze.attempt_record(run(conclusion=None, status="in_progress"), 1,
                                     [job("build", 1, 5), queued])
        self.assertEqual(row["observed_runner_s"], 4)
        self.assertEqual(row["untimed_jobs"], 1)
        self.assertNotIn("overlap_runner_s", row)
        self.assertNotIn("to_first_job_s", row)

    def test_unknown_assignment_and_partial_execution_evidence(self):
        raw = job("work", 3, 15)
        del raw["runner_id"]
        row = analyze.attempt_record(run(), 1, [raw])
        summary = analyze.summarize([row])[0]
        self.assertEqual(summary["allocations"], {"unknown": 1})
        self.assertEqual(summary["success_first_attempt"]["runner_s"], {"n": 0})
        self.assertEqual(row["to_last_job_s"], 15)
        for evidence in [dict(runner_name="host"),
                         dict(steps=[dict(job("step", 6, 10), started_at=None)]),
                         dict(steps=[job("step", 6, 10, "failure")])]:
            record = analyze.job_record(dict(raw, created_at=stamp(4), **evidence))
            self.assertEqual(record["seconds"], 12)
            self.assertIsNone(record["pre_start_s"])

    def test_release_cohorts_keep_pool_architecture_and_original_request(self):
        def release(i, arch="arm64", pool="private"):
            labels = ["verify", f"run-{i}-1", f"version-1.2.3-beta.{i}", "packages-kit.react_kit", arch]
            work = dict(job("verify", 6, 6 + i), created_at=stamp(2), labels=labels,
                        runner_group_name=pool, steps=[job("download", 6, 7)])
            return analyze.attempt_record(run(id=i), 1, [work])

        rows = [release(i) for i in range(1, 7)] + [release(7, "x64"), release(8, pool="public")]
        summary = analyze.summarize(rows)[0]["success_first_attempt"]
        for key in ("jobs", "steps"):
            self.assertEqual([x["n"] for x in summary[key]], [6, 1, 1])
        self.assertEqual(summary["jobs"][0]["p50"], 3.5)
        self.assertEqual(summary["jobs"][0]["pre_start_s"]["sum"], 24)
        ordinary = dict(job("verify", 6, 56), labels=["verify", "arm64"], runner_group_name="private",
                        steps=[job("download", 6, 9)])
        mixed = analyze.summarize([*rows, analyze.attempt_record(run(id=9), 1, [ordinary])])[0]
        for key in ("jobs", "steps"):
            cohorts = mixed["success_first_attempt"][key]
            self.assertEqual([entry["n"] for entry in cohorts], [6, 1, 1, 1])
            self.assertEqual([entry["release"] for entry in cohorts], [True, True, True, False])
        labels = rows[0]["jobs"][0]["labels"]
        self.assertIn("run-1-1", labels)
        for extra in ("run-2-1", "version-dev", "packages-other"):
            self.assertEqual(analyze.cohort_labels(labels + [extra], 1, 1), sorted(labels + [extra]))
        for invalid in [labels, ["linux", "version-1.2.3"], ["run-1-2", "packages-x", "version-1.2.3"]]:
            self.assertEqual(analyze.cohort_labels(invalid, 1, 2), sorted(invalid))

    def test_parallel_join_and_idle_gap(self):
        jobs = [job("a", 2, 18), job("b", 4, 17), job("c", 8, 20),
                job("join", 23, 27), job("skip", 30, 29, "skipped")]
        row = analyze.attempt_record(run(), 1, jobs)
        self.assertEqual(row["to_first_job_s"], 2)
        self.assertEqual(row["to_last_job_s"], 27)
        self.assertEqual(row["observed_runner_s"], 45)
        self.assertEqual(row["overlap_runner_s"], 23)
        self.assertEqual(row["last_jobs"], ["join"])
        self.assertEqual(row["skipped_jobs"], 1)

    def test_distinct_groups_and_incomplete_observations(self):
        rows = [analyze.attempt_record(run(), 1, [job("work", 1, 5)]),
                analyze.attempt_record(run(), 1, [job("work", 1, None)]),
                analyze.attempt_record(run(conclusion="failure"), 1, []),
                analyze.attempt_record(run(event="push"), 1, [job("work", 1, 55)])]
        pr, push = analyze.summarize(rows)
        self.assertEqual(pr["untimed_jobs"], 1)
        self.assertEqual(pr["no_active_jobs"], 1)
        self.assertEqual(pr["success_first_attempt"]["to_last_job_s"]["n"], 1)
        self.assertEqual(push["success_first_attempt"]["to_last_job_s"]["p50"], 55)
        self.assertEqual(analyze.stats([None, *range(1, 11)])["p90"], 9)

    def test_failed_attempt_and_partial_retry(self):
        r = run(run_attempt=2)
        rows = [analyze.attempt_record(r, 1, [job("broken", 1, 3, "failure"), job("other", 1, 6)]),
                analyze.attempt_record(r, 2, [job("broken", 33, 36)]),
                analyze.attempt_record(run(conclusion="cancelled"), 1, [job("other", 1, 2, "cancelled")])]
        summary = analyze.summarize(rows)[0]
        self.assertEqual(summary["first_failed_job_s"]["p50"], 3)
        self.assertEqual(summary["observed_runner_s"], {"earlier_attempt": 7, "success": 3, "cancelled": 1})
        self.assertEqual(summary["success_first_attempt"]["to_last_job_s"], {"n": 0})
        self.assertIsNone(rows[1]["to_last_job_s"])


class GitHubTests(unittest.TestCase):
    def test_retry_carries_success_with_new_job_id_but_no_new_execution(self):
        previous = job("build", 1, 6)
        retry = [dict(previous, id=99, created_at=stamp(31)), job("test", 33, 36)]
        runs = [run(id=1, event="push", run_attempt=2), run(id=2, event="push")]
        def response(*args):
            if args[0] == "repo":
                return {"nameWithOwner": "owner/repo"}
            if "/attempts/" in args[-1]:
                return [{"jobs": retry if "/attempts/2/" in args[-1] else [previous]}]
            return {"total_count": 2, "workflow_runs": runs}

        args = Namespace(days=14, since=None, workflow=None, limit=2, event="push")
        with patch.object(analyze, "gh", side_effect=response):
            first, second, independent = analyze.analyze(args)["records"]
        self.assertEqual([r["observed_runner_s"] for r in [first, second, independent]], [5, 3, 5])
        self.assertEqual(second["allocations"], {"assigned": 1})
        self.assertEqual(second["overlap_runner_s"], 0)
        self.assertEqual(second["carried_jobs"], 1)

    def test_same_name_from_two_required_apps(self):
        required = [("build", 11), ("build", 22), ("lint", 33)]
        checks = [dict(name=name, app={"id": app}, conclusion="success", completed_at=stamp(end))
                  for (name, app), end in zip(required, (29, 30, 1))]
        row = analyze.gate_record(required, checks)
        self.assertEqual(row["lead_over_next_s"], 1)
        self.assertEqual(row["last_observed"], ["build (app 22)"])
        checks[0]["completed_at"] = stamp(30)
        tied = analyze.gate_record(required, checks)
        self.assertEqual(tied["lead_over_next_s"], 0)
        self.assertCountEqual(tied["last_observed"], ["build (app 11)", "build (app 22)"])
        checks[0]["conclusion"] = "failure"
        self.assertEqual(analyze.gate_record(required, checks)["unresolved"], {"build (app 11)": "failure"})

    def test_ties_and_incomplete_gates(self):
        checks = [dict(name=n, app={"id": 11}, conclusion="success", completed_at=stamp(5))
                  for n in ("a", "b")]
        gates = [("a", 11), ("b", None)]
        row = analyze.gate_record(gates, checks)
        self.assertEqual(row["lead_over_next_s"], 0)
        self.assertEqual(row["last_observed"], ["a", "b"])
        for records in [checks[:1], checks + checks[:1], [dict(checks[0], app={"id": 99}), checks[1]],
                        [checks[0], dict(checks[1], conclusion=None, status="in_progress")]]:
            row = analyze.gate_record(gates, records)
            self.assertTrue(row["unresolved"])
            self.assertNotIn("last_observed", row)

    def test_old_head_is_not_replaced_by_later_push(self):
        pr = dict(number=7, base={"ref": "main"}, head={"sha": "new", "ref": "topic", "repo": {"id": 42}},
                  created_at=stamp(0), closed_at=None)
        self.assertEqual(analyze.pull_heads([run()], {"abc": [pr]}), {(7, "main", "abc"): [1]})
        self.assertFalse(analyze.pull_heads([run()], {"abc": [pr, pr]}))
        self.assertFalse(analyze.pull_heads([run()], {"abc": [dict(pr, created_at=stamp(5))]}))
        self.assertFalse(analyze.pull_heads([run(head_repository={"id": 77})], {"abc": [pr]}))

    def test_ruleset_survives_unavailable_classic_protection(self):
        rule = {"type": "required_status_checks",
                "parameters": {"required_status_checks": [{"context": "build", "integration_id": 11}]}}
        with patch.object(analyze, "gh", side_effect=[[[rule]], RuntimeError("HTTP 404")]):
            rules = analyze.requirements("repos/owner/repo", "release/v1")
        self.assertEqual(rules["checks"], [("build", 11)])
        self.assertIn("HTTP 404", rules["gaps"][0])

    def test_paginated_jobs_with_partial_failure(self):
        def response(*args):
            if args[0] == "repo":
                return {"nameWithOwner": "owner/repo"}
            endpoint = args[-1]
            if "/1/attempts/" in endpoint:
                return [{"jobs": [job("first", 1, 5)]}, {"jobs": [job("last", 5, 10)]}]
            if "/2/attempts/" in endpoint:
                raise RuntimeError("unavailable")
            self.assertIn("/workflows/check.yml/runs?", endpoint)
            self.assertIn("event=push", endpoint)
            return {"total_count": 10, "workflow_runs": [run(event="push", id=i) for i in (1, 2)]}

        args = Namespace(days=14, since=None, workflow="check.yml", limit=2, event="push")
        with patch.object(analyze, "gh", side_effect=response):
            report = analyze.analyze(args)
        self.assertEqual(report["sampled_runs"], 2)
        self.assertEqual(report["records"][0]["last_jobs"], ["last"])
        self.assertIn("unavailable", report["errors"][0])
        json.dumps(report)


if __name__ == "__main__":
    unittest.main()
