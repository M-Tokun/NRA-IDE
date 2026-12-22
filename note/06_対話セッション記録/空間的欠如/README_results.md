---
id: NOTE-SA-README-RESULTS
kind: note
created: 2026-12-20
title: "部分集合和：剰余ビットセット枝刈りの測定"
---

# 部分集合和：剰余ビットセット枝刈りの測定

## 実装（すべて独立、相互に検算）
- `solvers.h` : brute_count（総当たり 2^n、Gray code）/ mitm_count（2^(n/2)）/
  dp_count（擬多項式カウントDP）/ bitset_exists（64和/語のビット並列到達判定）
- `gen_residue.py` : インスタンス特化Cの生成器。法M・要素値・接尾辞到達剰余集合を
  コンパイル時定数として埋め込み、境界枝刈り＋剰余枝刈りのDFSを出力する。
- `verify.c` / `verify_gen.sh` : 検算ハーネス

## 枝刈り規則
- (A) 境界: cur > target、または cur + suffix_sum < target で打ち切り
- (B) 剰余: (target - cur) mod M が接尾辞の到達剰余集合になければ打ち切り
  （健全。到達不能な剰余なら、その接尾辞のどの部分集合も目標値に届かない）

## 検算の結果
- brute vs mitm : 4,120件、不一致 0（YES/NOではなく部分集合の個数まで一致）
- dp_count      : 3,843件、不一致 0
- bitset_exists : 3,843件、不一致 0
- 生成DFS vs brute : 360件、不一致 0
- n≧36 は brute が届かないため mitm と突き合わせ（全点一致）

## 検算で見つかった不具合
初版の生成DFSは、cur == TARGET を検出しても return せず、以降の「選ばない」経路で
同一の部分集合を深さ分だけ重複計上していた。n=20 で 2（正解 1）、n=28 で 4（正解 2）。
要素が全て1以上なので一致時点で return するのが正しく、修正後は全件一致。
