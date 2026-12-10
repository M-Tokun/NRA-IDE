#!/usr/bin/env python3
"""limit_search.py — 特徴を1つずつ足して性能の頭打ち・低下点を探す（計画の手順2）

Python 3.9+ 標準ライブラリのみ。

方法:
  - 分類器: 多項ナイーブベイズ（ラプラス平滑 alpha=1）。特徴はすべて「トークン」として扱う。
  - 評価: 1件抜き交差検証（LOOCV）。位置B値は各foldの学習側だけから集計する（漏れ防止）。
  - 指標: 主指標 = 誤確定率・持ち越し再現率（run_baseline.py と同じ定義）。参考 = 正解率。
  - 幅: LOOCV の予測を件単位で再標本化（ブートストラップ 1000 回）し 95% 区間を出す。
  - データ量の影響: 学習側を毎回ランダムに半分へ減らした場合（20 回平均）も測る。

足す順（累積）:
  S0 v0.1 のラベル → S1 +文末1文字 → S2 +文末2文字 → S3 +文末3文字 → S4 +否定フラグ
  → S5 +位置B値 → S6〜 +文字2-gramハッシュベクトル（次元 4/8/16/32/64/128、次元だけ差し替え）

使い方:
  python3 eval/limit_search.py   # eval/limit_curve.csv と eval/limit_by_category.csv を書く
"""
from __future__ import annotations

import csv
import math
import os
import random
import re
import sys
import zlib
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from boundary_classifier import classify_sentence  # noqa: E402
from run_baseline import metrics  # noqa: E402

TRAIL = re.compile(r"[。．.！!」』）)\s]+$")


def core(s: str) -> str:
    return TRAIL.sub("", s)


# --- 特徴 -------------------------------------------------------------------
def f_rule(s, u):
    return ["R:" + u.label]


def f_end(n):
    def f(s, u):
        c = core(s)
        return [f"E{n}:" + c[-n:]] if len(c) >= n else [f"E{n}:<" + c]
    return f


NEG_END = re.compile(r"(?:ない|ません|ず|なかった)$")
NEG_DOUBLE = re.compile(r"(?:未\S{1,3}|不明|ていない|されていない|ない)(?:では|で|わけでは|とは)(?:ない|言えない)")
NEG_CONTRAST = re.compile(r"ではなく")


def f_neg(s, u):
    c, out = core(s), []
    if NEG_END.search(c):
        out.append("N:end")
    if NEG_DOUBLE.search(c):
        out.append("N:double")
    if NEG_CONTRAST.search(c):
        out.append("N:contrast")
    return out or ["N:none"]


def _hit_positions(s, u):
    """v0.1 が拾った語句ごとに、冒頭S/文中M/文末E のどこに出たかを返す。"""
    c = core(s)
    out = []
    for h in u.reasons + u.flags:
        i = c.find(h.text)
        if i < 0:
            continue
        pos = "S" if i == 0 else ("E" if i + len(h.text) >= len(c) else "M")
        out.append((h.text, pos))
    return out


def b_stats(train):
    """学習側だけで語句ごとの B(q)=(p_S+p_E)(1-Ĥ) を作る（Ĥ は3区分の正規化エントロピー）。"""
    cnt = defaultdict(Counter)
    for s, u, _ in train:
        for t, pos in _hit_positions(s, u):
            cnt[t][pos] += 1
    B = {}
    for t, c in cnt.items():
        N = sum(c.values())
        p = [c[k] / N for k in "SME"]
        H = -sum(x * math.log(x) for x in p if x > 0) / math.log(3)
        B[t] = (p[0] + p[2]) * (1 - H)
    return B


def f_pos(stats):
    def f(s, u):
        bs = [stats[t] for t, _ in _hit_positions(s, u) if t in stats]
        return ["B:none"] if not bs else [f"B:{round(max(bs) * 4)}"]
    return f


def f_hash(dim):
    def f(s, u):
        c = core(s)
        return [f"H{dim}:{zlib.crc32(c[i:i + 2].encode()) % dim}" for i in range(len(c) - 1)]
    return f


STEPS = [
    ("S0 v0.1ラベル", ["rule"], None),
    ("S1 +文末1字", ["rule", "e1"], None),
    ("S2 +文末2字", ["rule", "e1", "e2"], None),
    ("S3 +文末3字", ["rule", "e1", "e2", "e3"], None),
    ("S4 +否定", ["rule", "e1", "e2", "e3", "neg"], None),
    ("S5 +位置B", ["rule", "e1", "e2", "e3", "neg", "pos"], None),
] + [(f"S6 +ハッシュ{d}次元", ["rule", "e1", "e2", "e3", "neg", "pos", "hash"], d) for d in (4, 8, 16, 32, 64, 128)]


