---
id: NOTE-AGENT-DESIGN-HARNESS-LOOP-GRAPH-20261223
kind: note
created: 2026-12-23
title: "AIエージェントを設計する：Harness・Loop・Graphの3層"
---

# AIエージェントを設計する：Harness・Loop・Graphの3層

2026年12月23日 · @M- TOKUNI

## 要点

- AIエージェントの構築は、**Harness（環境）、Loop（証拠）、Graph（権威）**の3層に分けて考えられます。
- 自動で起動 → ループとは呼べません。**検証器、停止ルール、コスト上限、状態保持**がそろって、初めて運用に値します。
- 費用は「100万トークンあたりの価格」ではなく**「完了したタスクあたりのコスト」**で見ます。

## 背景

2026年12月21日、AnthropicがClaude Opus 5.6とSonnet 5.6を公開しました。

|  | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- |
| API価格（100万トークン、入力/出力） | $4 / $20 | $2 / $10 |
| FrontierCode 2.0 | 57.6% | 52.1%（旧Opus 5.5は47.3%） |
| Terminal-Bench 4.1 | 73.0% | 67.9% |
| Claudeアプリ | 有料プラン | 有料プランと無料プラン（無料では既定モデル） |

出典（検索結果の抜粋で確認）：[explainx.ai](https://explainx.ai/blog/claude-opus-5-6-sonnet-5-6-launch-pricing-benchmarks-safeguards-december-2026)、[WinBuzzer](https://winbuzzer.com/2026/12/22/anthropic-pushes-frontier-ai-to-new-heights-with-claude-opus-5-6-xcxwbn/)

同社CEOのDario Amodei氏は、AIはすでに若手の弁護士、金融アナリスト、コンサルタントの仕事をこなせ、おそらく多くの雇用が失われると述べています。そのうえで勧めているのが、AIの使い方を学ぶことです。

## 3層の役割

| 層 | 決めること | 中身 |
| --- | --- | --- |
| **Harness** | 何ができるか | ツール、記憶、権限、実行ルール |
| **Loop** | 何が真実か | 外部からの検証と、続行・再試行・停止の判断 |
| **Graph** | 次に誰が決めるか | 依存関係、ルーティング、並列処理、失敗からの回復経路 |

3層は横並びの選択肢ではなく、下の層で処理できない故障を上の層が引き受ける「はしご」です。実行時には入れ子になり、モデルはLoopの中で、LoopはGraphの一ステップの中で、GraphはHarnessの環境の中で動きます。

どの層が欠けても問題が出ます。Loopのないエージェントは、自分が適切だと思ったところで止まります。HarnessのないLoopは、同じ間違いを定期的に繰り返すだけです。

## 成熟度の段階

| 段階 | 層 | 状態 |
| --- | --- | --- |
| 0 | **Chat** | 人が3層すべてを手作業で担う |
| 1〜2 | **Harness** | ツールを与え、次に記憶を与える |
| 3〜4 | **Loop** | 外部チェックを加え、間違いを検出して修正できるようにする |
| 5〜6 | **Graph** | 作業を構造化し、ゲートで失敗の拡散を防ぐ |
| 7 | **Learning** | 同じ種類の失敗を、次回はより低いコストで処理する |

## 起動はループではない

ある研究は36,000以上のリポジトリを調べ、自律ループを実際に動かしているプロジェクトを217件確認しました（[ガイド本文](https://x.com/iiiichigo_chan/status/2118397992239571196)）。その大多数は「エージェントを起動する」段階にとどまり、コスト上限、検証器、停止ルール、状態保持まで備えた例は大きく減ります。ワークフローを6,290回実行しながら、エージェント本体に一度も到達していなかった例もありました。

## 無料の公式資料

### 設計の考え方

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)：エージェントの基本パターン
- [Multi-Agent Research System](https://www.anthropic.com/research/multi-agent-research-system)：並列サブエージェントの統括
- [Writing Tools for Agents](https://www.anthropic.com/engineering/writing-tools-for-agents)：トークンを無駄にしないツール設計

### Claude Code

- [Overview](https://code.claude.com/docs/en/overview)：セットアップ
- [Subagents](https://code.claude.com/docs/en/sub-agents)：コンテキストを分離した専門エージェント
- [Hooks](https://code.claude.com/docs/en/hooks)：望ましくない動作を自動で止めるチェック
- [MCP Guide](https://code.claude.com/docs/en/mcp)：外部ツールやデータベースとの接続
- [GitHub](https://github.com/anthropics/claude-code)：公式リポジトリ

### 実装と学習

- [Anthropic Cookbook](https://github.com/anthropics/claude-cookbooks)：ツール使用、キャッシュ、ワークフローの実装例
- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python)：公式クライアントライブラリ
- [Anthropic Courses](https://github.com/anthropics/courses)：プロンプトとツール使用の講座
- [MCP Servers](https://github.com/modelcontextprotocol/servers)：MCPサーバー集
