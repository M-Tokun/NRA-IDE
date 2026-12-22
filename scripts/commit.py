"""commit の入口（固定経路）。AGENTS.md 59 から呼ぶ。設計：local_reports/route_design_20261126/

  python -B scripts/commit.py run --paths <p> [<p> ...] --message-file <f>

経路（番号はこのファイル内だけ。最後の1行の最初の語が呼び出し元への戻り：STOP・DONE）:
  10 承認（commit）を消費する。なければ STOP NO_APPROVAL／APPROVAL_MISMATCH
  15 指定パスにローカル専用のファイル操作報告書（追加・変更）が含まれる: STOP FILEOP_REPORT_FORBIDDEN
  20 指定パスだけを stage する（作業ツリーにあるパスは git add、ないパスは git rm --cached
     --ignore-unmatch で削除を stage）。失敗は STOP STAGE_FAILED
  30 IF cached の一覧 != 指定パス: STOP CACHED_DIFFERS
  35 IF cached（AMR）にファイル操作報告書が含まれる: STOP FILEOP_REPORT_FORBIDDEN
  40 cached から、削除・改名（D・R）、過去に削除されたパスの再追加（復元）、
     追跡済みファイルと同じ内容の追加（コピー）を集める（報告書そのものは除く）
  50 IF 40 が空でない AND（ローカル報告書 local_reports/file_operations/*.md がない
     OR 有効な frontmatter を持つ報告書が各パスを本文に書いていない）: STOP FILEOP_REPORT_MISSING
  60 署名を外す指定なしで git commit -F <f>。失敗は STOP COMMIT_FAILED
  70 commit ID を出して DONE

STOP のとき stage は戻さない（状態を報告するだけ。戻すのは利用者）。
STOP は直前の行に reason: を出す。detail（パス等）は記録 local_reports/commit_gate/commit_log.jsonl にだけ残す。
reason：NO_APPROVAL・APPROVAL_MISMATCH・BAD_ARGUMENTS・STAGE_FAILED・CACHED_DIFFERS・
        FILEOP_REPORT_FORBIDDEN・FILEOP_REPORT_MISSING・GIT_FAILED・COMMIT_FAILED
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import approval  # noqa: E402
import fileop_gate  # noqa: E402

LOG_DIR = ROOT / "local_reports" / "commit_gate"
TIMEOUT = 120
EMPTY_BLOBS = {"e69de29bb2d1d6434b8b29ae775ad8c2e48c5391",
               "473a0f4c3be8a93681a267e3b1e9a7dcda1185436fe141f7749120a303721813"}  # SHA-1・SHA-256


class Stop(Exception):
    def __init__(self, reason, detail=""):
        super().__init__(reason)
        self.reason, self.detail = reason, detail


def _log(step, result, reason="", detail=""):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    rec = {"at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "step": step, "result": result, "reason": reason}
    if detail:
        rec["detail"] = detail
    with (LOG_DIR / "commit_log.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def _git(*args, check=True):
    done = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, timeout=TIMEOUT)
    if check and done.returncode != 0:
        raise Stop("GIT_FAILED", " ".join(args[:2]))
    return done


def _failure_detail(name: str, done, limit: int = 200) -> str:
    """失敗した git の記録用の一行（終了コードと、stderr の fatal/error 行。なければ最後の行）。

    commit_log.jsonl の detail にだけ残す。画面（stdout）には出さない。
    """
    try:
        lines = [x.strip() for x in done.stderr.decode("utf-8", "replace").splitlines() if x.strip()]
    except Exception:  # noqa: BLE001 - 記録のために判定を変えない
        lines = []
    picked = [x for x in lines if x.lower().startswith(("fatal:", "error:"))] or lines
    return f"git {name} rc={done.returncode}: {picked[-1][:limit] if picked else '(no stderr)'}"


def _z(raw: bytes) -> list[str]:
    return [item.decode("utf-8") for item in raw.split(b"\0") if item]


def _rel(path: str) -> str:
    """指定パスをリポジトリ相対の / 区切りにする。ルート外は BAD_ARGUMENTS。"""
    root_res = ROOT.resolve()
    p = pathlib.Path(path)
    candidate = p if p.is_absolute() else root_res / p
    full = candidate.resolve()
    if root_res != full and root_res not in full.parents:
        raise Stop("BAD_ARGUMENTS", path)
    # Windows の resolve() は存在ファイルの大小文字をディスク側へ揃えるため、
    # 大小文字のみの改名で旧パス（例: .MD）が消えないよう、語彙上のパスから相対化する。
    lex = pathlib.Path(os.path.normpath(os.path.abspath(str(candidate))))
    if lex.is_relative_to(root_res):
        return lex.relative_to(root_res).as_posix()
    root_parts = root_res.parts
    lex_parts = lex.parts
    if len(lex_parts) >= len(root_parts) and [x.lower() for x in lex_parts[: len(root_parts)]] == [
        x.lower() for x in root_parts
    ]:
        return pathlib.PurePosixPath(*lex_parts[len(root_parts) :]).as_posix()
    return full.relative_to(root_res).as_posix()


def collect_fileops(cached_status: bytes) -> list[str]:
    """40：報告書が要るパス（削除・改名の両側、復元、コピー）。報告書そのものは除く。"""
    deleted, renamed = fileop_gate.parse_name_status(cached_status)
    need = {*deleted, *(o for o, _ in renamed), *(n for _, n in renamed)}
    added = _z(_git("diff", "--cached", "--name-only", "-z", "--no-renames", "--diff-filter=A").stdout)
    if added:
        ever_deleted = set(_z(_git("log", "--diff-filter=D", "--name-only", "--format=", "-z").stdout))
        head = _git("rev-parse", "--verify", "--quiet", "HEAD", check=False)
        tracked_blobs = set()
        if head.returncode == 0:
            for entry in _git("ls-tree", "-r", "-z", "HEAD").stdout.split(b"\0"):
                if entry:
                    tracked_blobs.add(entry.split(b"\t", 1)[0].split()[2].decode("ascii"))
        staged = {}
        for entry in _git("ls-files", "-s", "-z", "--", *added).stdout.split(b"\0"):
            if entry:
                meta, _, raw_path = entry.partition(b"\t")
                staged[raw_path.decode("utf-8")] = meta.split()[1].decode("ascii")
        tracked_blobs -= EMPTY_BLOBS  # 空ファイル同士は「コピー」と見なさない
        for path in added:
            if path in ever_deleted or staged.get(path) in tracked_blobs:
                need.add(path)
    return sorted(p for p in need if not fileop_gate.is_report(p))


def read_staged_reports(paths: list[str]) -> dict[str, str]:
    reports = {}
    for entry in _git("ls-files", "-s", "-z", "--", *paths).stdout.split(b"\0"):
        if not entry:
            continue
        meta, _, raw_path = entry.partition(b"\t")
        blob = _git("cat-file", "blob", meta.split()[1].decode("ascii")).stdout
        reports[raw_path.decode("utf-8")] = blob.decode("utf-8", "replace")
    return reports


def run(paths: list[str], message_file: str) -> str:
    # 10
    reason = approval.consume("commit")
    if reason:
        raise Stop(reason)
    if not paths or not pathlib.Path(message_file).is_file():
        raise Stop("BAD_ARGUMENTS", message_file)
    wanted = sorted({_rel(p) for p in paths})
    # 15 ローカル専用のファイル操作報告書（追加・変更）は commit 禁止（過去の追跡済み報告書の削除のみ許容）
    forbidden_wanted = [p for p in wanted if fileop_gate.is_report(p) and (ROOT / p).exists()]
    if forbidden_wanted:
        raise Stop("FILEOP_REPORT_FORBIDDEN", json.dumps({"forbidden": forbidden_wanted}, ensure_ascii=False))
    # 20 作業ツリーにあるパスは add、ないパス（削除）は index から外す。
    #    削除がすでに stage 済みでも失敗しない（git add は pathspec 不一致で失敗する）。範囲は 30 が照合する。
    present = [p for p in wanted if (ROOT / p).exists()]
    absent = [p for p in wanted if p not in present]
    if present:
        done = _git("add", "--", *present, check=False)
        if done.returncode != 0:
            raise Stop("STAGE_FAILED", _failure_detail("add", done))
    if absent:
        done = _git("rm", "--cached", "--ignore-unmatch", "--quiet", "--", *absent, check=False)
        if done.returncode != 0:
            raise Stop("STAGE_FAILED", _failure_detail("rm", done))
    # 30
    cached = sorted(set(_z(_git("diff", "--cached", "--name-only", "-z", "--no-renames").stdout)))
    if cached != wanted:
        extra = sorted(set(cached) - set(wanted))
        missing = sorted(set(wanted) - set(cached))
        raise Stop("CACHED_DIFFERS", json.dumps({"extra": extra, "missing": missing}, ensure_ascii=False))
    # 35 cached の追加・変更・改名先にファイル操作報告書が含まれていれば禁止
    cached_amr = _z(_git("diff", "--cached", "--name-only", "-z", "-M", "--diff-filter=AMR").stdout)
    forbidden_cached = sorted(p for p in cached_amr if fileop_gate.is_report(p))
    if forbidden_cached:
        raise Stop("FILEOP_REPORT_FORBIDDEN", json.dumps({"forbidden": forbidden_cached}, ensure_ascii=False))
    # 40
    status = _git("diff", "--cached", "--name-status", "-z", "-M").stdout
    need = collect_fileops(status)
    # 50 ローカル専用ディレクトリ（local_reports/file_operations/*.md）の有効な報告書で照合
    if need:
        local_reports = fileop_gate.read_local_reports(ROOT)
        valid_reports = {
            path: text
            for path, text in local_reports.items()
            if not fileop_gate.check_reports({path: text})
        }
        missing = [p for p in need if not any(fileop_gate.mentions(t, p) for t in valid_reports.values())]
        if not valid_reports or missing:
            raise Stop("FILEOP_REPORT_MISSING", json.dumps({"unreported": missing}, ensure_ascii=False))
    # 60
    if _git("commit", "-F", str(pathlib.Path(message_file).resolve()), check=False).returncode != 0:
        raise Stop("COMMIT_FAILED")
    # 70
    return _git("rev-parse", "HEAD").stdout.decode("ascii").strip()


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="commit の入口（固定経路）")
    parser.add_argument("stage", choices=["run"])
    parser.add_argument("--paths", nargs="+", required=True)
    parser.add_argument("--message-file", required=True)
    args = parser.parse_args(argv)
    try:
        oid = run(args.paths, args.message_file)
    except Stop as stop:
        _log("run", "STOP", stop.reason, stop.detail)
        print(f"reason: {stop.reason}")
        print("STOP")
        return 1
    except subprocess.TimeoutExpired:
        _log("run", "STOP", "TIMEOUT")
        print("reason: TIMEOUT")
        print("STOP")
        return 1
    _log("70", "DONE", detail=oid)
    print(f"commit: {oid}")
    print("DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
