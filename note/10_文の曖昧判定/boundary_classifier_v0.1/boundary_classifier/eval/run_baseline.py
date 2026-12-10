#!/usr/bin/env python3
"""run_baseline.py — 正解ラベル付き文セットで分類器を測る（評価の土台 / 計画の手順1）

Python 3.9+ 標準ライブラリのみ。

主指標は2つ（2026-12-10 改定。決められない文を次段階へ正しく持ち越せるかを見る）:
  1. 誤確定率        = (予測が「確定」かつ正解が「確定」以外) / (正解が「確定」以外)   低いほど良い
  2. 持ち越し再現率  = (正解が持ち越し かつ 予測も持ち越し) / (正解が持ち越し)         高いほど良い
     持ち越し = {未確定, 判定保留}
参考値（主指標ではない）: 正解率、判定保留率。正解率は高いこと自体を良しとしない。

同じ指標を、全件・正解の根拠別（確／規則／類推）・カテゴリ別で出す。
gold_warn 列（因果無根拠・断定無根拠）は記録のみで、手順1では採点しない。

使い方:
  python3 eval/run_baseline.py                        # 既定: eval/gold_set.csv
  python3 eval/run_baseline.py --gold PATH --out DIR
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from boundary_classifier import classify_sentence  # noqa: E402

ABSTAIN = "判定保留"
CARRY = {"未確定", ABSTAIN}


def _rate(num, den):
    return "" if den == 0 else f"{num / den:.3f}"


def metrics(rows):
    n = len(rows)
    not_conf = [r for r in rows if r["gold_label"] != "確定"]
    carry = [r for r in rows if r["gold_label"] in CARRY]
    return {
        "n": n,
        "false_commit_rate": _rate(sum(r["pred_label"] == "確定" for r in not_conf), len(not_conf)),
        "n_gold_not_confirmed": len(not_conf),
        "carry_recall": _rate(sum(r["pred_label"] in CARRY for r in carry), len(carry)),
        "n_gold_carry": len(carry),
        "ref_accuracy": _rate(sum(r["correct"] for r in rows), n),
        "ref_abstention_rate": _rate(sum(r["abstain"] for r in rows), n),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", default=os.path.join(HERE, "gold_set.csv"))
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args(argv)

    with open(a.gold, encoding="utf-8", newline="") as f:
        gold = list(csv.DictReader(f))

    results = []
    for g in gold:
        u = classify_sentence(0, 0, g["sentence"])
        results.append({
            "id": g["id"], "category": g["category"], "sentence": g["sentence"],
            "gold_label": g["gold_label"], "pred_label": u.label,
            "correct": int(u.label == g["gold_label"]), "abstain": int(u.label == ABSTAIN),
            "gold_certainty": g["gold_certainty"], "gold_warn": g["gold_warn"],
            "pred_rules": " ".join(h.rule for h in u.reasons),
            "pred_warnings": " / ".join(u.warnings),
        })

    with open(os.path.join(a.out, "baseline_result.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        w.writeheader()
        w.writerows(results)

    scopes = OrderedDict()
    scopes["全件"] = results
    for basis in OrderedDict.fromkeys(r["gold_certainty"] for r in results):
        scopes[f"根拠:{basis}"] = [r for r in results if r["gold_certainty"] == basis]
    for cat in OrderedDict.fromkeys(r["category"] for r in results):
        scopes[f"カテゴリ:{cat}"] = [r for r in results if r["category"] == cat]

    summary = [dict(scope=name, **metrics(rows)) for name, rows in scopes.items()]
    with open(os.path.join(a.out, "baseline_summary.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys()))
        w.writeheader()
        w.writerows(summary)

    for s in summary:
        print(f"{s['scope']:<30} n={s['n']:>3}  誤確定率={s['false_commit_rate'] or '-':>5}(/{s['n_gold_not_confirmed']})"
              f"  持ち越し再現率={s['carry_recall'] or '-':>5}(/{s['n_gold_carry']})"
              f"  [参考 正解率={s['ref_accuracy']} 判定保留率={s['ref_abstention_rate']}]")
    print("\n誤り:")
    for r in results:
        if not r["correct"]:
            print(f"  {r['id']} [{r['category']}] 正解={r['gold_label']}({r['gold_certainty']}) "
                  f"予測={r['pred_label']}  {r['sentence']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
