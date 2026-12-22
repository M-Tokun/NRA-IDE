"""scripts/commit.py（commit の固定入口）の試験。一時リポジトリで実行し、実リポジトリには触れない。"""
from __future__ import annotations

import contextlib
import io
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import approval  # noqa: E402
import commit  # noqa: E402

REPORT = """---
id: REPORT-FILEOP-20261126-1200
kind: report
created: 2026-11-26
title: test
---
{body}
"""


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True).stdout


class CommitGateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = pathlib.Path(self.tmp.name).resolve()
        git(self.repo, "init", "-q", "-b", "master")
        git(self.repo, "config", "user.name", "t")
        git(self.repo, "config", "user.email", "t@example.invalid")
        git(self.repo, "config", "commit.gpgsign", "false")
        (self.repo / "a.txt").write_text("alpha\n", encoding="utf-8")
        (self.repo / "b.txt").write_text("beta\n", encoding="utf-8")
        (self.repo / "empty.txt").write_text("", encoding="utf-8")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "init")
        self.saved = (commit.ROOT, commit.LOG_DIR, approval.APPROVAL_DIR)
        commit.ROOT = self.repo
        commit.LOG_DIR = self.repo / "local_reports" / "commit_gate"
        approval.APPROVAL_DIR = self.repo / ".agent_state" / "approvals"
        self.msg = self.repo / "msg.txt"
        self.msg.write_text("test commit\n", encoding="utf-8")

    def tearDown(self):
        commit.ROOT, commit.LOG_DIR, approval.APPROVAL_DIR = self.saved
        self.tmp.cleanup()

    def run_commit(self, *paths):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = commit.main(["run", "--paths", *paths, "--message-file", str(self.msg)])
        lines = out.getvalue().strip().splitlines()
        return code, lines

    def head_count(self):
        return int(git(self.repo, "rev-list", "--count", "HEAD").decode().strip())

    def test_no_approval_stops_without_staging(self):
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        code, lines = self.run_commit("a.txt")
        self.assertEqual((code, lines[-2:]), (1, ["reason: NO_APPROVAL", "STOP"]))
        self.assertEqual(git(self.repo, "diff", "--cached", "--name-only"), b"")

    def test_push_approval_does_not_allow_commit(self):
        approval.write("push", plan="p.json")
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        code, lines = self.run_commit("a.txt")
        self.assertEqual(lines[-2], "reason: NO_APPROVAL")

    def test_normal_commit_and_single_use(self):
        approval.write("commit")
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        code, lines = self.run_commit("a.txt")
        self.assertEqual((code, lines[-1]), (0, "DONE"))
        self.assertEqual(self.head_count(), 2)
        self.assertFalse((approval.APPROVAL_DIR / "commit.json").exists())
        (self.repo / "b.txt").write_text("changed\n", encoding="utf-8")
        code, lines = self.run_commit("b.txt")
        self.assertEqual(lines[-2], "reason: NO_APPROVAL")

    def test_stage_failure_records_git_error_in_log_only(self):
        approval.write("commit")
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        (self.repo / ".git" / "index.lock").write_text("", encoding="utf-8")  # git add を確実に失敗させる
        code, lines = self.run_commit("a.txt")
        self.assertEqual((code, lines), (1, ["reason: STAGE_FAILED", "STOP"]))  # 画面には detail を出さない
        record = json.loads((commit.LOG_DIR / "commit_log.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual((record["result"], record["reason"]), ("STOP", "STAGE_FAILED"))
        self.assertRegex(record["detail"], r"^git add rc=\d+: ")
        self.assertIn("index.lock", record["detail"])
        self.assertLessEqual(len(record["detail"]), 260)
        self.assertEqual(self.head_count(), 1)

    def test_failure_detail_prefers_fatal_line_and_handles_empty_stderr(self):
        class Done:
            returncode = 128
            stderr = b"warning: unable to access x: Permission denied\nfatal: boom\nhint: later\n"
        self.assertEqual(commit._failure_detail("add", Done), "git add rc=128: fatal: boom")
        Done.stderr = b"warning: only a warning\n"
        self.assertEqual(commit._failure_detail("add", Done), "git add rc=128: warning: only a warning")
        Done.stderr = b""
        self.assertEqual(commit._failure_detail("rm", Done), "git rm rc=128: (no stderr)")

    def test_extra_staged_file_stops(self):
        approval.write("commit")
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        (self.repo / "b.txt").write_text("changed\n", encoding="utf-8")
        git(self.repo, "add", "b.txt")
        code, lines = self.run_commit("a.txt")
        self.assertEqual(lines[-2], "reason: CACHED_DIFFERS")
        self.assertEqual(self.head_count(), 1)

    def test_delete_without_report_stops(self):
        approval.write("commit")
        (self.repo / "b.txt").unlink()
        code, lines = self.run_commit("b.txt")
        self.assertEqual(lines[-2], "reason: FILEOP_REPORT_MISSING")

    def test_delete_with_local_report_passes(self):
        approval.write("commit")
        (self.repo / "b.txt").unlink()
        self.write_report("DEL NRA-IDE/b.txt")
        code, lines = self.run_commit("b.txt")
        self.assertEqual((code, lines[-1]), (0, "DONE"))

    def test_committing_report_is_forbidden(self):
        approval.write("commit")
        (self.repo / "b.txt").unlink()
        self.write_report("DEL NRA-IDE/b.txt")
        code, lines = self.run_commit("b.txt", "local_reports/file_operations/r.md")
        self.assertEqual(lines[-2], "reason: FILEOP_REPORT_FORBIDDEN")
        self.assertEqual(self.head_count(), 1)

    def test_committing_legacy_audit_report_is_forbidden(self):
        approval.write("commit")
        legacy = self.repo / "audit" / "file_operations" / "r.md"
        legacy.parent.mkdir(parents=True, exist_ok=True)
        legacy.write_text(REPORT.format(body="DEL NRA-IDE/b.txt"), encoding="utf-8")
        code, lines = self.run_commit("audit/file_operations/r.md")
        self.assertEqual(lines[-2], "reason: FILEOP_REPORT_FORBIDDEN")
        self.assertEqual(self.head_count(), 1)

    def write_report(self, body, name="r.md"):
        report = self.repo / "local_reports" / "file_operations" / name
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(REPORT.format(body=body), encoding="utf-8")

    def test_already_staged_delete_with_report_passes(self):
        # 2026-11-27 の不具合：git rm 済み（作業ツリーにも index にもない）だと git add が失敗した
        approval.write("commit")
        git(self.repo, "rm", "-q", "b.txt")
        self.write_report("DEL NRA-IDE/b.txt")
        code, lines = self.run_commit("b.txt")
        self.assertEqual((code, lines[-1]), (0, "DONE"))
        self.assertEqual(git(self.repo, "ls-files", "b.txt"), b"")

    def test_delete_and_edit_mixed_passes(self):
        approval.write("commit")
        (self.repo / "b.txt").unlink()
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        self.write_report("DEL NRA-IDE/b.txt")
        code, lines = self.run_commit("a.txt", "b.txt")
        self.assertEqual((code, lines[-1]), (0, "DONE"))
        self.assertEqual(self.head_count(), 2)

    def test_nonexistent_path_stops_with_cached_differs(self):
        approval.write("commit")
        (self.repo / "a.txt").write_text("changed\n", encoding="utf-8")
        code, lines = self.run_commit("a.txt", "never.txt")
        self.assertEqual(lines[-2], "reason: CACHED_DIFFERS")
        self.assertEqual(self.head_count(), 1)

    def test_report_without_frontmatter_stops(self):
        approval.write("commit")
        (self.repo / "b.txt").unlink()
        report = self.repo / "local_reports" / "file_operations" / "r.md"
        report.parent.mkdir(parents=True)
        report.write_text("DEL b.txt\n", encoding="utf-8")
        code, lines = self.run_commit("b.txt")
        self.assertEqual(lines[-2], "reason: FILEOP_REPORT_MISSING")

    def test_restore_without_report_stops(self):
        git(self.repo, "rm", "-q", "b.txt")
        git(self.repo, "commit", "-q", "-m", "delete")
        approval.write("commit")
        (self.repo / "b.txt").write_text("beta\n", encoding="utf-8")
        code, lines = self.run_commit("b.txt")
        self.assertEqual(lines[-2], "reason: FILEOP_REPORT_MISSING")

    def test_copy_without_report_stops(self):
        approval.write("commit")
        (self.repo / "c.txt").write_text("alpha\n", encoding="utf-8")
        code, lines = self.run_commit("c.txt")
        self.assertEqual(lines[-2], "reason: FILEOP_REPORT_MISSING")

    def test_new_file_passes(self):
        approval.write("commit")
        (self.repo / "new.txt").write_text("brand new\n", encoding="utf-8")
        (self.repo / "new_empty.txt").write_text("", encoding="utf-8")
        code, lines = self.run_commit("new.txt", "new_empty.txt")
        self.assertEqual((code, lines[-1]), (0, "DONE"))

    def test_path_outside_repository_stops(self):
        approval.write("commit")
        code, lines = self.run_commit(str(self.repo.parent / "outside.txt"))
        self.assertEqual(lines[-2], "reason: BAD_ARGUMENTS")

    def test_case_only_rename_with_edit_and_report_passes(self):
        (self.repo / "upper.MD").write_text("# Upper\n\nbody\n", encoding="utf-8")
        git(self.repo, "add", "upper.MD")
        git(self.repo, "commit", "-q", "-m", "add upper")
        git(self.repo, "mv", "upper.MD", "upper.__tmp__.md")
        git(self.repo, "mv", "upper.__tmp__.md", "upper.md")
        (self.repo / "upper.md").write_text("---\nid: NOTE-UPPER-20261211\n---\n\n# Upper\n\nbody\n", encoding="utf-8")
        self.write_report("MOVE NRA-IDE/upper.MD -> NRA-IDE/upper.md")
        approval.write("commit")
        code, lines = self.run_commit("upper.MD", "upper.md")
        self.assertEqual((code, lines[-1]), (0, "DONE"))
        tracked = git(self.repo, "ls-files").decode("utf-8").splitlines()
        self.assertIn("upper.md", tracked)
        self.assertNotIn("upper.MD", tracked)

    def test_last_line_vocabulary(self):
        code, lines = self.run_commit("a.txt")
        self.assertIn(lines[-1], {"STOP", "DONE"})


if __name__ == "__main__":
    unittest.main()
