"""Exercise write-rust's audit.py, trim-target.sh and check-size.sh against temporary repositories."""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills/write-rust"
MEMBER = '[package]\nname = "{0}"\nversion = "0.1.0"\nedition.workspace = true\n\n[lints]\nworkspace = true\n'


def template(language, containing):
    blocks = re.findall(rf"```{language}\n(.*?)```", (SKILL / "references/cargo.md").read_text(encoding="utf-8"), re.S)
    return next(block for block in blocks if containing in block)


class Fixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.root.mkdir()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True, capture_output=True)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path


class AuditTests(Fixture):
    def audit(self):
        result = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/audit.py"), str(self.root)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.split("## Findings")[1]

    def clean(self):
        self.write("Cargo.toml", template("toml", "[workspace.lints.clippy]"))
        self.write("clippy.toml", template("toml", "disallowed-methods"))
        self.write("mise.toml", '[tools]\nrust = "1.99.1"\ncargo-nextest = "0.9.154"\n')
        self.write("Makefile", "check:\n\tcargo clippy --workspace --all-targets -- -D warnings\n\tcargo nextest run --workspace\n")
        self.write("crates/app/Cargo.toml", MEMBER.format("app"))
        self.write("crates/app/src/main.rs", "fn main() {}\n")
        self.write("crates/engine/Cargo.toml", MEMBER.format("engine") + '\n[lib]\ncrate-type = ["lib"]\n\n[dependencies]\nuniffi = "0.32"\n')
        self.write("crates/engine/src/lib.rs", "")

    def test_the_template_leaves_nothing_to_report(self):
        self.clean()
        self.assertIn("(none a match can find)", self.audit())

    def test_builds_that_cannot_follow_the_rule_are_not_findings(self):
        self.clean()
        self.write("Dockerfile", "RUN sed -i 's/^members = .*/members = [\"crates\\/app\"]/' Cargo.toml\nRUN cargo build --release -p app\n")
        self.write("linux.sh", 'docker run -e CARGO_TARGET_DIR=/target "$image" cargo nextest run --locked -p app\n')
        self.write("clippy.toml", 'disallowed-methods = [{ path = "tokio::time::interval" }]\n')
        self.write("crates/app/src/retry.rs", "async fn r() { tokio::time::sleep(BACKOFF).await; }\n")
        self.assertIn("(none a match can find)", self.audit())

    def test_each_gap_is_reported_alone(self):
        engine = MEMBER.format("engine")
        root = template("toml", "[workspace.lints.clippy]")
        gaps = [
            ("crates/engine/Cargo.toml", engine + '\n[lib]\ncrate-type = ["lib", "staticlib"]\n', "drops LTO"),
            ("crates/engine/Cargo.toml", engine + '\n[lib]\ncrate-type = ["staticlib"]\n\n[dependencies]\nuniffi = { version = "0.32", features = ["cli"] }\n', "compiles the generator"),
            ("crates/engine/Cargo.toml", engine + '\n[dependencies]\ntokio = { version = "1", features = ["full"] }\n', "tokio's `full`"),
            ("crates/engine/Cargo.toml", engine + "\n[profile.release]\nlto = true\n", "ignores outside the workspace root"),
            ("crates/engine/Cargo.toml", engine.split("\n[lints]")[0], "does not inherit the workspace lints"),
            ("Cargo.toml", root.split("[profile.release]")[0], "no [profile.release]"),
            ("Cargo.toml", root.replace('lto = "fat"\n', ""), "lacks lto"),
            ("Cargo.toml", root.replace('strip = "symbols"', 'strip = "debuginfo"'), "ships the symbol table"),
            ("Cargo.toml", root.replace('lto = "fat"', 'lto = "thin"'), 'with "fat"'),
            ("crates/app/src/poll.rs", "fn p() { let t = tokio::time::interval(D); }\n", "poll.rs:1"),
            ("release.sh", "cargo build --release -p app\n", "without --locked"),
            ("Cargo.toml", root.replace('debug = "line-tables-only"', ""), "full debug info"),
            ("Cargo.toml", root + '\n[profile.test.package."*"]\nopt-level = 2\n', "under profile.dev"),
            ("clippy.toml", "", "no clippy ban"),
            ("crates/app/src/queue.rs", "fn q() { let (a, b) = tokio::sync::mpsc::unbounded_channel::<u8>(); }\n", "unbounded channels"),
            ("Makefile", "check:\n\tcargo nextest run --workspace\n", "no tracked command runs clippy"),
            ("Makefile", "check:\n\tcargo clippy --workspace\n\tcargo nextest run --workspace\n", "never runs with --all-targets"),
            ("Makefile", "check:\n\tcargo clippy --workspace --all-targets\n\tcargo test --workspace\n", "tests share a process"),
            ("check.py", 'run(["cargo", "nextest", "run", "-p", name])\n', "mix `-p` with `--workspace`"),
            ("build.sh", "cargo build --locked --release --target-dir /tmp/other\n", "stores its own copy"),
            ("build.sh", "cargo build --locked --release --target-dir /tmp/other/target\n", "stores its own copy"),
            ("release.sh", "cargo +1.99.1 build -r -p app\n", "without --locked"),
            ("release.sh", "cargo build --profile dist -p app\n", "without --locked"),
            ("release.sh", "cargo --offline build --release -p app\n", "without --locked"),
            ("build.sh", "cargo build --locked --release --target-dir ../other/target\n", "stores its own copy"),
            ("check.sh", "cargo nextest run --profile ci -p engine\n", "mix `-p` with `--workspace`"),
            ("mise.toml", "[tools]\n", "no tracked pin"),
            ("mise.toml", '[tools]\nrust = "stable"\n', "no tracked pin"),
            ("Cargo.toml", root.replace('strip = "symbols"', 'strip = "none"'), "lacks strip"),
            ("crates/engine/Cargo.toml", engine + '\n[dependencies]\ntokio = { version = "1", features = ["full"] }\n\n[target."cfg(windows)".dependencies]\ntokio = { version = "1", features = ["net"] }\n', "tokio's `full`"),
        ]
        for name, content, expected in gaps:
            with self.subTest(expected):
                self.clean()
                if name == "clippy.toml":
                    self.write("crates/app/src/wait.rs", "fn w() { std::thread::sleep(D) }\n")
                if name.endswith("poll.rs"):
                    self.write("clippy.toml", "")
                self.write(name, content)
                report = self.audit()
                self.assertIn(expected, report)
                self.assertEqual(report.count("\n- ["), 1, report)
                for child in self.root.iterdir():
                    if child.name != ".git":
                        shutil.rmtree(child) if child.is_dir() else child.unlink()

    def test_bindings_reject_abort(self):
        self.clean()
        self.write("Cargo.toml", template("toml", "[workspace.lints.clippy]") + 'panic = "abort"\n')
        self.write("crates/engine/Cargo.toml", MEMBER.format("engine") + '\n[lib]\ncrate-type = ["cdylib"]\n\n[dependencies]\npyo3 = "0.29"\n')
        self.assertIn("a crash of the host", self.audit())

    def test_a_crate_type_chosen_in_a_build_script_counts_as_shipped(self):
        self.clean()
        self.write("Cargo.toml", template("toml", "[workspace.lints.clippy]") + 'panic = "abort"\n')
        self.assertNotIn("a crash of the host", self.audit())
        for command in ("cargo rustc --locked --release -p engine \\\n    --lib --crate-type cdylib", "cargo rustc --manifest-path crates/engine/Cargo.toml --release --locked --crate-type cdylib", "cd crates/engine && cargo rustc --release --locked --crate-type cdylib"):
            self.write("build.sh", command + "\n")
            self.assertIn("a crash of the host", self.audit(), command)
        self.clean()
        self.write("crates/bindgen/Cargo.toml", MEMBER.format("bindgen") + '\n[dependencies]\nuniffi = { version = "0.32", features = ["cli"] }\n')
        self.write("crates/bindgen/src/main.rs", "fn main() {}\n")
        self.assertIn("(none a match can find)", self.audit())

    def test_an_excluded_crate_is_its_own_workspace(self):
        self.clean()
        self.write("Cargo.toml", template("toml", "[workspace.lints.clippy]").replace("[workspace]\n", '[workspace]\nexclude = ["./tools"]\n', 1))
        self.write("tools/Cargo.toml", '[package]\nname = "tools"\nversion = "0.1.0"\n\n[lints.clippy]\nall = "warn"\n\n[profile.dev]\ndebug = 1\n')
        self.write("tools/src/lib.rs", "")
        self.assertIn("(none a match can find)", self.audit())

    def test_pins_and_continued_commands_are_read_whole(self):
        self.clean()
        (self.root / "mise.toml").unlink()
        self.write("rust-toolchain", "1.99.1\n")
        self.write("release.sh", "cargo build --release -p app \\\n    --locked\n")
        self.assertIn("(none a match can find)", self.audit())
        (self.root / "rust-toolchain").unlink()
        self.write("rust-toolchain.toml", "[toolchain]\nchannel = '1.99.1'\n")
        self.assertIn("(none a match can find)", self.audit())

    def test_many_integration_binaries(self):
        self.clean()
        for name in "abcd":
            self.write(f"crates/engine/tests/{name}.rs", "")
        self.write("crates/engine/tests/shared/mod.rs", "")
        self.assertIn("4 test binaries", self.audit())

    def test_the_default_target_folder_is_not_a_copy(self):
        self.clean()
        self.write("build.sh", 'target_dir="$root/target"\ncargo build --locked --release --target-dir "$target_dir"\ncargo build --locked --release --target-dir "$target_dir/other"\n')
        report = self.audit()
        self.assertNotIn("build.sh:2", report)
        self.assertIn("build.sh:3", report)


