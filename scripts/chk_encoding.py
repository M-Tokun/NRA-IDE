"""Check tracked UTF-8/LF text. CSV BOM is informational and preserved.
Exit 0 clean, 1 findings, 2 error."""
import argparse
import codecs
import csv
import io
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]
BINARY = {".gif", ".jpg", ".jpeg", ".png", ".pdf", ".xls", ".xlsx", ".zip"}
TEXT = set((".base .bat .cff .conf .css .csv .cursorrules .do .dot .editorconfig "
            ".gitattributes .gitignore .html .ini .js .json .jsonl .md .ps1 .py "
            ".qsf .sdc .sha256 .svg .txt .v .xdc .xml .yaml .yml").split())


def git(*args, data=None):
    return subprocess.run(["git", *args], cwd=ROOT, input=data,
                          stdout=subprocess.PIPE, check=True).stdout


def inspect(raw, *, is_csv=False):
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return ["INVALID_UTF8"], None
    if "\0" in text or text.startswith("\ufeff"):
        return ["NUL_OR_MULTIPLE_BOM"], None
    issues = []
    has_bom = raw.startswith(codecs.BOM_UTF8)
    if has_bom and not is_csv:
        issues.append("BOM")
    original = text
    if "\r\n" in text:
        issues.append("CRLF")
    text = text.replace("\r\n", "\n")
    if "\r" in text:
        issues.append("CR")
    normalized = text.replace("\r", "\n")
    if is_csv and issues:
        # Preserve embedded newlines in quoted cells by refusing lossy changes.
        before = csv.reader(io.StringIO(original, newline=""), strict=True)
        after = csv.reader(io.StringIO(normalized, newline=""), strict=True)
        try:
            if any(a != b for a, b in zip(before, after, strict=True)):
                return issues + ["CSV_CELL_CHANGE"], None
        except (csv.Error, ValueError):
            return issues + ["CSV_REVIEW"], None
    encoding = "utf-8-sig" if is_csv and has_bom else "utf-8"
    return issues, normalized.encode(encoding)


def inventory():
    entries = {}
    for row in git("ls-files", "--stage", "-z").split(b"\0"):
        if not row:
            continue
        meta, name = row.split(b"\t", 1)
        mode, oid, stage = meta.split()
        if stage != b"0":
            raise ValueError("Unmerged index")
        if mode in (b"100644", b"100755"):
            entries[name.decode()] = oid.decode()
    return entries


def workfile(name):
    path = ROOT / name
    if path.resolve() != path or path.is_symlink() or not path.is_file():
        raise ValueError(f"Unsafe or missing file: {name}")
    return path


def staged_blobs(oids):
    # Bound each batch so large repositories do not require one process per file.
    for start in range(0, len(oids), 32):
        group = oids[start:start + 32]
        buf = git("cat-file", "--batch", data=("\n".join(group) + "\n").encode())
        offset = 0
        for oid in group:
            end = buf.index(b"\n", offset)
            actual, kind, size = buf[offset:end].split()
            if actual.decode() != oid or kind != b"blob":
                raise ValueError(f"Unexpected object: {oid}")
            offset = end + 1 + int(size)
            yield buf[end + 1:offset]
            offset += 1


def scan(names, index=False, fix=False, apply=False):
    if apply and (index or not fix):
        raise ValueError("Only the worktree fixer can write")
    entries = inventory()
    if apply and not names:
        raise ValueError("--apply requires explicit repository-relative paths")
    selected = list(dict.fromkeys(names or entries))
    for name in selected:
        if name not in entries:
            raise ValueError(f"Not a tracked regular file: {name}")
    attrs = git("check-attr", "--cached", "-z", "--stdin", "text",
                data=b"".join(n.encode() + b"\0" for n in selected)).split(b"\0")
    pending = []
    checked = skipped = blocked = 0
    targets = []
    for name, attr in zip(selected, attrs[2::3], strict=True):
        suffix = Path(name).suffix.lower() or Path(name).name.lower()
        if attr == b"unset" or suffix in BINARY:
            if names:
                print("SKIP_BINARY", name)
            skipped += 1
            continue
        if suffix not in TEXT and suffix not in {"license", "pretooluse", "posttooluse", "pre-push"}:
            print("UNCLASSIFIED", name)
            blocked += 1
            continue
        targets.append(name)
    blobs = staged_blobs([entries[n] for n in targets]) if index else (
        workfile(n).read_bytes() for n in targets)
    for name, raw in zip(targets, blobs, strict=True):
        checked += 1
        is_csv = Path(name).suffix.lower() == ".csv"
        if is_csv:
            print("CSV_BOM" if raw.startswith(codecs.BOM_UTF8) else "CSV_NO_BOM", name)
        issues, normalized = inspect(raw, is_csv=is_csv)
        if not issues:
            continue
        print(",".join(issues), name)
        if normalized is None:
            blocked += 1
        else:
            pending.append((name, raw, normalized))
    print(f"checked={checked} excluded={skipped} fixable={len(pending)} manual={blocked}")
    if apply:
        if blocked:
            raise ValueError("Manual review required, no writes")
        for name, raw, normalized in pending:
            path = workfile(name)
            if path.stat().st_nlink != 1 or path.read_bytes() != raw:
                raise ValueError(f"Changed or linked file: {name}")
            tmp = NamedTemporaryFile(dir=path.parent, delete=False)
            temp = Path(tmp.name)
            try:
                with tmp:
                    tmp.write(normalized)
                temp.chmod(path.stat().st_mode)
                if temp.read_bytes() != normalized or path.read_bytes() != raw:
                    raise ValueError(f"Verification failed: {name}")
                temp.replace(path)
            finally:
                temp.unlink(missing_ok=True)
            print("FIXED", name)
        return 0
    if fix:
        print("Preview only")
    return int(bool(pending or blocked))


def main(fix=False):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="Tracked paths relative to repository root")
    if fix:
        parser.add_argument("--apply", action="store_true", help="Write only explicitly named files")
    else:
        parser.add_argument("--index", action="store_true", help="Read staged blobs")
    args = parser.parse_args()
    try:
        return scan(args.paths, getattr(args, "index", False), fix, getattr(args, "apply", False))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
