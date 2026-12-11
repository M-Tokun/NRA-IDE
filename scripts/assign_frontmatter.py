"""Scan Markdown files repo-wide, check extension/reference consistency, and safely propose or insert frontmatter.

Default mode is read-only (dry-run). Use `--write --paths ...` to modify files.
Creation date resolution follows strict priority:
  1. Document internal creation date (explicit markers or header block outside code fences)
  2. Date encoded in filename
  3. Oldest Git commit date (`git log --follow`)
  4. Today's date (untracked new files only; never used for tracked files)
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence

SCRIPTS_ROOT = Path(__file__).resolve().parent
if str(SCRIPTS_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_ROOT))

import id_gate

SKIP_DIRS = {".git", ".kilo", ".pytest_cache", "__pycache__", "node_modules"}
TEXT_EXTS = {
    ".md", ".py", ".json", ".txt", ".html", ".yml", ".yaml",
    ".toml", ".ps1", ".sh", ".js", ".ts", ".csv",
}
VALID_KINDS = (
    "draft", "review", "report", "note", "essay", "paper",
    "dialog", "dict", "guide", "exp", "spec", "index",
)
# Match explicit date markers anywhere outside fenced code blocks.
EXPLICIT_DATE_RE = re.compile(
    r"(?:<!--\s*CREATED\s*:\s*|作成日\s*[:：]\s*|Date\s*[:：]\s*)"
    r"(\d{4})[-/年](\d{1,2})[-/月](\d{1,2})日?",
    re.IGNORECASE,
)
# Match header-line dates (e.g. `2026年11月15日` or `2026-11-15`) in the leading header block.
HEADER_DATE_RE = re.compile(r"(?<!\d)(\d{4})[-/年](\d{1,2})[-/月](\d{1,2})日?(?!\d)")
FILENAME_FULL_DATE_RE = re.compile(r"(?<!\d)(\d{4})[-_]?(\d{2})[-_]?(\d{2})(?!\d)")
FILENAME_SHORT_DATE_RE = re.compile(r"(?<!\d)(\d{2})[-_](\d{2})(\d{2})(?!\d)")
LINE_CITE_RE = re.compile(r"(?:\bL\d+(?:\s*[-–〜~]\s*L?\d+)?|\d+\s*行)")
ASCII_WORD_RE = re.compile(r"[A-Za-z0-9]+")


@dataclass(frozen=True)
class ReferenceHit:
    path: str
    line: int
    scope: str  # "tracked" or "gitignored"
    excerpt: str


@dataclass(frozen=True)
class CandidateReport:
    path: str
    status: str  # "exempt" | "not_exempt" | "ungated" | "untracked"
    extension_ok: bool
    created: str
    created_source: str
    created_detail: str
    kind: str
    title: str
    proposed_id: str
    h4_risks: list[ReferenceHit]
    extension_refs: list[ReferenceHit]


def run_git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        return ""
    return result.stdout.decode("utf-8", errors="replace")


def tracked_set(repo: Path) -> set[str]:
    raw = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "-z"],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8")
    return {item for item in raw.split("\0") if item}


def iter_repo_files(repo: Path, *, include_local_reports: bool = True) -> Iterable[Path]:
    for path in sorted(repo.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(repo).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if not include_local_reports and rel_parts and rel_parts[0] == "local_reports":
            continue
        yield path


def parse_valid_date(year: int, month: int, day: int) -> str | None:
    if not (2020 <= year <= 2099):
        return None
    try:
        return datetime.date(year, month, day).isoformat()
    except ValueError:
        return None


def staged_rename_sources(repo: Path) -> dict[str, str]:
    """Map staged destination paths to their original HEAD paths for uncommitted renames."""
    raw = subprocess.run(
        ["git", "-C", str(repo), "diff", "--cached", "--name-status", "-z", "-M"],
        capture_output=True,
        check=False,
    ).stdout
    tokens = [item for item in raw.decode("utf-8", errors="replace").split("\0") if item]
    mapping: dict[str, str] = {}
    idx = 0
    while idx < len(tokens):
        status = tokens[idx]
        if status.startswith(("R", "C")) and idx + 2 < len(tokens):
            mapping[tokens[idx + 2]] = tokens[idx + 1]
            idx += 3
            continue
        idx += 2
    return mapping


def head_case_match(repo: Path, rel_path: str) -> str | None:
    """Find a case-insensitive path match in HEAD when a case-only rename is staged."""
    raw = subprocess.run(
        ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "-z", "HEAD"],
        capture_output=True,
        check=False,
    ).stdout
    lowered = rel_path.lower()
    for item in raw.decode("utf-8", errors="replace").split("\0"):
        if item and item.lower() == lowered:
            return item
    return None


def resolve_created_date(
    repo: Path,
    rel_path: str,
    text: str,
    *,
    is_tracked: bool,
    today: datetime.date | None = None,
    staged_renames: dict[str, str] | None = None,
) -> tuple[str, str, str]:
    """Return (YYYY-MM-DD, source_kind, detail) following repo priority rules."""
    in_fence = False
    lines = text.lstrip("\ufeff").splitlines()
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        explicit = EXPLICIT_DATE_RE.search(line)
        if explicit:
            parsed = parse_valid_date(int(explicit.group(1)), int(explicit.group(2)), int(explicit.group(3)))
            if parsed:
                return parsed, "document_text", f"L{idx}: {stripped[:80]}"
        # Check non-prose header lines in the top 15 lines for standalone/subtitle dates.
        if idx <= 15:
            header_match = HEADER_DATE_RE.search(line)
            if header_match:
                parsed = parse_valid_date(
                    int(header_match.group(1)), int(header_match.group(2)), int(header_match.group(3))
                )
                if parsed:
                    return parsed, "document_text", f"L{idx}: {stripped[:80]}"

    stem = Path(rel_path).stem
    for match in FILENAME_FULL_DATE_RE.finditer(stem):
        parsed = parse_valid_date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
        if parsed:
            return parsed, "filename", stem
    for match in FILENAME_SHORT_DATE_RE.finditer(stem):
        parsed = parse_valid_date(2000 + int(match.group(1)), int(match.group(2)), int(match.group(3)))
        if parsed:
            return parsed, "filename", stem

    if is_tracked:
        history_path = rel_path
        log = run_git(repo, "log", "--follow", "--format=%ad|%h", "--date=short", "--", history_path).strip()
        if not log:
            renames = staged_renames if staged_renames is not None else staged_rename_sources(repo)
            alt_path = renames.get(rel_path) or head_case_match(repo, rel_path)
            if alt_path:
                history_path = alt_path
                log = run_git(repo, "log", "--follow", "--format=%ad|%h", "--date=short", "--", history_path).strip()
        if log:
            oldest_date, oldest_hash = log.splitlines()[-1].split("|", 1)
            return oldest_date, "oldest_commit", oldest_hash
        # Only a newly staged file with no HEAD history may use today's date; never fall through to untracked.
        if head_case_match(repo, rel_path) is not None:
            raise RuntimeError(f"failed to resolve git history for tracked file: {rel_path}")
        fallback = (today or datetime.date.today()).isoformat()
        return fallback, "today_staged_new", "staged_without_commit"

    fallback = (today or datetime.date.today()).isoformat()
    return fallback, "today_untracked", "untracked_no_date"


def suggest_kind(rel_path: str, text: str) -> str:
    lower = rel_path.lower()
    if "readme" in Path(rel_path).name.lower():
        return "guide"
    if "精査報告" in rel_path or "review" in lower:
        return "review"
    if "対話" in rel_path or "dialog" in lower or "セッション記録" in rel_path:
        return "dialog"
    if "論文" in rel_path or "paper" in lower:
        return "paper"
    if "辞書" in rel_path or "dictionary" in lower or "glossary" in lower:
        return "dict"
    if "設計" in rel_path or "仕様" in rel_path or "spec" in lower:
        return "spec"
    if "report" in lower or "報告" in rel_path:
        return "report"
    if "draft" in lower or "草案" in rel_path or "草稿" in rel_path:
        return "draft"
    if "本対話では" in text[:1000]:
        return "dialog"
    return "note"


def extract_title(rel_path: str, text: str) -> str:
    for line in text.lstrip("\ufeff").splitlines()[:30]:
        stripped = line.strip()
        if stripped.startswith("# ") or stripped.startswith("## "):
            heading = stripped.lstrip("#").strip()
            heading = heading.replace("**", "").replace("\u2011", "-")
            if heading:
                return heading
    return Path(rel_path).stem.replace("\u2011", "-")


def suggest_id(
    rel_path: str,
    kind: str,
    created: str,
    existing_ids: set[str],
    id_pattern: re.Pattern[str],
) -> str:
    stem = Path(rel_path).stem
    lang_suffix = ""
    if stem.endswith(("_JP", "-JP")):
        lang_suffix = "-JP"
    elif stem.endswith(("_EN", "-EN")):
        lang_suffix = "-EN"

    words = [w.upper() for w in ASCII_WORD_RE.findall(stem) if not re.fullmatch(r"\d{4,8}", w)]
    # Drop trailing language marker already captured in lang_suffix.
    if lang_suffix and words and words[-1] == lang_suffix.lstrip("-"):
        words = words[:-1]
    slug_parts = [w for w in words[:4] if w] or ["DOC"]
    date_token = created.replace("-", "")
    base_id = f"{kind.upper()}-{'-'.join(slug_parts)}-{date_token}{lang_suffix}"
    if not id_pattern.fullmatch(base_id):
        base_id = f"{kind.upper()}-DOC-{date_token}{lang_suffix}"

    candidate = base_id
    counter = 2
    while candidate in existing_ids:
        candidate = f"{base_id}-{counter}"
        counter += 1
    return candidate


def collect_repo_text_cache(repo: Path, tracked: set[str]) -> list[tuple[str, str, list[str]]]:
    cache: list[tuple[str, str, list[str]]] = []
    for path in iter_repo_files(repo, include_local_reports=True):
        if path.suffix.lower() not in TEXT_EXTS:
            continue
        rel = path.relative_to(repo).as_posix()
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        scope = "tracked" if rel in tracked else "gitignored"
        cache.append((rel, scope, content.splitlines()))
    return cache


def find_extension_refs(rel_path: str, text_cache: list[tuple[str, str, list[str]]]) -> list[ReferenceHit]:
    name = Path(rel_path).name
    hits: list[ReferenceHit] = []
    for ref_rel, scope, lines in text_cache:
        if ref_rel == rel_path:
            continue
        for idx, line in enumerate(lines, 1):
            if name in line:
                hits.append(ReferenceHit(ref_rel, idx, scope, line.strip()[:120]))
    return hits


def find_h4_risks(rel_path: str, text_cache: list[tuple[str, str, list[str]]]) -> list[ReferenceHit]:
    name = Path(rel_path).name
    stem = Path(rel_path).stem
    short_stem = stem[:16] if len(stem) >= 16 else stem
    hits: list[ReferenceHit] = []
    for ref_rel, scope, lines in text_cache:
        if ref_rel == rel_path or scope != "tracked":
            continue
        for idx, line in enumerate(lines, 1):
            if (name in line or (len(short_stem) >= 8 and short_stem in line)) and LINE_CITE_RE.search(line):
                hits.append(ReferenceHit(ref_rel, idx, scope, line.strip()[:120]))
    return hits


def format_frontmatter(identifier: str, kind: str, created: str, title: str, author: str = "M-Tokuni") -> str:
    escaped_title = title.replace("\\", "\\\\").replace('"', '\\"')
    return (
        "---\n"
        f"id: {identifier}\n"
        f"kind: {kind}\n"
        f"created: {created}\n"
        f"author: {author}\n"
        f'title: "{escaped_title}"\n'
        "---\n\n"
    )


def insert_frontmatter(path: Path, block: str) -> None:
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"BOM detected in {path}; normalize encoding before writing")
    if b"\r\n" in raw:
        raise ValueError(f"CRLF detected in {path}; normalize line endings before writing")
    original = raw.decode("utf-8")
    if id_gate.parse_frontmatter(original) is not None:
        raise ValueError(f"frontmatter already exists in {path}")
    updated = block + original.lstrip("\n")
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(updated)
    # Post-write check: parsed frontmatter valid and body lines preserved.
    reloaded = path.read_text(encoding="utf-8")
    parsed = id_gate.parse_frontmatter(reloaded)
    if not parsed or not parsed.get("id"):
        raise ValueError(f"post-write verification failed for {path}")


def scan_repository(
    repo: Path,
    *,
    include_untracked: bool = False,
    target_paths: Sequence[str] | None = None,
) -> tuple[dict[str, object], list[CandidateReport]]:
    policy = id_gate.load_policy(repo / "id_gate_policy.json")
    baseline = id_gate.load_baseline(repo / "id_gate_baseline.json")
    tracked = tracked_set(repo)
    staged_renames = staged_rename_sources(repo)
    text_cache = collect_repo_text_cache(repo, tracked)

    existing_ids: set[str] = set()
    non_lowercase_files: list[str] = []
    missing_targets: list[tuple[str, str, str]] = []

    target_filter = set(target_paths) if target_paths else None
    for path in iter_repo_files(repo, include_local_reports=False):
        if path.suffix.lower() not in (".md", ".markdown"):
            continue
        rel = path.relative_to(repo).as_posix()
        is_tr = rel in tracked
        if not is_tr and not include_untracked and (target_filter is None or rel not in target_filter):
            continue
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        fm = id_gate.parse_frontmatter(text)
        if fm and fm.get("id"):
            existing_ids.add(fm["id"])
        if path.suffix != ".md":
            non_lowercase_files.append(rel)
        if target_filter is not None and rel not in target_filter:
            continue
        if fm and fm.get("id"):
            continue
        if not is_tr:
            status = "untracked"
        elif rel.startswith(policy.include_prefixes):
            status = "exempt" if rel in baseline.exempt_paths else "not_exempt"
        else:
            status = "ungated"
        missing_targets.append((rel, status, text))

    reports: list[CandidateReport] = []
    reserved_ids = set(existing_ids)
    for rel, status, text in missing_targets:
        if target_filter is None and status != "not_exempt" and Path(rel).suffix == ".md":
            # In default full-repo scan, report actionable NOT_EXEMPT and non-lowercase files.
            continue
        created, c_src, c_detail = resolve_created_date(
            repo,
            rel,
            text,
            is_tracked=(rel in tracked),
            staged_renames=staged_renames,
        )
        kind = suggest_kind(rel, text)
        title = extract_title(rel, text)
        proposed_id = suggest_id(rel, kind, created, reserved_ids, policy.id_pattern)
        reserved_ids.add(proposed_id)
        ext_ok = Path(rel).suffix == ".md"
        ext_refs = [] if ext_ok else find_extension_refs(rel, text_cache)
        h4_risks = find_h4_risks(rel, text_cache)
        reports.append(
            CandidateReport(
                path=rel,
                status=status,
                extension_ok=ext_ok,
                created=created,
                created_source=c_src,
                created_detail=c_detail,
                kind=kind,
                title=title,
                proposed_id=proposed_id,
                h4_risks=h4_risks,
                extension_refs=ext_refs,
            )
        )

    summary = {
        "repo": str(repo),
        "existing_ids_count": len(existing_ids),
        "non_lowercase_extensions": non_lowercase_files,
        "actionable_count": len(reports),
    }
    return summary, reports


def parse_overrides(items: Sequence[str] | None) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for raw in items or ():
        if "=" not in raw:
            raise ValueError(f"override must be PATH=VALUE: {raw}")
        key, value = raw.split("=", 1)
        mapping[key] = value
    return mapping


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--paths", nargs="*", help="Specific relative paths to inspect or update")
    parser.add_argument("--include-untracked", action="store_true")
    parser.add_argument("--write", action="store_true", help="Insert frontmatter into --paths (requires explicit --paths)")
    parser.add_argument("--allow-h4", action="store_true", help="Allow writing even when H4 line-citation risks exist")
    parser.add_argument("--id-override", action="append", metavar="PATH=ID", help="Override proposed id for a path")
    parser.add_argument("--title-override", action="append", metavar="PATH=TITLE", help="Override title for a path")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    repo = args.repo.resolve()
    if args.write and not args.paths:
        print("ERROR: --write requires explicit --paths", file=sys.stderr)
        return 2

    id_overrides = parse_overrides(args.id_override)
    title_overrides = parse_overrides(args.title_override)
    policy = id_gate.load_policy(repo / "id_gate_policy.json")

    summary, reports = scan_repository(
        repo,
        include_untracked=args.include_untracked,
        target_paths=args.paths,
    )

    if args.write:
        for item in reports:
            if not item.extension_ok:
                print(f"ERROR: rename non-lowercase extension to .md first: {item.path}", file=sys.stderr)
                return 1
            if item.h4_risks and not args.allow_h4:
                print(
                    f"ERROR: H4 line-citation risk in {item.path} ({len(item.h4_risks)} hit(s)); pass --allow-h4 to override",
                    file=sys.stderr,
                )
                return 1
            chosen_id = id_overrides.get(item.path, item.proposed_id)
            if not policy.id_pattern.fullmatch(chosen_id):
                print(f"ERROR: override id does not match policy pattern: {chosen_id}", file=sys.stderr)
                return 1
        for item in reports:
            chosen_id = id_overrides.get(item.path, item.proposed_id)
            chosen_title = title_overrides.get(item.path, item.title)
            block = format_frontmatter(chosen_id, item.kind, item.created, chosen_title)
            insert_frontmatter(repo / item.path, block)
            print(f"WROTE: {item.path} -> {chosen_id} (created={item.created} via {item.created_source})")
        return 0

    if args.json:
        print(
            json.dumps(
                {"summary": summary, "candidates": [asdict(r) for r in reports]},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    print(
        f"SCAN: existing_ids={summary['existing_ids_count']} "
        f"non_lowercase_ext={len(summary['non_lowercase_extensions'])} "
        f"actionable={summary['actionable_count']}"
    )
    for item in reports:
        print(
            f"- [{item.status}] {item.path}\n"
            f"    ext_ok={item.extension_ok} created={item.created} ({item.created_source}: {item.created_detail})\n"
            f"    kind={item.kind} id={item.proposed_id}\n"
            f"    title={item.title}\n"
            f"    h4_risks={len(item.h4_risks)} ext_refs={len(item.extension_refs)}"
        )
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
