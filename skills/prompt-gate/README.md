# prompt-gate — 合言葉の機械判定

AGENTS.md §7「合言葉の完全一致」の機械側。利用者の入力を受け取る hook が、合言葉（`git push`・`commit まで`）との完全一致を判定し、1回限りの承認ファイルを書く。AI は判定せず、承認を作らない。承認を使うのは `scripts/push.py run` と `scripts/commit.py run`。

設計の理由：`local_reports/route_design_20261126/RATIONALE.md`（git 管理外。要旨は下の「前提」と「限界」）。

## ファイル

| ファイル | 役割 |
|---|---|
| `_prompt_gate.py` | 共通判定（経路 10〜99）。`decide()` は副作用なし、`apply()` が承認の書込み・消去と decline を行う |
| `claude_prompt_gate.py` | Claude Code の UserPromptSubmit hook のラッパー。IDE 拡張が先頭に付ける `<ide_opened_file>` の情報を1個だけ除いてから共通判定へ渡す |
| `codex_prompt_gate.py` | Codex の UserPromptSubmit hook のラッパー。`.codex/hooks.json` から呼び、UTF-8 JSON の `prompt` 原文を共通判定へ渡す |
| `cline_prompt_gate.py` | Cline の UserPromptSubmit hook のラッパー（`.clinerules/hooks/UserPromptSubmit.ps1` が呼ぶ）。入力は平坦 `{"prompt"}` と入れ子 `{"userPromptSubmit":{"prompt"}}` の両方を受ける。解釈できなければ承認を消し errorMessage で知らせる |
| `gemini_prompt_gate.py` | Gemini CLI の BeforeAgent hook のラッパー（`.gemini/settings.json` の `hooks.BeforeAgent` が呼ぶ）。`{"prompt"}` を受け、注入文脈は `hookSpecificOutput.additionalContext`（`hookEventName: "BeforeAgent"`）、該当なし・解釈不能時は `{}` を返す |
| `antigravity_prompt_gate.py` | Antigravity IDE の PreInvocation hook のラッパー（`.agents/hooks.json` の `nra-prompt-gate.PreInvocation` が呼ぶ）。`invocationNum == 0` のときだけ `lastUserInput` を判定し、注入文脈は `injectSteps.systemMessage`、該当なし・再呼び出し・解釈不能時は `{}` を返す |
| `../../scripts/approval.py` | 承認ファイルの書込み・消費（1回限り）・消去 |

承認ファイル：`.agent_state/approvals/push.json`・`commit.json`（git 管理外）。

## 注入する文脈

| 語 | 条件 | AI の動き |
|---|---|---|
| PUSH_RUN | 「git push」かつ push 計画が保留中 | AGENTS.md 55：push.py run |
| PUSH_PREPARE | 「git push」で計画なし | AGENTS.md 57：push.py prepare |
| COMMIT_RUN | 「commit まで」（間の空白は1個か無し） | AGENTS.md 58・59 |
| NOT_EXACT | commit・push を含む不一致 | 「完全一致していません」と返し、実行しない |
| PUSH_DECLINED | 計画が保留中で、git push 以外の入力 | 計画は取り消し済み |

AI が文脈を読み違えても、承認がなければ push.py・commit.py は STOP する。

## 前提（各ホストで確かめること）

1. 入力が AI に渡る前に、入力の原文を受け取る hook がある。
2. その hook がファイルを書き、AI の文脈へ文を注入できる。
3. ツール実行の前に、`.agent_state/approvals/` への AI の書込みを拒否できる。
4. セッション開始時に動く hook がある（保留中の計画・承認を消す）。

Claude Code 以外のホストは未確認。対応する hook がなければ承認は作られず、push・commit は止まる（安全側）。

Claude Code の IDE 情報（2026-12-24 追加、修正後の実機は未確認）：IDE でファイルを開いていると、拡張が `<ide_opened_file>The user opened the file … in the IDE. …</ide_opened_file>` を入力の先頭に付けるため、合言葉が完全一致しなかった。
- 対処：`claude_prompt_gate.py` が、先頭にあり、文面全体が決まった形のときだけ1個取り除く。残りは今までどおり完全一致で判定する。
- 対象外：`<ide_selection>` など他のタグ、2個以上、文面の変更。いずれも不一致になり、承認は作られない（安全側）。

Cline（2026-11-26 追加、2026-11-27 実機で確認）：Cline で commit・push が `NO_APPROVAL` で止まった原因は2つ。(1) hook が未登録だった。(2) Cline は入力を `<user_input mode="act">…</user_input>`（Plan では `mode="plan"`）で包んで渡すため、完全一致しなかった。
- 確認済み：`UserPromptSubmit.ps1` は Cline 4.1.22 で発火する。入力は入れ子 `{"userPromptSubmit":{"prompt"}}`。
- 対処：`cline_prompt_gate.py` が、全体がこの包みの形のときだけ中身を取り出して判定する。それ以外は手を加えない。
- 未確認：contextModification の注入が AI に届くか。承認の書込みとは別。
- 記録：発火ごとに `.agent_state/hooks/prompt_gate_cline.jsonl`（入力のキー構造・文字数・判定。本文は記録しない）と `prompt_gate_cline_ps1.log`（呼出し時刻）に追記する。
前提3（承認への AI の書込み拒否）と前提4（セッション開始時の消去）は、既存の agents-md-guard（Cline の PreToolUse・TaskStart）が担う。

