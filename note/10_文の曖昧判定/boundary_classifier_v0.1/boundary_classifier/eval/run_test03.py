#!/usr/bin/env python3
"""run_test03.py — test_03a（12本）と経済小説で、文体統一の影響を測る

Python 3.9+ 標準ライブラリのみ。規則は frozen_rules_test_03a.sha256 で凍結したものを使う。

1. 全文を v0.1 / 3C / 3C+文体統一 で判定 → test_03/all_results.csv
2. 文体混在2本（正解案あり）で主指標
3. 正解なしの一貫性: 同じ内容を別の文体・別の文脈で書いた文どうしを対応づけ（difflib 類似度 ≥ 0.6）、
   同じラベルが出た割合を方式ごとに出す
     - 文体混在 A ↔ 01_ai_agent_commercialization、文体混在 B ↔ 10_memory_chip_supply_contracts
     - 経済小説 ↔ 10本の記事（小説は記事の文をほぼそのまま含む）
"""
from __future__ import annotations

import csv
import difflib
import glob
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "test_03")
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from boundary_classifier import classify_sentence, split_sentences  # noqa: E402
from mention_flag import all_mention  # noqa: E402
from run_baseline import metrics  # noqa: E402
from step3_backoff import K_DEFAULT, MARKED, Model, decide  # noqa: E402
from style_normalize import normalize  # noqa: E402

METHODS = ("v01", "3C", "3C_norm")


def build_models():
    with open(os.path.join(HERE, "gold_set.csv"), encoding="utf-8", newline="") as f:
        gold = list(csv.DictReader(f))
    m = Model([(g["sentence"], classify_sentence(0, 0, g["sentence"]).label, g["gold_label"]) for g in gold], K_DEFAULT)
    mn = Model([(normalize(g["sentence"]), classify_sentence(0, 0, normalize(g["sentence"])).label, g["gold_label"])
                for g in gold], K_DEFAULT)
    return m, mn


def judge(s, model):
    u = classify_sentence(0, 0, s)
    rule = "確定" if (u.label in MARKED and all_mention(s, u)) else u.label
    P, neff = model.predict(s, rule)
    return u.label, decide(P, neff, 0.5, rule, gate=True, binary=True)


def main() -> int:
    model, model_n = build_models()
    rows = []
    for path in sorted(glob.glob(os.path.join(D, "*.txt"))):
        name = os.path.basename(path)
        if name == "test_03a.txt":
            continue
        for i, (ln, s) in enumerate(split_sentences(open(path, encoding="utf-8").read()), 1):
            v01, (y, d, lo, hi) = judge(s, model)
            sn = normalize(s)
            _, (yn, dn, lon, hin) = judge(sn, model_n)
            rows.append({"file": name, "no": i, "sentence": s, "normalized": sn if sn != s else "",
                         "v01": v01, "3C": y, "3C_norm": yn,
                         "d": f"{d:.3f}", "ci95_lo": f"{lo:.3f}", "d_norm": f"{dn:.3f}", "ci95_lo_norm": f"{lon:.3f}"})

    gold = {}
    with open(os.path.join(D, "style_mixed_gold.csv"), encoding="utf-8", newline="") as f:
        for g in csv.DictReader(f):
            gold[g["sentence"]] = g
    for r in rows:
        g = gold.get(r["sentence"])
        r["gold_label"], r["debatable"] = (g["gold_label"], g["debatable"]) if g else ("", "")

    with open(os.path.join(D, "all_results.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print("== 文体混在2本（正解案あり）")
    for scope, sub in (("全件", [r for r in rows if r["gold_label"]]),
                       ("議論なし", [r for r in rows if r["gold_label"] and not r["debatable"]])):
        print(f"[{scope}] n={len(sub)}")
        for m in METHODS:
            mm = metrics([{"gold_label": r["gold_label"], "pred_label": r[m], "correct": int(r[m] == r["gold_label"]),
                           "abstain": int(r[m] == "判定保留")} for r in sub])
            nc = [r for r in sub if r["gold_label"] == "確定"]
            print(f"  {m:<8} 確定→確定={sum(r[m] == '確定' for r in nc)}/{len(nc)}"
                  f"  誤確定率={mm['false_commit_rate']}(/{mm['n_gold_not_confirmed']})"
                  f"  持ち越し再現率={mm['carry_recall']}(/{mm['n_gold_carry']})"
                  f"  [参考 正解率={mm['ref_accuracy']} 保留率={mm['ref_abstention_rate']}]")

    def align(tgt_files, src_files, label):
        src = [r for r in rows if r["file"] in src_files]
        pairs = []
        for t in (r for r in rows if r["file"] in tgt_files):
            best = max(src, key=lambda s: difflib.SequenceMatcher(None, t["sentence"], s["sentence"]).ratio())
            ratio = difflib.SequenceMatcher(None, t["sentence"], best["sentence"]).ratio()
            if ratio >= 0.6:
                pairs.append((t, best, ratio))
        print(f"== 一貫性: {label}（対応づいた文 {len(pairs)} 組）")
        for m in METHODS:
            agree = sum(t[m] == s[m] for t, s, _ in pairs)
            print(f"  {m:<8} 同じラベル {agree}/{len(pairs)}")
        return pairs

    articles = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, "[01]*_*.txt")))
    out = []
    for tgt, src, label in ((["style_mixed_agent_market.txt"], ["ai_agent_commercialization.txt"], "文体混在A↔記事01"),
                            (["style_mixed_memory_supply.txt"], ["memory_chip_supply_contracts.txt"], "文体混在B↔記事10"),
                            (["economic_novel_ai_market.txt"], [a for a in articles if not a.startswith("style")] or
                             [r["file"] for r in rows if r["file"] not in ("economic_novel_ai_market.txt",
                                                                            "style_mixed_agent_market.txt",
                                                                            "style_mixed_memory_supply.txt")],
                             "経済小説↔記事10本")):
        for t, s, ratio in align(tgt, src, label):
            out.append({"pair": label, "ratio": f"{ratio:.2f}", "target": t["sentence"], "source": s["sentence"],
                        **{f"{m}_target": t[m] for m in METHODS}, **{f"{m}_source": s[m] for m in METHODS}})
    with open(os.path.join(D, "consistency_pairs.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    print("== ラベル分布（記事10本 / 経済小説）")
    for grp, files in (("記事10本", None), ("経済小説", {"economic_novel_ai_market.txt"})):
        sub = [r for r in rows if (r["file"] in files if files else
                                   r["file"] not in {"economic_novel_ai_market.txt", "style_mixed_agent_market.txt",
                                                     "style_mixed_memory_supply.txt"})]
        for m in METHODS:
            print(f"  {grp} {m:<8} n={len(sub)} {dict(Counter(r[m] for r in sub).most_common())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
