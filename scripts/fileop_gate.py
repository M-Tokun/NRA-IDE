"""Block committing or pushing local-only file-operation reports, and provide helpers for commit.py.

AGENTS.md §8「ファイル操作の報告」と skills/file-operation-report/SKILL.md の機械的ゲート。

ファイル操作報告書はローカル専用（local_reports/file_operations/*.md）とし、
Git の commit・push に含めることを禁止する。
push 前の検査では、送信範囲（base..head）に報告書が追加・変更・改名されていないことを検証する。
削除・改名等の操作に対するローカル報告書の存在照合は scripts/commit.py がディスク上で行う。

報告書はパスを`AI-IDE-NRA`配下の形（例`NRA-IDE/theory/AXIOMS.md`）で書くため、
Gitが返すリポジトリ相対パス（例`theory/AXIOMS.md`）の部分一致で照合する。

frontmatterの解析規則は`id_gate.py`と同じだが、`python -I`（isolated modeでは
スクリプトのディレクトリがsys.pathに入らない）でも動くよう、ここに複製する。
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from typing import Mapping, Sequence


EXIT_PASS = 0
EXIT_FINDINGS = 1
EXIT_GATE_ERROR = 2

REPORT_PREFIX = "local_reports/file_operations/"
LEGACY_REPORT_PREFIX = "audit/file_operations/"
REPORT_NAME_PREFIX = "ファイル操作報告"
REPORT_EXTENSION = ".md"
REQUIRED_KEYS = ("id", "kind", "created", "title")
REPORT_ID_PATTERN = re.compile(r"REPORT-FILEOP-\d{8}-\d{4}")


class GateError(Exception):
    pass


@dataclass(frozen=True)
class Finding:
    rule: str
    path: str
    detail: str


def run_git(repo: pathlib.Path, *arguments: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *arguments],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        message = result.stderr.decode("utf-8", "replace").strip()
        raise GateError(f"git {' '.join(arguments[:2])} failed: {message}")
    return result.stdout


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Return the top-level `key: value` pairs of a leading `---` block, or None."""
    lines = text.lstrip(chr(0xFEFF)).splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    values: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return values
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*?)\s*$", line)
        if match:
            value = re.sub(r"\s+#.*$", "", match.group(2)).strip()
            values[match.group(1)] = value.strip("\"'")
    return None


def is_report(path: str) -> bool:
    norm = path.replace("\\", "/")
    if not norm.endswith(REPORT_EXTENSION):
        return False
    name = pathlib.PurePosixPath(norm).name
    return (
        norm.startswith(REPORT_PREFIX)
        or norm.startswith(LEGACY_REPORT_PREFIX)
        or name.startswith(REPORT_NAME_PREFIX)
    )


def read_local_reports(repo: pathlib.Path) -> dict[str, str]:
    """Read local-only report markdown files from local_reports/file_operations/."""
    folder = repo / REPORT_PREFIX
    if not folder.is_dir():
        return {}
    contents: dict[str, str] = {}
    for entry in sorted(folder.iterdir()):
        if not entry.is_file() or not entry.name.endswith(REPORT_EXTENSION):
            continue
        rel = f"{REPORT_PREFIX}{entry.name}"
        try:
            contents[rel] = entry.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
    return contents


def parse_name_status(raw: bytes) -> tuple[list[str], list[tuple[str, str]]]:
    """Split `--name-status -z` output into deleted paths and (old, new) rename pairs.

    A status field is followed by one path, except R/C which carry two.
    """
    tokens = [item.decode("utf-8") for item in raw.split(b"\0") if item]
    deleted: list[str] = []
    renamed: list[tuple[str, str]] = []
    index = 0
    while index < len(tokens):
        status = tokens[index]
        if status[:1] in ("R", "C"):
            if index + 2 >= len(tokens):
                raise GateError("malformed name-status output")
            renamed.append((tokens[index + 1], tokens[index + 2]))
            index += 3
            continue
        if index + 1 >= len(tokens):
            raise GateError("malformed name-status output")
        if status[:1] == "D":
            deleted.append(tokens[index + 1])
        index += 2
    return deleted, renamed


