"""Exercise what build-foundation's audit.py says about the foundation library, against temporary repositories."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


AUDIT = Path(__file__).resolve().parents[1] / "skills/build-foundation/scripts/audit.py"
LIBRARY = "https://github.com/okisdev/foundation"
CLIPPY = 'disallowed-methods = ["std::net::TcpStream::connect", "std::process::Command::new", "tokio::process::Command::new", "std::fs::write", "tokio::spawn"]\n'
CRATE = '[package]\nname = "app"\n\n[dependencies]\nfoundation = { git = "%s", tag = "v%s" }\nserde = "9.9.9"\n'


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.library = Path(temp.name) / "library"
        subprocess.run(["git", "init", "-q", str(cls.library)], check=True)
        git = ["git", "-C", str(cls.library), "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false"]
        for tag in ("v0.0.9", "v0.0.10", "v0.1.0-beta.1"):
            subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", tag], check=True)
            subprocess.run([*git, "tag", "-a", tag, "-m", tag], check=True)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def audit(self, library=None, pillar="B1"):
        env = {**os.environ, "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": f"url.{library or self.library}.insteadOf", "GIT_CONFIG_VALUE_0": LIBRARY}
        result = subprocess.run([sys.executable, "-I", str(AUDIT), str(self.root)], text=True, capture_output=True, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        context = next(line for line in result.stdout.splitlines() if line.startswith("- Foundation library: "))
        return context, [line for line in result.stdout.splitlines() if line.startswith("- " + pillar)]

    def test_complete_adoption_is_quiet(self):
        self.write("crates/app/Cargo.toml", CRATE % (LIBRARY, "0.0.10"))
        self.write("crates/app/src/main.rs", "fn main() {}\n")
        self.write("clippy.toml", CLIPPY)
        self.write("package.json", '{"scripts": {"lint": "oxlint --type-aware"}, "dependencies": {"@okisdev/foundation": "0.0.10"}}')
        self.write("src/a.ts", "export {};\n")
        self.write(".oxlintrc.json", '{"extends": ["./node_modules/@okisdev/foundation/oxlint.json"]}')
        self.write("apple/Package.swift", f'.package(url: "{LIBRARY}", exact: "0.0.10"),\n.package(url: "https://example.com/x", exact: "9.9.9")\n')
        self.write("apple/.swiftlint.yml", "parent_config: .build/checkouts/foundation/swift/swiftlint.yml\n")
        self.write("Makefile", "lint:\n\tcargo clippy -- -D warnings\n\tswiftlint --strict\n")
        context, found = self.audit()
        self.assertEqual(found, [])
        self.assertEqual(context, "- Foundation library: Rust 0.0.10; TypeScript 0.0.10; Swift 0.0.10; latest 0.0.10")

    def test_missing_library_is_named_per_language(self):
        self.write("Cargo.toml", '[package]\nname = "app"\n\n[dependencies]\nobjc2-core-foundation = "0.3.0"\n')
        self.write("src/main.rs", "fn main() {}\n")
        context, found = self.audit()
        self.assertEqual(found, [])
        self.assertIn("not used in Rust", context)

    def test_old_version_and_lint_that_is_off(self):
        self.write("Cargo.toml", CRATE % (LIBRARY, "0.0.9"))
        self.write("clippy.toml", CLIPPY)
        self.write("src/main.rs", "fn main() {}\n")
        _, found = self.audit()
        self.assertEqual(len(found), 2)
        self.assertTrue(any("0.0.9 in Rust is behind 0.0.10" in line for line in found))
        self.assertTrue(any("runs the lint" in line for line in found))

    def test_nearer_clippy_file_hides_the_shared_one(self):
        self.write("Cargo.toml", '[workspace]\n[workspace.dependencies]\nfoundation = { git = "%s", tag = "v0.0.10" }\n' % LIBRARY)
        self.write("app/Cargo.toml", '[package]\nname = "app"\n[dependencies]\nfoundation.workspace = true\n')
        self.write("app/clippy.toml", '# "std::fs::write"\ndisallowed-methods = ["std::process::Command::new"]\n')
        self.write("clippy.toml", CLIPPY)
        self.write("Makefile", "lint:\n\tcargo clippy\n")
        _, found = self.audit()
        self.assertEqual(len(found), 1)
        self.assertIn("app/clippy.toml:1", found[0])
        self.assertIn("std::fs::write", found[0])
        self.assertNotIn("std::process::Command::new", found[0])

    def test_catalog_entry_takes_no_version_from_its_neighbor(self):
        self.write("package.json", '{"scripts": {"lint": "oxlint --type-aware"}, "dependencies": {\n"@okisdev/foundation": "catalog:",\n"zod": "4.1.0"}}')
        self.write(".oxlintrc.json", '{"extends": ["./node_modules/@okisdev/foundation/oxlint.json"]}')
        self.write("pnpm-workspace.yaml", f"catalog:\n  '@okisdev/foundation': {LIBRARY}/releases/download/v0.0.9/okisdev-foundation-0.0.9.tgz\n")
        context, found = self.audit()
        self.assertIn("TypeScript 0.0.9;", context)
        self.assertEqual(len(found), 1)
        self.assertIn("pnpm-workspace.yaml:2", found[0])

    def test_xcode_project_and_workflow(self):
        self.write("App.xcodeproj/project.pbxproj", f'repositoryURL = "{LIBRARY}";\nrequirement = {{\nkind = exactVersion;\nversion = 0.0.10;\n}};\n')
        self.write(".github/workflows/ci.yml", "jobs:\n  check:\n    uses: okisdev/foundation/.github/workflows/check.yml@" + "a" * 40 + " # v0.0.9\n")
        context, found = self.audit()
        self.assertIn("Swift 0.0.10; CI 0.0.9", context)
        self.assertTrue(any("ci.yml:3" in line and "behind" in line for line in found))
        self.assertTrue(any("SwiftLint configuration" in line for line in found))

    def test_unreachable_tags_are_reported(self):
        self.write("Cargo.toml", CRATE % (LIBRARY, "0.0.1"))
        context, found = self.audit(library="/nonexistent/library")
        self.assertIn("latest unknown", context)
        self.assertFalse(any("behind" in line for line in found))

    def test_the_library_itself_is_not_audited_against_itself(self):
        self.write("package.json", '{"name": "@okisdev/foundation", "version": "0.0.1"}')
        self.write("src/a.ts", "export {};\n")
        self.assertEqual(self.audit(), ("- Foundation library: this repository", []))


    def test_workflow_pinned_to_the_commit_of_a_release(self):
        commit = subprocess.run(["git", "-C", str(self.library), "rev-parse", "v0.0.9^{}"], text=True, capture_output=True, check=True).stdout.strip()
        for pinned, says, count in ((commit, "CI 0.0.9;", 1), ("b" * 40, "CI (a commit of no known release)", 0)):
            self.write(".github/workflows/ci.yml", f"jobs:\n  check:\n    uses: okisdev/foundation/.github/workflows/check.yml@{pinned}\n")
            context, found = self.audit()
            self.assertIn(says, context)
            self.assertEqual(len(found), count)

    def test_raw_calls_are_listed_without_tests_and_guarded_ones(self):
        self.write("src/a.ts", 'import { spawn } from "node:child_process";\n\nspawn("git");\n' + "\n" * 20 + 'fetch(url, { signal: AbortSignal.timeout(5000) });\n' + "\n" * 20 + "fetch(url, { signal: controller.signal });\n")
        self.write("src/a.test.ts", "fetch(url);\n")
        self.write("src/lib.rs", 'pub fn save() { std::fs::write("a", "b").unwrap(); }\n\n#[cfg(test)]\nmod tests {\n    fn x() { std::fs::write("a", "b").unwrap(); }\n}\n')
        self.write("scripts/tool.ts", "fetch(url);\n")
        self.write("app/Main.kt", "val c = url.openConnection()\n")
        _, found = self.audit()
        self.assertEqual(len(found), 3)
        self.assertTrue(any("3 raw outside calls in 2 files, 2 with no deadline" in line for line in found), found)
        self.assertTrue(any("src/lib.rs:1" in line and "1 raw file writes" in line for line in found), found)
        self.assertTrue(any("src/a.ts:3" in line and "1 raw processes" in line for line in found), found)

    def test_deploy_from_the_working_tree(self):
        self.write("package.json", '{"scripts": {\n"deploy": "wrangler deploy",\n"ship": "sh ship.sh"}}')
        self.write("ship.sh", 'test -z "$(git status --porcelain)" && wrangler deploy\n')
        _, found = self.audit(pillar="D7")
        self.assertEqual(len(found), 1)
        self.assertIn("package.json:2", found[0])

    def test_service_whose_deploy_is_prose(self):
        self.write("apps/api/cloudflare.config.ts", "export default {};\n")
        self.write("README.md", "Run `cf deploy`.\n")
        self.assertIn("no deploy command", self.audit(pillar="D7")[1][0])

    def test_lock_is_followed_through_the_makefile(self):
        self.write("Makefile", "STEPS := one\nALL := $(addprefix verify-,$(STEPS))\n\nverify:\n\t@$(MAKE) -k $(ALL)\n\nverify-one:\n\tsh scripts/verify.sh one\n\ne2e:\n\tsh run.sh\n")
        self.write("scripts/verify.sh", 'mkdir "$cache/lock"\n')
        self.write("run.sh", "echo\n")
        _, found = self.audit(pillar="D3")
        self.assertEqual(len(found), 1)
        self.assertIn("(e2e)", found[0])
        self.write("run.sh", "python3 tests/e2e/run.py\n")
        self.write("tests/e2e/run.py", "fcntl.flock(lock, fcntl.LOCK_EX)\n")
        self.assertEqual(self.audit(pillar="D3")[1], [])

    def test_ci_time_limit_and_platform_without_a_lane(self):
        self.write(".github/workflows/ci.yml", "on:\n  push:\njobs:\n  a:\n    runs-on: x\n    steps:\n      - run: make verify-rust\n  b:\n    timeout-minutes: 5\n    steps: []\n  c:\n    uses: x/y/.github/workflows/z.yml@" + "a" * 40 + "\n")
        self.write("Makefile", "verify-rust:\n\tcargo test\nverify-swift:\n\tswift test\n")
        self.write("crates/a/tests/a.rs", "")
        self.write("Tests/ATests/A.swift", "")
        _, found = self.audit(pillar="D6")
        self.assertTrue(any("no time limit on a;" in line for line in found), found)
        self.assertTrue(any("1 Swift test files" in line for line in found), found)
        self.assertFalse(any("Rust test files" in line for line in found), found)

    def test_schema_version_without_a_migration(self):
        self.write("packages/core/src/schema.rs", 'const Q: &str = "PRAGMA user_version";\n')
        self.assertEqual(len(self.audit(pillar="R4")[1]), 1)
        self.write("packages/core/src/migrations.rs", "\n")
        self.assertEqual(self.audit(pillar="R4")[1], [])

    def test_log_words_count_only_as_values(self):
        self.write("src/a.ts", 'console.error("Token check failed", err.name);\n')
        self.assertEqual(self.audit(pillar="R5")[1], [])
        self.write("src/a.ts", "console.error(`failed ${token}`);\nconsole.error(headers);\n")
        found = self.audit(pillar="R5")[1]
        self.assertEqual(len(found), 1)
        self.assertIn("(2 places: also src/a.ts:2)", found[0])

    def test_support_export_and_paused_animation(self):
        self.write("src/diagnose.rs", "fn copy_files() {}\n")
        self.write("App/A.swift", "TimelineView(.animation(paused: !active)) {}\nTimelineView(.animation) {}\n")
        self.assertIn("src/diagnose.rs:1", self.audit(pillar="R5")[1][0])
        found = self.audit(pillar="R3")[1]
        self.assertEqual(len(found), 1)
        self.assertIn("App/A.swift:2", found[0])

    def test_release_that_checks_the_tree_once_with_arguments_in_a_list(self):
        self.write("scripts/release.mjs", "#!/usr/bin/env node\nif (run('git', ['status', '--porcelain'])) throw new Error();\nbuild();\ntest();\nupload();\n")
        self.write("scripts/release-tree.sh", "#!/bin/sh\n# Refuses before an upload.\ngit log\n")
        found = self.audit(pillar="D7")[1]
        self.assertEqual(len(found), 1)
        self.assertIn("reads the state of the tree once", found[0])

    def test_a_guard_counts_for_each_call_and_a_cache_key_does_not(self):
        self.write("scripts/tree-state.sh", '[ -z "$(git status --porcelain)" ] || exit 1\n')
        self.write("scripts/deploy.sh", "set -eu\nsh scripts/tree-state.sh\nbuild test\nsh scripts/tree-state.sh\nupload\n")
        self.assertEqual(self.audit(pillar="D7")[1], [])
        self.write("scripts/deploy.sh", "sh scripts/tree-state.sh\ntest\nupload\n")
        self.assertEqual(len(self.audit(pillar="D7")[1]), 1)
        self.write("scripts/deploy.sh", "echo \"Build finished; deploy manually\"\n")
        self.assertEqual(self.audit(pillar="D7")[1], [])
        self.write("scripts/verify.mjs", "git('status', '--porcelain')\n")
        self.write("scripts/deploy.sh", "node scripts/verify.mjs\nupload\n")
        found = self.audit(pillar="D7")[1]
        self.assertEqual(len(found), 1)
        self.assertIn("no dirty-tree refusal", found[0])

    def test_tables_without_a_version(self):
        self.write("apps/a/schema.ts", "\nsql`CREATE TABLE IF NOT EXISTS t (id TEXT)`;\n")
        self.assertIn("apps/a/schema.ts:2", self.audit(pillar="R4")[1][0])
        self.write("apps/a/migrations/1.sql", "ALTER TABLE t ADD c;\n")
        self.assertEqual(self.audit(pillar="R4")[1], [])

    def test_workflow_that_only_calls_another(self):
        self.write(".github/workflows/ci.yml", "on:\n  pull_request:\njobs:\n  check:\n    uses: x/y/.github/workflows/check.yml@main\n")
        found = self.audit(pillar="D6")[1]
        self.assertEqual(len(found), 1)
        self.assertIn("x/y/.github/workflows/check.yml", found[0])

    def test_swift_lookup_is_no_outside_call(self):
        self.write("App/A.swift", "let a = item.data(for: type)\nlet b = try await URLSession.shared.data(for: request)\n")
        found = self.audit()[1]
        self.assertEqual(len(found), 1)
        self.assertIn("1 raw outside calls", found[0])

    def test_reading_the_tree_without_stopping_is_no_guard(self):
        self.write("package.json", '{"scripts": {"deploy": "git status --porcelain && wrangler deploy"}}')
        self.write("scripts/deploy.sh", 'echo "Deploying" && wrangler deploy\ngit status --porcelain\n')
        found = self.audit(pillar="D7")[1]
        self.assertTrue(any("package.json:1" in line for line in found), found)
        self.assertTrue(any("deploy.sh:1" in line and "no dirty-tree refusal" in line for line in found), found)

    def test_names_that_end_like_tests_and_code_after_a_test_module_are_product(self):
        save = 'pub fn save() { std::fs::write("a", "b").unwrap(); }\n'
        self.write("src/latest/contest.ts", "fetch(url);\n")
        self.write("src/lib.rs", "#[cfg(test)]\nmod tests {\n    fn x() {\n        " + save + "    }\n} // tests\n\n" + save + "#[cfg(test)]\nmod more {}\n#[cfg(test)]\nmod tests;\n\nmod storage {\n" + save + "}\n")
        self.write("AppTests/A.swift", "Process()\n")
        found = self.audit()[1]
        self.assertTrue(any("src/latest/contest.ts:1" in line for line in found), found)
        self.assertTrue(any("src/lib.rs:8" in line and "2 raw file writes" in line for line in found), found)
        self.assertEqual(len(found), 2)

    def test_a_key_that_is_looked_up_counts_as_a_value(self):
        self.write("src/a.ts", 'console.log(user["password"], user?.["token"]);\nconsole.log(user[ "token" ]);\nlogger.info("password accepted");\n')
        found = self.audit(pillar="R5")[1]
        self.assertEqual(len(found), 1)
        self.assertIn("(2 places: also src/a.ts:2)", found[0])

    def test_damaged_files_do_not_stop_the_scan(self):
        self.write("package.json", "not json")
        self.write("a/package.json", "[1, 2]")
        self.write("b/package.json", '{"scripts": ["x"], "dependencies": null}')
        self.write("Makefile", "a: b\n\tmake b\nb: a\n\tmake a\nverify: a\n\tsh v.sh\n")
        self.write("v.sh", "sh v.sh\n")
        self.write("c/package.json", '{"scripts": {"deploy": ["wrangler deploy"]}}')
        self.write("d/Makefile", "ALL := " + "a" * 60 + "\nSOME := $(filter " + "%a" * 20 + "b,$(ALL))\nverify-d:\n\techo $(SOME)\n")
        self.write("src/a.ts", "console.log(" + "{" * 5000 + "\n" + '"' + "\\\\" * 5001 + "\n" + "fetch(" * 5000 + "\n")
        os.symlink("/nonexistent", self.root / "dangling.ts")
        self.assertEqual(len(self.audit(pillar="D3")[1]), 1)

    def test_instructions_that_name_no_command(self):
        self.write("AGENTS.md", "Design system: [DESIGN.md](DESIGN.md)\n")
        self.write("CONTRIBUTING.md", "Run `pnpm test`.\n")
        self.assertIn("CONTRIBUTING.md has them", self.audit(pillar="D8")[1][0])


if __name__ == "__main__":
    unittest.main()
