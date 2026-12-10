#!/usr/bin/env python3
"""verify_text.py — 学習に使っていない文章で v0.1 と手順3B を比べる（標本外検証）

Python 3.9+ 標準ライブラリのみ。

- 手順3B のモデルは gold_set.csv（65件）全件で学習し、入力文章には一切合わせない。
- 比べる方式: v0.1 / 3B τ=0.5 / 3B τ=0.7 / 3B+否定 τ=0.5 / 3B+否定 τ=0.7
- 否定フラグ（1本だけ）: v0.1 がラベルを決めた標識語の直後に「ではない／ではなく／でなく」が続くとき、
  その標識は打ち消されたとみなし、標識ゲートを外す（v0.1 ラベルを「確定」＝標識なしとして扱う）。

使い方:
  python3 eval/verify_text.py eval/test_01a.txt eval/test_01a_gold.csv   # → eval/test_01a_result.csv
"""
from __future__ import annotations

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from boundary_classifier import classify_sentence, split_sentences  # noqa: E402
from run_baseline import metrics  # noqa: E402
from step3_backoff import K_DEFAULT, MARKED, Model, decide  # noqa: E402
from mention_flag import all_mention  # noqa: E402
from style_normalize import normalize  # noqa: E402

NEG_AFTER = re.compile(r"^(?:では|で)(?:ない|なく)")


def negated(s, u):
    """ラベルを決めた標識語がすべて直後で打ち消されていれば True。"""
    if not u.reasons:
        return False
    for h in u.reasons:
        i = s.find(h.text)
        if i < 0 or not NEG_AFTER.match(s[i + len(h.text):]):
            return False
    return True


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    text_path, gold_path = argv[0], argv[1]
    out_path = os.path.splitext(gold_path)[0].replace("_gold", "") + "_result.csv"

    with open(os.path.join(HERE, "gold_set.csv"), encoding="utf-8", newline="") as f:
        train = [(g["sentence"], classify_sentence(0, 0, g["sentence"]).label, g["gold_label"])
                 for g in csv.DictReader(f)]
    model = Model(train, K_DEFAULT)
    model_n = Model([(normalize(s), classify_sentence(0, 0, normalize(s)).label, y) for s, _, y in train], K_DEFAULT)

    with open(gold_path, encoding="utf-8", newline="") as f:
        gold = {g["sentence"]: g for g in csv.DictReader(f)}

    text = open(text_path, encoding="utf-8").read()
    methods = ["v01", "3B_t0.5", "3B_t0.7", "3B_neg_t0.5", "3B_neg_t0.7", "3B_pos_t0.5", "3C", "3C_norm"]
    rows = []
    for i, (ln, s) in enumerate(split_sentences(text), 1):
        u = classify_sentence(i, ln, s)
        g = gold.get(s, {})
        neg = negated(s, u)
        r = {"id": g.get("id", f"T{i:02d}"), "sentence": s, "gold_label": g.get("gold_label", ""),
             "debatable": g.get("debatable", ""), "v01_rules": " ".join(h.rule + h.text for h in u.reasons),
             "neg_flag": int(neg), "v01": u.label}
        for tau in (0.5, 0.7):
            P, neff = model.predict(s, u.label)
            y, d, lo, hi = decide(P, neff, tau, u.label, gate=True)
            r[f"3B_t{tau}"] = y
            rule2 = "確定" if neg else u.label
            P2, neff2 = model.predict(s, rule2)
            y2, d2, lo2, hi2 = decide(P2, neff2, tau, rule2, gate=True)
            r[f"3B_neg_t{tau}"] = y2
        r["assert_degree"], r["ci95"] = f"{d:.3f}", f"{lo:.3f}-{hi:.3f}"
        men = u.label in MARKED and all_mention(s, u)
        r["mention_flag"] = int(men)
        rule3 = "確定" if men else u.label
        P3, neff3 = model.predict(s, rule3)
        r["3B_pos_t0.5"] = decide(P3, neff3, 0.5, rule3, gate=True)[0]
        r["3C"] = decide(P3, neff3, 0.5, rule3, gate=True, binary=True)[0]
        sn = normalize(s)
        un = classify_sentence(i, ln, sn)
        rule4 = "確定" if (un.label in MARKED and all_mention(sn, un)) else un.label
        P4, neff4 = model_n.predict(sn, rule4)
        r["normalized"] = sn if sn != s else ""
        r["3C_norm"] = decide(P4, neff4, 0.5, rule4, gate=True, binary=True)[0]
        rows.append(r)

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    for scope, sub in (("全件", rows), ("議論なしの文のみ", [r for r in rows if not r["debatable"]])):
        print(f"[{scope}] n={len(sub)}")
        for m in methods:
            mm = metrics([{"gold_label": r["gold_label"], "pred_label": r[m],
                           "correct": int(r[m] == r["gold_label"]), "abstain": int(r[m] == "判定保留")} for r in sub])
            nc = [r for r in sub if r["gold_label"] == "確定"]
            print(f"  {m:<12} 確定→確定={sum(r[m] == '確定' for r in nc)}/{len(nc)}  誤確定率={mm['false_commit_rate'] or '-'}(/{mm['n_gold_not_confirmed']})"
                  f"  持ち越し再現率={mm['carry_recall'] or '-'}(/{mm['n_gold_carry']})"
                  f"  [参考 正解率={mm['ref_accuracy']} 保留率={mm['ref_abstention_rate']}]")
    print(f"\n→ {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