def featurize(s, u, names, stats, dim):
    fns = {"rule": f_rule, "e1": f_end(1), "e2": f_end(2), "e3": f_end(3), "neg": f_neg}
    out = []
    for n in names:
        if n == "pos":
            out += f_pos(stats)(s, u)
        elif n == "hash":
            out += f_hash(dim)(s, u)
        else:
            out += fns[n](s, u)
    return out


# --- 多項ナイーブベイズ -------------------------------------------------------
def train_predict(train_xy, x, alpha=1.0):
    prior = Counter(y for _, y in train_xy)
    tok = defaultdict(Counter)
    vocab = set()
    for xs, y in train_xy:
        tok[y].update(xs)
        vocab.update(xs)
    V = len(vocab) + 1
    best, best_lp = None, -1e18
    for y, ny in sorted(prior.items()):
        tot = sum(tok[y].values())
        lp = math.log(ny / len(train_xy))
        for t in x:
            lp += math.log((tok[y][t] + alpha) / (tot + alpha * V))
        if lp > best_lp:
            best, best_lp = y, lp
    return best


def loocv(data, names, dim, train_frac=1.0, rng=None):
    preds = []
    for i, (s, u, g) in enumerate(data):
        train = [d for j, d in enumerate(data) if j != i]
        if train_frac < 1.0:
            train = rng.sample(train, max(2, int(len(train) * train_frac)))
        stats = b_stats(train) if "pos" in names else {}
        txy = [(featurize(ts, tu, names, stats, dim), tg["gold_label"]) for ts, tu, tg in train]
        preds.append(train_predict(txy, featurize(s, u, names, stats, dim)))
    return preds


def to_rows(data, preds):
    return [{"gold_label": g["gold_label"], "pred_label": p, "category": g["category"],
             "correct": int(p == g["gold_label"]), "abstain": int(p == "判定保留")}
            for (_, _, g), p in zip(data, preds)]


def boot_ci(rows, key, rng, B=1000):
    vals = []
    for _ in range(B):
        m = metrics([rows[rng.randrange(len(rows))] for _ in rows])[key]
        if m != "":
            vals.append(float(m))
    vals.sort()
    return f"{vals[int(0.025 * len(vals))]:.3f}", f"{vals[int(0.975 * len(vals)) - 1]:.3f}"


def main() -> int:
    with open(os.path.join(HERE, "gold_set.csv"), encoding="utf-8", newline="") as f:
        gold = list(csv.DictReader(f))
    data = [(g["sentence"], classify_sentence(0, 0, g["sentence"]), g) for g in gold]
    rng = random.Random(20261210)

    curve, bycat = [], []
    for name, names, dim in STEPS:
        rows = to_rows(data, loocv(data, names, dim))
        m = metrics(rows)
        stats_all = b_stats(data)
        n_tok = sum(len(featurize(s, u, names, stats_all, dim)) for s, u, _ in data) / len(data)
        fc_lo, fc_hi = boot_ci(rows, "false_commit_rate", rng)
        cr_lo, cr_hi = boot_ci(rows, "carry_recall", rng)
        half = [metrics(to_rows(data, loocv(data, names, dim, 0.5, rng))) for _ in range(20)]
        h_fc = sum(float(h["false_commit_rate"]) for h in half) / len(half)
        h_cr = sum(float(h["carry_recall"]) for h in half) / len(half)
        curve.append({
            "step": name, "avg_tokens_per_sentence": f"{n_tok:.1f}",
            "false_commit_rate": m["false_commit_rate"], "fc_ci95": f"{fc_lo}-{fc_hi}",
            "carry_recall": m["carry_recall"], "cr_ci95": f"{cr_lo}-{cr_hi}",
            "ref_accuracy": m["ref_accuracy"],
            "half_data_false_commit_rate": f"{h_fc:.3f}", "half_data_carry_recall": f"{h_cr:.3f}",
        })
        for cat in dict.fromkeys(g["category"] for g in gold):
            cm = metrics([r for r in rows if r["category"] == cat])
            bycat.append({"step": name, "category": cat, **{k: cm[k] for k in
                          ("n", "false_commit_rate", "carry_recall", "ref_accuracy")}})
        print(f"{name:<18} tok={n_tok:5.1f}  誤確定率={m['false_commit_rate']} [{fc_lo}-{fc_hi}]"
              f"  持ち越し={m['carry_recall']} [{cr_lo}-{cr_hi}]  正解率={m['ref_accuracy']}"
              f"  | 半量: 誤確定={h_fc:.3f} 持ち越し={h_cr:.3f}")

    for fn, rows in (("limit_curve.csv", curve), ("limit_by_category.csv", bycat)):
        with open(os.path.join(HERE, fn), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
