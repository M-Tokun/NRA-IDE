#!/usr/bin/env python3
"""step3_backoff.py — 文末1〜3字の平滑化加重統合で「断定度の点推定＋信頼区間」を出す（計画の手順3）

Python 3.9+ 標準ライブラリのみ。手順2の結果に従い、特徴は v0.1 ラベル＋文末1〜3字だけ（ベクトルなし）。

式（学習側の件数だけで作る）:
  P0(y)   = (c(v0.1ラベル, y) + 1) / (N(v0.1ラベル) + |Y|)                  … 土台（ラプラス平滑）
  Pn(y)   = λn · c(文末n字, y)/N(文末n字) + (1-λn) · P(n-1)(y),  n = 1,2,3
  λn      = N(文末n字) / (N(文末n字) + k)                                   … 見たことのない文末は λ=0 で短い文末に戻る
  断定度 d = P3(確定)
  有効件数 Neff = N(v0.1ラベル) + Σ N(文末n字)
  信頼区間 = d と Neff による Wilson 95% 区間 [lo, hi]

判定（Fail-Closed、持ち越し優先）:
  3B 標識ゲート: v0.1 が明示標識（未確定・推定・曖昧語・当為）で決めた文はそのラベルを保つ。
  文末の加重統合は、標識のない文（v0.1 が確定・判定保留とした文）にだけ効く。3A はゲートなし（比較用）。
  予測 = argmax P3(y)。ただし予測が「確定」で lo < τ なら「判定保留」に落とす（次段階へ持ち越し）。
  既定値は k=2, τ=0.5（事前に決めた値。感度は格子で別に出す）。

使い方:
  python3 eval/step3_backoff.py   # step3_result.csv（1件ごと）, step3_grid.csv（k×τ の感度）
"""
from __future__ import annotations

import csv
import math
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from boundary_classifier import LABELS, classify_sentence  # noqa: E402
from run_baseline import metrics  # noqa: E402
from mention_flag import all_mention  # noqa: E402
from style_normalize import normalize  # noqa: E402

TRAIL = re.compile(r"[。．.！!」』）)\s]+$")
K_DEFAULT, TAU_DEFAULT = 2.0, 0.5
# 標識ゲート: v0.1 が明示標識で決めたラベルは文末で上書きしない（文末は標識のない文だけを調整する）
MARKED = {"未確定", "推定", "曖昧語を含む", "当為・提案"}


def ends(s):
    c = TRAIL.sub("", s)
    return [c[-n:] if len(c) >= n else None for n in (1, 2, 3)]


class Model:
    def __init__(self, train, k):
        self.k = k
        self.base = defaultdict(Counter)
        self.end = [defaultdict(Counter) for _ in range(3)]
        for s, rule, y in train:
            self.base[rule][y] += 1
            for n, e in enumerate(ends(s)):
                if e is not None:
                    self.end[n][e][y] += 1

    def predict(self, s, rule):
        b = self.base[rule]
        Nb = sum(b.values())
        P = {y: (b[y] + 1) / (Nb + len(LABELS)) for y in LABELS}
        neff = Nb
        for n, e in enumerate(ends(s)):
            c = self.end[n].get(e) if e is not None else None
            N = sum(c.values()) if c else 0
            if N == 0:
                continue
            lam = N / (N + self.k)
            P = {y: lam * c[y] / N + (1 - lam) * P[y] for y in LABELS}
            neff += N
        return P, neff


def wilson(p, n, z=1.96):
    if n <= 0:
        return 0.0, 1.0
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, mid - half), min(1.0, mid + half)


def decide(P, neff, tau, rule=None, gate=False, binary=False):
    """binary=True（3C, 2026-12-10 利用者決定）: 標識のない文の出力は {確定, 判定保留} だけ。
    未確定・推定・曖昧語・当為は v0.1 の明示標識があるときだけ出す。"""
    d = P["確定"]
    lo, hi = wilson(d, neff)
    if gate and rule in MARKED:
        return rule, d, lo, hi
    if binary:
        return ("確定" if lo >= tau else "判定保留"), d, lo, hi
    y = max(LABELS, key=lambda l: (P[l], -LABELS.index(l)))
    if y == "確定" and lo < tau:
        y = "判定保留"
    return y, d, lo, hi


