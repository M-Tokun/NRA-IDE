from __future__ import annotations

import datetime
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_ROOT = REPO_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_ROOT))

import assign_frontmatter


class AssignFrontmatterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        (REPO_ROOT / "local_reports").mkdir(exist_ok=True)

    def git(self, repo: pathlib.Path, *args: str, commit_date: str | None = None) -> None:
        env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        if commit_date:
            env["GIT_AUTHOR_DATE"] = commit_date
            env["GIT_COMMITTER_DATE"] = commit_date
        subprocess.run(
            ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
        )

    def init_mini_repo(self, directory: str) -> pathlib.Path:
        repo = pathlib.Path(directory)
        self.git(repo, "init", "-q")
        (repo / "id_gate_policy.json").write_text(
            (REPO_ROOT / "id_gate_policy.json").read_text(encoding="utf-8"),
            encoding="utf-8",
            newline="\n",
        )
        (repo / "id_gate_baseline.json").write_text(
            json.dumps({"schema_version": 1, "exempt_paths": [], "known_unresolved_related": []}),
            encoding="utf-8",
            newline="\n",
        )
        (repo / "note").mkdir()
        return repo

    def test_document_date_beats_oldest_commit_and_ignores_code_fence(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "local_reports") as tmp:
            repo = self.init_mini_repo(tmp)
            # Case A: code fence has a date, no header date -> must fall back to oldest commit, not code fence.
            doc_code = "# Title A\n\n```json\n{\"task_id\": \"x-20260731\"}\n```\n"
            # Case B: header block has Japanese date earlier than oldest commit -> must pick header date.
            doc_hdr = "# Title B\n\n設計案 v0.1 — 2026年11月15日\n\n本文\n"
            (repo / "note" / "a.md").write_text(doc_code, encoding="utf-8", newline="\n")
            (repo / "note" / "b.md").write_text(doc_hdr, encoding="utf-8", newline="\n")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-q", "-m", "initial", commit_date="2026-11-16T10:00:00+09:00")

            d_a, src_a, _ = assign_frontmatter.resolve_created_date(repo, "note/a.md", doc_code, is_tracked=True)
            d_b, src_b, _ = assign_frontmatter.resolve_created_date(repo, "note/b.md", doc_hdr, is_tracked=True)
            self.assertEqual((d_a, src_a), ("2026-11-16", "oldest_commit"))
            self.assertEqual((d_b, src_b), ("2026-11-15", "document_text"))

    def test_untracked_without_date_uses_today(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "local_reports") as tmp:
            repo = self.init_mini_repo(tmp)
            d, src, _ = assign_frontmatter.resolve_created_date(
                repo,
                "note/new.md",
                "# Fresh Note\n",
                is_tracked=False,
                today=datetime.date(2026, 12, 11),
            )
            self.assertEqual((d, src), ("2026-12-11", "today_untracked"))

    def test_scan_detects_uppercase_md_extension_refs_and_h4_risks(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "local_reports") as tmp:
            repo = self.init_mini_repo(tmp)
            (repo / "note" / "target.MD").write_text("# Target\n\nline\n", encoding="utf-8", newline="\n")
            (repo / "note" / "review.md").write_text(
                "See [target.MD](./target.MD) L1-L3 for details.\n",
                encoding="utf-8",
                newline="\n",
            )
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-q", "-m", "add")

            summary, reports = assign_frontmatter.scan_repository(repo)
            self.assertEqual(summary["non_lowercase_extensions"], ["note/target.MD"])
            target_rep = [r for r in reports if r.path == "note/target.MD"][0]
            self.assertFalse(target_rep.extension_ok)
            self.assertEqual(len(target_rep.extension_refs), 1)
            self.assertEqual(len(target_rep.h4_risks), 1)

            # Write must block on uppercase extension and on H4 without --allow-h4.
            rc = assign_frontmatter.main(["--repo", str(repo), "--paths", "note/target.MD", "--write"])
            self.assertEqual(rc, 1)

    def test_write_inserts_valid_frontmatter_when_safe(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "local_reports") as tmp:
            repo = self.init_mini_repo(tmp)
            target = repo / "note" / "clean_doc.md"
            target.write_text("# Clean Doc\n\nBody text.\n", encoding="utf-8", newline="\n")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-q", "-m", "add", commit_date="2026-08-01T09:00:00+09:00")

            rc = assign_frontmatter.main(["--repo", str(repo), "--paths", "note/clean_doc.md", "--write"])
            self.assertEqual(rc, 0)
            written = target.read_text(encoding="utf-8")
            self.assertIn("created: 2026-08-01", written)
            self.assertTrue(written.endswith("# Clean Doc\n\nBody text.\n"))

    def test_staged_git_mv_rename_preserves_oldest_commit_date(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "local_reports") as tmp:
            repo = self.init_mini_repo(tmp)
            old_path = repo / "note" / "legacy.MD"
            old_path.write_text("# Legacy Doc\n\nBody.\n", encoding="utf-8", newline="\n")
            self.git(repo, "add", ".")
            self.git(repo, "commit", "-q", "-m", "old commit", commit_date="2026-08-01T09:00:00+09:00")

            # Two-step git mv simulating .MD -> .md rename before committing.
            self.git(repo, "mv", "note/legacy.MD", "note/legacy.__tmp__.md")
            self.git(repo, "mv", "note/legacy.__tmp__.md", "note/legacy.md")

            rc = assign_frontmatter.main(["--repo", str(repo), "--paths", "note/legacy.md", "--write"])
            self.assertEqual(rc, 0)
            written = (repo / "note" / "legacy.md").read_text(encoding="utf-8")
            self.assertIn("created: 2026-08-01", written)
            self.assertIn("id: NOTE-LEGACY-20260801", written)


if __name__ == "__main__":
    unittest.main()
