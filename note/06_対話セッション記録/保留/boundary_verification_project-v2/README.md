---
id: NOTE-BVP-V2-README
kind: note
created: 2026-12-11
author: M-Tokuni
title: "境界検証・事実突き合わせプロジェクト (Boundary Verification Project)"
---

# 境界検証・事実突き合わせプロジェクト (Boundary Verification Project)

論文・技術文書・仕様書・レポート・AI出力テキストなどの**確定・出力済み文章**を対象に、言葉の境界線の曖昧さ、近似語のズレ、逃げ・緩衝の否定表現（R1〜R4）を検出し、境界比較表および事実突き合わせを行うためのローカルプロジェクト一式です。

## 対象範囲（スコープ境界）

- **対象（In-Scope）**：論文、技術文書、仕様書、記事、レポート、AIが生成した回答テキスト（`.md` / `.txt` 等）
- **対象外（Out-of-Scope）**：動画字幕（`.srt` / `.vtt`）、音声文字起こし、口頭会話ログ（話者分離・タイムスタンプ復元・映像補完が必要なもの）

## ディレクトリ構成

```text
boundary_verification_project/
├── README.md                              # 本ファイル
├── docs/
│   ├── 01_lexicon_and_traps.md            # 境界語100語・近似語のズレ・否定表現の罠一覧
│   ├── 02_rules_and_prompt.md             # R1〜R4検証ルール・Fail-Closed基準・実行用プロンプト
│   └── 03_comparison_and_factcheck.md     # 論文・出力文章用「境界比較表」・事実突き合わせ手順＆台帳
└── scripts/
    └── hedge_checker.py                   # 逃げ表現の自動検出チェッカー（Python 3.9+ 標準ライブラリのみ）
```

## クイックスタート（チェッカー実行）

```bash
# Markdown / テキストファイルを検査
python scripts/hedge_checker.py target.md

# 標準入力から検査（検出時に終了コード 1 を返す Fail-Closed モード）
echo "その方針は間違いではありませんが、一概には言えません。" | python scripts/hedge_checker.py --strict

# JSON 形式で出力
python scripts/hedge_checker.py target.md --json
```

`hedge_checker.py` が出力する行・列番号（`L行:C列`）は、`docs/03_comparison_and_factcheck.md` の境界比較表における「箇所」列のアンカーとしてそのまま接続できます。
