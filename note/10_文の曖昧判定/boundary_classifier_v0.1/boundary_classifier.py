#!/usr/bin/env python3
"""boundary_classifier.py — 文単位の「確定／推定／未確定／曖昧語を含む」判定（試作 v0.1）

Python 3.9+ 標準ライブラリのみ。

重要な境界（このプログラムが判定しないもの）:
  - 文の「真偽」は判定しない。判定するのは「書き手がどの確度で書いているか」という
    表層の確度表明だけである。「確定」= 断定形で書かれ、推定・未確定の標識がない文。
  - 外部資料との突き合わせ（事実確認）は行わない。根拠標識の有無を示すだけである。

使い方:
  python3 boundary_classifier.py input.txt            # 端末に表で出力
  python3 boundary_classifier.py input.txt --json     # JSON 出力
  python3 boundary_classifier.py input.txt --html out.html   # 色分け HTML
  echo "文章" | python3 boundary_classifier.py -
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Tuple

# ---------------------------------------------------------------------------
# 1. ルール辞書（各パターンに ID を振り、出力で必ず原文の一致語句を併記する）
# ---------------------------------------------------------------------------
# (rule_id, 正規表現, 説明)

# U: 未確定（確認できていない・決まっていないことを明示する標識）
UNDETERMINED = [
    ("U1", r"未確認|未照合|未検証|未確定|未定|未決|未特定|未証明|未観測", "未〜系の明示"),
    ("U2", r"不明|判定不能|測定不能|特定(?:でき|され)(?:ない|ていない|なかった)", "不明・特定不能"),
    ("U3", r"確認(?:でき|され)(?:ない|ていない|なかった|ず)|検証(?:でき|され)(?:ない|ていない)", "確認できていない（R4 観測境界）"),
    ("U4", r"報告されていない|想定されていない|保証(?:でき|され)ない", "観測・保証の不在（R4）"),
    ("U5", r"調査中|検討中|確認中|精査中|審議中|保留", "進行中・保留"),
    ("U7", r"(?:判定|確認|照合|検証|特定|観測)(?:は)?して(?:い)?ない", "範囲外宣言（行っていない）"),
    ("U6", r"[?？]\s*$|(?:のか|かどうか)(?:は|が)?(?:分から|わから|決まって)", "疑問・未決の問い"),
]

# E: 推定（推論・推測・可能性として書いている標識）
ESTIMATED = [
    ("E1", r"推定|推測|推察|推計|見込み|見積も", "推定・推計"),
    ("E2", r"と考えられ|と思われ|とみられ|と見られ|と予想され|と予測され", "〜と考えられる型"),
    ("E3", r"可能性(?:が|も|は)?(?:ある|あり|高い|低い|否定でき)", "可能性"),
    ("E4", r"だろう|でしょう|であろう|かもしれ|おそらく|恐らく|たぶん|多分", "推量の文末・副詞"),
    ("E5", r"示唆|ようだ|ようです|らしい|模様", "示唆・様態"),
    ("E6", r"否定できない|ゼロではない|無関係とは言えない|あり得ないわけではない", "確率・因果の留保（R3）"),
]

# A: 曖昧語（量・程度・基準・主体が欠けたまま判断に使われる語）
AMBIGUOUS = [
    ("A1", r"約|およそ|ほぼ|ほとんど|おおむね|概ね|程度|前後", "量の幅（どこまでが範囲か）"),
    ("A2", r"多く|多数|一部|少数|大幅|かなり|相当|大半|わずか", "量の程度語（基準欠落）"),
    ("A3", r"一定程度|比較的|一般に|一般的に|基本的に|原則として|通常", "条件の省略"),
    ("A4", r"適切|妥当|合理的|十分|問題(?:は|が)?(?:ない|なし|なかった)|異常(?:は)?(?:ない|なし|なかった)|正常", "評価語（合否基準欠落）"),
    ("A5", r"間違いではない|悪くはない|否定はしない|不可能ではない|問題とは言えない", "緩衝の否定（R1）"),
    ("A6", r"一概には言えない|断定はできない|単純には決められない|必ずしも", "結論先送り（R2）"),
    ("A7", r"(?<![約およそ])\d[\d,，.]*\s*(?:体|件|人|台|%|％|万|億)?\s*(?:以上|超|未満|以下)", "下限・上限表記（『約』との意味差）"),
]

# N: 当為・提案（事実の主張ではなく規範・推奨。確度軸の外に出す）
NORMATIVE = [
    ("N1", r"べき|必要がある|必要だ|推奨|望ましい|しなければならない|すること(?:。|$)", "当為・提案"),
]

# 補助属性（ラベルは変えないが、境界の欠落を指摘する）
EVIDENCE = [
    ("S1", r"https?://", "URL"),
    ("S2", r"出典|参照|によれば|によると|報告書|公式|発表|公開した|公表", "出典・発表への言及"),
    ("S3", r"\d{4}[-/年]\d{1,2}(?:[-/月]\d{1,2}日?)?", "日付"),
    ("S4", r"観測|実測|計測|検算|照合済|検証済|確認済|確認した|確認された", "観測・確認行為"),
    ("S5", r"\d[\d,.]*\s*[÷×/]\s*\d[\d,.]*\s*=", "計算式の明示"),
]
HEARSAY = [
    ("H1", r"とされる|とされ|と言われ|といわれ|という(?:。|$)|そうだ", "伝聞（主体が文中にあるか要確認）"),
    ("H2", r"と(?:述べ|報告し|発表し|主張し|説明し)", "引用（誰の主張かの境界）"),
]
CAUSAL = [
    ("C1", r"が原因|によって|により|(?:た|る|の)ため|に起因|をもたらし|につなが|ので", "因果の接続（相関との区別を要確認）"),
]
PERCENT = re.compile(r"\d[\d.]*\s*[%％]")
DENOMINATOR = re.compile(r"のうち|中の|分の|÷|/\s*\d|に占め|に対する")

# 断定形の文末（確定の候補）
# 用言・助動詞の終止形（た/だ/る/い/す/ん で終わる）を断定形の候補とする（v0.1 は粗い近似）
ASSERTIVE_END = re.compile(r"[ただるいすんうくぐむぶつ][」』）)]*$")


@dataclass
class Hit:
    rule: str
    text: str
    note: str


@dataclass
class Unit:
    index: int
    line: int
    sentence: str
    label: str = ""
    reasons: List[Hit] = field(default_factory=list)
    flags: List[Hit] = field(default_factory=list)
    evidence: List[Hit] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


def _scan(rules, text: str) -> List[Hit]:
    hits = []
    for rid, pat, note in rules:
        for m in re.finditer(pat, text):
            hits.append(Hit(rid, m.group(0), note))
    return hits


def _strip_overlaps(primary: List[Hit], secondary: List[Hit]) -> List[Hit]:
    """一次ヒットの語句に内包される二次ヒットを除く（例: 『否定できない』内の『否定』）。"""
    return [h for h in secondary if not any(h.text in p.text and h.text != p.text for p in primary)]


# ---------------------------------------------------------------------------
# 2. 文分割（括弧内では切らない・コードブロックは除外）
# ---------------------------------------------------------------------------
OPEN, CLOSE = "「『（(【[", "」』）)】]"


def split_sentences(text: str) -> List[Tuple[int, str]]:
    out: List[Tuple[int, str]] = []
    in_code = False
    lines = text.splitlines()
    skip_until = 0
    if lines and lines[0].strip() == "---":  # YAML front matter は対象外
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                skip_until = j + 1
                break
    for ln, raw in enumerate(lines, 1):
        if ln <= skip_until:
            continue
        line = re.sub(r"\*\*|`", "", raw.strip())
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line or set(line) <= set("|-: "):
            continue
        if line.startswith("#"):
            continue  # 見出しは主張ではないので対象外
        line = re.sub(r"^(?:[-*>]|\d+\.)\s+", "", line)
        if line.startswith("|"):
            out.append((ln, line))  # 表の行は1単位
            continue
        depth, buf = 0, ""
        for ch in line:
            buf += ch
            if ch in OPEN:
                depth += 1
            elif ch in CLOSE:
                depth = max(0, depth - 1)
            elif ch in "。！？!?" and depth == 0:
                out.append((ln, buf.strip()))
                buf = ""
        if buf.strip():
            out.append((ln, buf.strip()))
    return out


# ---------------------------------------------------------------------------
# 3. 判定（優先順位: 未確定 > 推定 > 曖昧語を含む > 確定）
# ---------------------------------------------------------------------------
LABELS = ("未確定", "推定", "曖昧語を含む", "確定", "当為・提案", "判定保留")


def classify_sentence(idx: int, line: int, s: str) -> Unit:
    u = Unit(idx, line, s)
    und = _scan(UNDETERMINED, s)
    est = _scan(ESTIMATED, s)
    amb = _strip_overlaps(est + und, _scan(AMBIGUOUS, s))
    est = _strip_overlaps(und, est)
    u.evidence = _scan(EVIDENCE, s)
    hearsay = _scan(HEARSAY, s)
    causal = _scan(CAUSAL, s)

    norm = _scan(NORMATIVE, s)
    if norm and not und and not est:
        u.label, u.reasons = "当為・提案", norm
        u.flags = amb
    elif und:
        u.label, u.reasons = "未確定", und
        u.flags = est + amb
    elif est:
        u.label, u.reasons = "推定", est
        u.flags = amb
    elif any(h.rule == "H1" for h in hearsay) and not u.evidence:
        # 出典のない伝聞は、内容の確度を文中から決められない → Fail-Closed で未確定
        u.label, u.reasons = "未確定", [h for h in hearsay if h.rule == "H1"]
        hearsay = [h for h in hearsay if h.rule != "H1"]
        u.flags = amb
        u.warnings.append("伝聞だが出典・主体が文中にない")
    elif amb:
        u.label, u.reasons = "曖昧語を含む", amb
    elif s.startswith("|"):
        u.label = "判定保留"
        u.warnings.append("表の行（セル単位の判定は v0.1 では未対応）")
    elif ASSERTIVE_END.search(s.rstrip("。.！!")):
        u.label = "確定"
    else:
        # 体言止め・見出し等。文末から確度が読めないので Fail-Closed で保留
        u.label = "判定保留"
        u.warnings.append("文末から確度が読めない（体言止め・断片）。人が確認する")

    u.flags += hearsay + causal

    # --- 境界の欠落チェック（調査mdの不整合パターン由来）---
    if u.label == "確定" and not u.evidence:
        u.warnings.append("断定形だが根拠標識（出典・日付・観測）がない")
    if PERCENT.search(s) and not DENOMINATOR.search(s):
        u.warnings.append("割合の分母が文中で定義されていない（何に対する%か）")
    if any(h.rule == "A7" for h in amb) and re.search(r"約|およそ", s):
        u.warnings.append("『約』と『以上/超』が同居（幅と下限は意味が違う）")
    if causal and u.label == "確定" and not u.evidence:
        u.warnings.append("因果を断定しているが根拠標識がない（相関の可能性）")
    if u.label == "確定" and hearsay:
        u.warnings.append("確定しているのは『誰かがそう述べた』ことで、述べた内容ではない")
    return u


def classify(text: str) -> List[Unit]:
    return [classify_sentence(i, ln, s) for i, (ln, s) in enumerate(split_sentences(text), 1)]


# ---------------------------------------------------------------------------
# 4. 出力
# ---------------------------------------------------------------------------
def _fmt_hits(hs: List[Hit]) -> str:
    return ", ".join(f"{h.rule}「{h.text}」" for h in hs)


def render_text(units: List[Unit]) -> str:
    lines = []
    for u in units:
        lines.append(f"[{u.index:>3}] L{u.line} 【{u.label}】 {u.sentence}")
        if u.reasons:
            lines.append(f"       根拠: {_fmt_hits(u.reasons)}")
        if u.flags:
            lines.append(f"       併発: {_fmt_hits(u.flags)}")
        if u.evidence:
            lines.append(f"       根拠標識: {_fmt_hits(u.evidence)}")
        for w in u.warnings:
            lines.append(f"       ⚠ {w}")
    counts = {lab: sum(1 for u in units if u.label == lab) for lab in LABELS}
    lines.append("")
    lines.append("集計: " + " / ".join(f"{k} {v}" for k, v in counts.items()))
    return "\n".join(lines)


COLORS = {"確定": "#d8f0dc", "推定": "#fff1c2", "未確定": "#f8d4d4", "曖昧語を含む": "#dfe6fb", "当為・提案": "#ece0f5", "判定保留": "#e6e6e6"}


def render_html(units: List[Unit]) -> str:
    rows = []
    for u in units:
        s = html.escape(u.sentence)
        for h in sorted({h.text for h in u.reasons + u.flags}, key=len, reverse=True):
            s = s.replace(html.escape(h), f"<mark>{html.escape(h)}</mark>")
        tips = html.escape(" / ".join([_fmt_hits(u.reasons), _fmt_hits(u.flags)] + u.warnings).strip(" /"))
        warn = "⚠" if u.warnings else ""
        rows.append(
            f'<tr style="background:{COLORS[u.label]}"><td>{u.index}</td><td><b>{u.label}</b></td>'
            f'<td>{s}</td><td>{warn} {tips}</td></tr>'
        )
    legend = " ".join(f'<span style="background:{c};padding:2px 8px">{k}</span>' for k, c in COLORS.items())
    return (
        "<!DOCTYPE html><html lang=ja><meta charset=utf-8><title>境界判定</title>"
        "<style>body{font-family:sans-serif;margin:24px}table{border-collapse:collapse;width:100%}"
        "td{border:1px solid #ccc;padding:6px;vertical-align:top}mark{background:#ffb84d}</style>"
        f"<p>{legend}</p><p>※真偽ではなく、書き手の確度表明を判定しています。</p>"
        "<table><tr><th>#</th><th>判定</th><th>文</th><th>根拠・警告</th></tr>"
        + "".join(rows) + "</table></html>"
    )


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="文単位の確定／推定／未確定／曖昧語 判定（試作）")
    ap.add_argument("file", help="入力テキスト（- で標準入力）")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--html", metavar="PATH")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    units = classify(text)
    if a.html:
        with open(a.html, "w", encoding="utf-8") as f:
            f.write(render_html(units))
    if a.json:
        print(json.dumps([asdict(u) for u in units], ensure_ascii=False, indent=2))
    else:
        print(render_text(units))
    return 0


if __name__ == "__main__":
    sys.exit(main())
