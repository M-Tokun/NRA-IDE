#!/usr/bin/env python3
"""
hedge_checker.py
論文・技術文書・AI回答内の「逃げ・緩衝の否定表現（R1〜R4）」を検出し、
欠落している境界カテゴリと修正指針を警告出力する簡易チェッカー。
外部ライブラリ不要（Python 3.9+ 標準ライブラリのみ）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Rule:
    rule_id: str
    category: str
    missing_boundary: str
    action: str
    patterns: tuple[str, ...]


@dataclass(frozen=True)
class Finding:
    line: int
    column: int
    rule_id: str
    category: str
    matched: str
    missing_boundary: str
    action: str
    context: str


RULES: tuple[Rule, ...] = (
    Rule(
        rule_id="R1",
        category="緩衝・摩擦回避",
        missing_boundary="合否基準・不足条件",
        action="主判定[成立/部分成立/不成立/保留]と、充足点・不足点を分離明記する。",
        patterns=(
            r"間違いでは(?:ない|ありません|なく)",
            r"誤りでは(?:ない|ありません|なく)",
            r"悪くは(?:ない|ありません|なく)",
            r"否定は(?:しない|しません|できず|できない)",
            r"不可能では(?:ない|ありません|なく)",
            r"問題とは(?:言えない|言えません|いえない|いえません)",
        ),
    ),
    Rule(
        rule_id="R2",
        category="結論先送り・条件隠蔽",
        missing_boundary="結論を反転させる分岐変数（IF-THEN条件）",
        action="条件分岐(条件A→X / 条件B→Y)または例外条件を明記する。不明なら変数未特定と宣言する。",
        patterns=(
            r"一概に(?:は)?(?:言えない|言えません|いえない|いえません)",
            r"断定(?:は)?(?:できない|できません)",
            r"単純に(?:は)?(?:決められない|決められません|言えない|言えません)",
            r"必ずしも.{0,20}とは(?:限らない|限りません)",
            r"ケースバイケース",
            r"状況に(?:よる|よります|よって異なる|よって異なります)",
        ),
    ),
    Rule(
        rule_id="R3",
        category="確率・因果の留保",
        missing_boundary="肯定根拠の有無・因果と相関の区別・発生確率のオーダー",
        action="[直接因果/相関のみ/因果未証明]を区別し、肯定根拠がなければ未証明へ降格する。",
        patterns=(
            r"否定(?:は)?(?:できない|できません|しきれ(?:ない|ません))",
            r"(?:ゼロ|0)では(?:ない|ありません|なく)",
            r"無関係とは(?:言えない|言えません|いえない|いえません)",
            r"起こり得ないわけでは(?:ない|ありません)",
            r"あり得ないわけでは(?:ない|ありません)",
        ),
    ),
    Rule(
        rule_id="R4",
        category="観測境界・免責",
        missing_boundary="観測済範囲と未観測範囲の境界",
        action="検証した範囲と未検証の範囲をセットで明記し、未確認を安全・不在に接続しない。",
        patterns=(
            r"確認されて(?:いない|いません|おらず)",
            r"報告されて(?:いない|いません|おらず)",
            r"想定されて(?:いない|いません|おらず)",
            r"保証(?:は)?(?:できない|できません)",
            r"異常(?:は)?(?:なし|ありません|認められ(?:ない|ません))",
        ),
    ),
)


def compile_rules(rules: Iterable[Rule]) -> list[tuple[Rule, re.Pattern[str]]]:
    return [(rule, re.compile("|".join(rule.patterns))) for rule in rules]


def strip_fenced_code(lines: list[str]) -> list[tuple[int, str]]:
    """Markdownのコードブロック内を検査対象外としてスキップする。"""
    result: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if not in_fence:
            result.append((idx, line))
    return result


def scan_text(text: str, ignore_code_blocks: bool = True) -> list[Finding]:
    compiled = compile_rules(RULES)
    raw_lines = text.splitlines()
    target_lines = (
        strip_fenced_code(raw_lines)
        if ignore_code_blocks
        else list(enumerate(raw_lines, start=1))
    )

    findings: list[Finding] = []
    for line_no, line in target_lines:
        for rule, pattern in compiled:
            for match in pattern.finditer(line):
                findings.append(
                    Finding(
                        line=line_no,
                        column=match.start() + 1,
                        rule_id=rule.rule_id,
                        category=rule.category,
                        matched=match.group(0),
                        missing_boundary=rule.missing_boundary,
                        action=rule.action,
                        context=line.strip(),
                    )
                )
    findings.sort(key=lambda f: (f.line, f.column, f.rule_id))
    return findings


def format_text_report(findings: list[Finding]) -> str:
    if not findings:
        return "[PASS] R1〜R4の逃げ・緩衝表現は検出されませんでした。"

    lines = [f"[WARN] {len(findings)} 件の逃げ・緩衝表現を検出しました。", ""]
    for f in findings:
        lines.append(
            f"L{f.line}:C{f.column} [{f.rule_id} / {f.category}] 「{f.matched}」"
        )
        lines.append(f"  欠落境界 : {f.missing_boundary}")
        lines.append(f"  修正指針 : {f.action}")
        lines.append(f"  該当行   : {f.context}")
        lines.append("")
    return "\n".join(lines).rstrip()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="逃げ・緩衝の否定表現（R1〜R4）を検出する簡易チェッカー"
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="検査対象のテキスト/Markdownファイル（省略時は標準入力から読み込み）",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="結果をJSON形式で出力する",
    )
    parser.add_argument(
        "--include-code",
        action="store_true",
        help="Markdownのコードブロック内も検査対象に含める",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="1件でも検出された場合に終了コード 1 を返す（Fail-Closed / CI連携向け）",
    )
    args = parser.parse_args()

    if args.file:
        path = Path(args.file)
        if not path.is_file():
            print(f"[ERROR] ファイルが見つかりません: {path}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    findings = scan_text(text, ignore_code_blocks=not args.include_code)

    if args.as_json:
        payload = {
            "status": "WARN" if findings else "PASS",
            "count": len(findings),
            "findings": [asdict(f) for f in findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_text_report(findings))

    if args.strict and findings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