class ScriptTests(Fixture):
    def run_script(self, name, *arguments, **options):
        return subprocess.run(["sh", str(SKILL / "scripts" / name), *map(str, arguments)], text=True, capture_output=True, **options)

    def target(self):
        self.write("target/debug/.cargo-lock", "")
        self.write("target/CACHEDIR.TAG", "Signature: 8a477f597d28d172789f06886806bc55\n")
        return self.write("target/debug/deps/old", "x" * 4096)

    def path_without_cargo(self, answer):
        tools = self.root / "tools"
        tools.mkdir()
        fake = tools / "pgrep"
        fake.write_text(f"#!/bin/sh\nexit {answer}\n")
        fake.chmod(0o755)
        return {"PATH": f"{tools}:/usr/bin:/bin:/usr/sbin:/sbin"}

    def test_trim_clears_only_past_the_cap(self):
        idle = self.path_without_cargo(1)
        old = self.target()
        self.run_script("trim-target.sh", self.root / "target", 1, env=idle)
        self.assertTrue(old.exists())
        result = self.run_script("trim-target.sh", self.root / "target", 0, env=idle)
        self.assertFalse(old.exists(), result.stderr)
        self.assertTrue((self.root / "target/debug/.cargo-lock").exists())

    def test_trim_leaves_a_test_run_alone(self):
        old = self.target()
        result = self.run_script("trim-target.sh", self.root / "target", 0, env=self.path_without_cargo(0))
        self.assertTrue(old.exists())
        self.assertIn("left", result.stderr)

    def test_trim_keeps_the_folder_when_it_cannot_tell(self):
        old = self.target()
        for answer in (0, 2, 3):
            self.run_script("trim-target.sh", self.root / "target", 0, env=self.path_without_cargo(answer))
            self.assertTrue(old.exists(), answer)
            shutil.rmtree(self.root / "tools")
        for cap in ("1GB", "010"):
            self.assertEqual(self.run_script("trim-target.sh", self.root / "target", cap).returncode, 2)
        self.assertTrue(old.exists())

    def test_trim_never_follows_a_link(self):
        old = self.target()
        other = self.root / "other"
        other.mkdir()
        (other / "target").symlink_to(self.root / "target")
        idle = self.path_without_cargo(1)
        for spelling in ("target", "target/", "target/."):
            result = self.run_script("trim-target.sh", f"{other}/{spelling}", 0, env=idle)
            self.assertTrue(old.exists(), spelling)
            self.assertIn("left it alone", result.stderr)
        self.run_script("trim-target.sh", "./target/", 0, env=idle, cwd=self.root)
        self.assertFalse(old.exists())

    def test_trim_puts_the_output_back_when_a_run_starts_meanwhile(self):
        old = self.target()
        fingerprint = self.write("target/debug/.fingerprint/a", "")
        env = self.path_without_cargo(1)
        (self.root / "tools/pgrep").write_text(f'#!/bin/sh\n[ -e "{self.root}/asked" ] && exit 0\ntouch "{self.root}/asked"\nexit 1\n')
        result = self.run_script("trim-target.sh", self.root / "target", 0, env=env)
        self.assertIn("left it alone", result.stderr)
        self.assertTrue(old.exists() and fingerprint.exists())
        self.assertFalse((self.root / "target/debug/.trim").exists())

    def test_trim_leaves_a_program_started_from_the_folder_alone(self):
        idle = self.path_without_cargo(1)
        old = self.target()
        program = self.root / "target/debug/deps/suite-1"
        source = "#include <unistd.h>\nint main(void) { write(1, \"up\", 2); sleep(60); return 0; }\n"
        subprocess.run(["cc", "-x", "c", "-o", program, "-"], input=source, text=True, check=True)
        running = subprocess.Popen([program], stdout=subprocess.PIPE)
        try:
            self.assertEqual(running.stdout.read(2), b"up")
            result = self.run_script("trim-target.sh", self.root / "target", 0, env=idle)
            self.assertTrue(old.exists())
            self.assertIn("is running", result.stderr)
        finally:
            running.kill()
            running.communicate()
        self.run_script("trim-target.sh", self.root / "target", 0, env=idle)
        self.assertFalse(old.exists())

    def test_trim_leaves_a_build_alone(self):
        import fcntl

        idle = self.path_without_cargo(1)
        old = self.target()
        with open(self.root / "target/debug/.cargo-lock", "r+") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            result = self.run_script("trim-target.sh", self.root / "target", 0, env=idle)
        self.assertTrue(old.exists())
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_size_limit(self):
        binary = self.write("app", "x" * 100)
        self.assertEqual(self.run_script("check-size.sh", binary, 100).returncode, 0)
        over = self.run_script("check-size.sh", binary, 99)
        self.assertEqual(over.returncode, 1)
        self.assertIn("by 1", over.stderr)
        self.write("bundle/a", "x" * 60)
        self.write("bundle/inner/b c", "x" * 60)
        self.assertEqual(self.run_script("check-size.sh", self.root / "bundle", 120).returncode, 0)
        self.assertEqual(self.run_script("check-size.sh", self.root / "bundle", 119).returncode, 1)
        self.assertEqual(self.run_script("check-size.sh", self.root / "absent", 1).returncode, 1)
        self.assertEqual(self.run_script("check-size.sh", binary).returncode, 2)
        self.assertEqual(self.run_script("check-size.sh", binary, "1MB").returncode, 2)
        self.write("total", "x" * 100)
        self.assertEqual(self.run_script("check-size.sh", "total", 1, cwd=self.root).returncode, 1)
        link = self.root / "link"
        link.symlink_to(binary)
        self.assertEqual(self.run_script("check-size.sh", link, 99).returncode, 1)
        (self.root / "empty").mkdir()
        self.assertEqual(self.run_script("check-size.sh", self.root / "empty", 1).returncode, 1)
        if os.geteuid():
            (self.root / "bundle/a").chmod(0)
            self.assertEqual(self.run_script("check-size.sh", self.root / "bundle", 1000).returncode, 1)


if __name__ == "__main__":
    unittest.main()