Gemini CLI（2026-11-27 追加、実機は未確認）：`.gemini/settings.json` の `hooks.BeforeAgent`（`matcher: "*"`）から `gemini_prompt_gate.py` を呼ぶ。
- 記録：発火ごとに `.agent_state/hooks/prompt_gate_gemini.jsonl`（入力のキー構造・文字数・判定結果。本文は記録しない）に追記する。
- 未確認：Gemini CLI 実機での `BeforeAgent` 発火、stdin JSON の `prompt` キー・包みタグ有無、`additionalContext` の到達。
- 前提3・前提4は既存の agents-md-guard（Gemini の `BeforeTool`・`SessionStart`）が担う。

Antigravity IDE（2026-11-27 追加・実機 commit/push 通過確認済み）：`.agents/hooks.json` の `nra-prompt-gate.PreInvocation` から `antigravity_prompt_gate.py` を呼ぶ。
- 1回限り保証：`PreInvocation` はツール実行後の再呼出しやバックグラウンドタスク完了の自動再開でも発火する。そのため、`invocationNum == 0` かつ `transcriptPath` 内の最後の `USER_EXPLICIT` / `USER_INPUT` の `step_index` が前回処理値から進んだときだけ判定・承認発行を行い、それ以外は再発行せず `{}` を返す（状態保存先：`.agent_state/hooks/prompt_gate_antigravity_state.json`）。
- 記録：発火ごとに `.agent_state/hooks/prompt_gate_antigravity.jsonl`（`invocation_num`・`user_step`・入力のキー構造・文字数・判定結果。本文は記録しない）に追記する。

## Codex の登録と実機確認

本節は操作経路の説明であり、NRA理論の正典ではない。

- 目的（Why）: Codex の利用者入力を既存の合言葉判定へ接続する。
- 対象・場所（What / Where、50）: `.codex/hooks.json` の `UserPromptSubmit` に入口を1件登録。合言葉、承認ファイル形式、共通判定、commit用スクリプトは変更しない。
- 方法（How）: `codex_prompt_gate.py` が文字列の `prompt` を読み、`hookSpecificOutput.additionalContext`（`hookEventName: "UserPromptSubmit"`）を返す。独自の包みタグ除去はしない。
- 記録: `.agent_state/hooks/prompt_gate_codex.jsonl` に発火時刻、入力のキー構造、文字数、結果を追記。本文・セッションIDの値は保存しない。診断ログの保存失敗は判定結果と別に扱う。
- 不正JSON・非文字列・UTF-8解読失敗時は既存承認を取り消して `{}` を返す。取消処理にも失敗した場合は `decision: "block"` を返す。
- 未確認（0）: 利用中のCodexクライアントでの発火、信頼状態、追加文脈の到達。隔離試験の成功だけでは実機確認済みとしない。

設定変更後は利用者が実クライアントでhookを確認・信頼する。CLIでは `/hooks` を使う。新規・変更されたhookは信頼されるまでスキップされる。AIは信頼記録を更新せず、手動で承認を発行する代替経路も追加しない。VS Code拡張で同じ操作を利用できるかは実クライアントで確認し、CLIの動作をそのまま当てはめない。

```text
10 利用者が実クライアントで登録・信頼を確認する。確認不能なら STOP
20 新規セッションで既存の開始時処理を確認する。確認不能なら STOP
30 利用者が通常入力を送り、発火ログの追加を確認する。確認不能なら STOP
40 今回のコミット対象を提示し固定する。対象不明なら STOP
50 利用者が合言葉を入力する
60 発火ログ・COMMIT_RUN文脈・承認生成をそれぞれ照合する。不一致なら STOP
70 commit.py が承認を消費し、指定対象だけを記録したことを確認する
80 DONE・commit ID・対象外ファイルの保持を報告して終了する
```

試験は `python -B -m unittest tests.test_codex_hook_commands tests.test_prompt_gate tests.test_commit_gate tests.test_agents_md_guard -v`。`tests.test_codex_prompt_gate`（ラッパー単体の試験）は未作成である。`test_codex_hook_commands` は hook の起動だけを確認し、診断ログ `prompt_gate_codex.jsonl` に `UNREADABLE` を追記する（実機の発火の記録ではない。見分け方は docs/ERROR_MANUAL.md §4 事例1）。承認・計画・ログを一時領域へ差し替える試験は `test_prompt_gate`・`test_commit_gate`。元のコミット対象とhook修復差分は分け、実機入力前に対象を再確認する。

一次資料: [Codex hooks](https://learn.chatgpt.com/docs/hooks#userpromptsubmit)、[hookの確認と信頼](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks)。

## 限界

- 承認ファイルはリポジトリ内のファイルで、OS の境界ではない。スクリプト経由の書込みは文字列ガードで見えない。
- Claude Code の登録先は `.claude/settings.json` の `hooks.UserPromptSubmit`。2026-11-26 に実機で、承認の書込み（「commitまで」）・消去（その他の入力）・NOT_EXACT の注入を確認した。
- hook の入力は UTF-8 のバイト列で届く。Windows の標準入力の既定（cp932）で読むと日本語の合言葉が一致しないため、ラッパーはバイト列から UTF-8 で読む。