def run(data, k, tau, gate=False, mention=False, binary=False):
    """mention=True: 標識語がすべて言及なら、その文の v0.1 ラベルを「確定」（標識なし）として扱う。"""
    out = []
    for i, (s, rule, g) in enumerate(data):
        if mention and rule in MARKED and all_mention(s, classify_sentence(0, 0, s)):
            rule = "確定"
        m = Model([(ts, tr, tg["gold_label"]) for j, (ts, tr, tg) in enumerate(data) if j != i], k)
        P, neff = m.predict(s, rule)
        y, d, lo, hi = decide(P, neff, tau, rule, gate, binary)
        out.append({"id": g["id"], "category": g["category"], "sentence": s, "gold_label": g["gold_label"],
                    "v01_label": rule, "pred_label": y, "assert_degree": f"{d:.3f}",
                    "ci95_lo": f"{lo:.3f}", "ci95_hi": f"{hi:.3f}", "neff": neff,
                    "correct": int(y == g["gold_label"]), "abstain": int(y == "判定保留")})
    return out


def fmt(m):
    return (f"誤確定率={m['false_commit_rate']}  持ち越し再現率={m['carry_recall']}"
            f"  [参考 正解率={m['ref_accuracy']} 判定保留率={m['ref_abstention_rate']}]")


def main() -> int:
    with open(os.path.join(HERE, "gold_set.csv"), encoding="utf-8", newline="") as f:
        gold = list(csv.DictReader(f))
    data = [(g["sentence"], classify_sentence(0, 0, g["sentence"]).label, g) for g in gold]

    v01 = [{"gold_label": g["gold_label"], "pred_label": r, "correct": int(r == g["gold_label"]),
            "abstain": int(r == "判定保留")} for _, r, g in data]
    allab = [{"gold_label": g["gold_label"], "pred_label": "判定保留",
              "correct": int(g["gold_label"] == "判定保留"), "abstain": 1} for _, _, g in data]
    print("比較: v0.1ルール        ", fmt(metrics(v01)))
    print("比較: 全部判定保留      ", fmt(metrics(allab)))

    res_a = run(data, K_DEFAULT, TAU_DEFAULT)
    print(f"手順3A ゲートなし k={K_DEFAULT} τ={TAU_DEFAULT} ", fmt(metrics(res_a)))
    res = run(data, K_DEFAULT, TAU_DEFAULT, gate=True)
    print(f"手順3B 標識ゲート k={K_DEFAULT} τ={TAU_DEFAULT} ", fmt(metrics(res)))
    res_m = run(data, K_DEFAULT, TAU_DEFAULT, gate=True, mention=True)
    print(f"手順3B+位置フラグ k={K_DEFAULT} τ={TAU_DEFAULT} ", fmt(metrics(res_m)))
    data_n = [(normalize(s), classify_sentence(0, 0, normalize(s)).label, g) for s, _, g in data]
    res_cn = run(data_n, K_DEFAULT, TAU_DEFAULT, gate=True, mention=True, binary=True)
    print(f"手順3C+文体統一 k={K_DEFAULT} τ={TAU_DEFAULT} ", fmt(metrics(res_cn)),
          f" 確定→確定={sum(r['pred_label'] == '確定' for r in res_cn if r['gold_label'] == '確定')}/23")
    res_c = run(data, K_DEFAULT, TAU_DEFAULT, gate=True, mention=True, binary=True)
    print(f"手順3C 標識なし→確定/保留 k={K_DEFAULT} τ={TAU_DEFAULT} ", fmt(metrics(res_c)))
    with open(os.path.join(HERE, "step3c_result.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res_c[0].keys()))
        w.writeheader()
        w.writerows(res_c)
    conf = [r for r in res_c if r["gold_label"] == "確定"]
    print(f"  3C 確定を確定と出せた数: {sum(r['pred_label'] == '確定' for r in conf)}/{len(conf)}"
          f"（3B: {sum(r['pred_label'] == '確定' for r in res if r['gold_label'] == '確定')}）")
    with open(os.path.join(HERE, "step3_result.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0].keys()))
        w.writeheader()
        w.writerows(res)

    grid = []
    for k in (0.5, 1, 2, 4, 8):
        for tau in (0.0, 0.3, 0.5, 0.7):
            for gate in (False, True):
                m = metrics(run(data, k, tau, gate))
                grid.append({"k": k, "tau": tau, "gate": int(gate), **m})
    with open(os.path.join(HERE, "step3_grid.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(grid[0].keys()))
        w.writeheader()
        w.writerows(grid)
    print("\n感度（k×τ）:")
    for g in grid:
        print(f"  k={g['k']:<4} τ={g['tau']:<4} gate={g['gate']} 誤確定={g['false_commit_rate']} 持ち越し={g['carry_recall']}"
              f" 正解率={g['ref_accuracy']} 保留率={g['ref_abstention_rate']}")
    print("\n既定設定（3B）の誤確定:")
    for r in res:
        if r["pred_label"] == "確定" and r["gold_label"] != "確定":
            print(f"  {r['id']} 正解={r['gold_label']} d={r['assert_degree']} [{r['ci95_lo']}-{r['ci95_hi']}] {r['sentence']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