def mentions(text: str, path: str) -> bool:
    """A report may write the path with either separator."""
    return path in text or path.replace("/", "\\") in text


def read_reports(repo: pathlib.Path, head: str, paths: Sequence[str]) -> dict[str, str]:
    """Read report blobs by object id; `git show rev:path` fails on long Windows paths."""
    wanted = set(paths)
    oids: dict[str, str] = {}
    for entry in run_git(repo, "ls-tree", "-r", "-z", head).split(b"\0"):
        if not entry:
            continue
        meta, _, raw_path = entry.partition(b"\t")
        path = raw_path.decode("utf-8")
        if path in wanted:
            oids[path] = meta.split()[2].decode("ascii")
    contents: dict[str, str] = {}
    for path, oid in oids.items():
        blob = run_git(repo, "cat-file", "blob", oid)
        try:
            contents[path] = blob.decode("utf-8")
        except UnicodeDecodeError as error:
            raise GateError(f"not valid UTF-8: {path}") from error
    return contents


def check_reports(reports: Mapping[str, str]) -> list[Finding]:
    findings: list[Finding] = []
    for path in sorted(reports):
        frontmatter = parse_frontmatter(reports[path])
        if frontmatter is None:
            findings.append(Finding("NO_FRONTMATTER", path, "frontmatter (--- block at line 1) is missing"))
            continue
        for key in REQUIRED_KEYS:
            if not frontmatter.get(key):
                findings.append(Finding("MISSING_KEY", path, f"required key is missing or empty: {key}"))
        identifier = frontmatter.get("id", "")
        if identifier and not REPORT_ID_PATTERN.fullmatch(identifier):
            findings.append(Finding("BAD_REPORT_ID", path,
                                    f"id does not match {REPORT_ID_PATTERN.pattern}: {identifier}"))
    return findings


def evaluate_range(repo: pathlib.Path, base: str, head: str):
    """Verify that no file-operation report is added, modified, or renamed into base..head."""
    changed = [
        item.decode("utf-8")
        for item in run_git(repo, "diff", "--name-only", "-z", "-M", "--diff-filter=AMR", base, head).split(b"\0")
        if item
    ]
    forbidden = sorted(path for path in changed if is_report(path))
    findings = [
        Finding(
            "FORBIDDEN_REPORT",
            path,
            "file-operation report is local-only and must not be committed or pushed",
        )
        for path in forbidden
    ]
    return changed, {path: "" for path in forbidden}, findings


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Block pushed ranges that add, modify, or rename local-only file-operation reports."
    )
    parser.add_argument("--repo", type=pathlib.Path, default=pathlib.Path.cwd())
    parser.add_argument("--base")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--json", action="store_true")
    arguments = parser.parse_args(argv)
    repo = arguments.repo.resolve()

    try:
        if not arguments.base:
            raise GateError("--base is required")
        changed, forbidden, findings = evaluate_range(repo, arguments.base, arguments.head)
    except GateError as error:
        print(f"FILEOP_GATE: error: {error}", file=sys.stderr)
        return EXIT_GATE_ERROR

    if arguments.json:
        print(json.dumps({"schema_version": 1, "status": "FAIL" if findings else "PASS",
                          "scanned_files": len(changed), "report_files": len(forbidden),
                          "base": arguments.base, "head": arguments.head,
                          "findings": [asdict(f) for f in findings]}, ensure_ascii=True))
        return EXIT_FINDINGS if findings else EXIT_PASS
    print(f"FILEOP_GATE: checked {len(changed)} changed path(s) for forbidden file-operation reports")
    for finding in findings:
        print(json.dumps(asdict(finding)))
    if findings:
        print(f"FILEOP_GATE: FAIL ({len(findings)} finding(s))", file=sys.stderr)
        return EXIT_FINDINGS
    print("FILEOP_GATE: PASS")
    return EXIT_PASS


if __name__ == "__main__":
    sys.exit(main())
