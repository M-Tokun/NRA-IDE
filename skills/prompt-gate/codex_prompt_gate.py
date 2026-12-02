"""Codex UserPromptSubmit を既存の共通判定へ接続する。

入力は UTF-8 JSON の prompt 原文。追加文脈を Codex の形式で返す。
診断ログには入力の構造・文字数・結果だけを記録し、本文は保存しない。
"""
from __future__ import annotations

import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _prompt_gate  # noqa: E402

LOG_PATH = _prompt_gate.ROOT / ".agent_state" / "hooks" / "prompt_gate_codex.jsonl"


def _read_stdin() -> str:
    # Windows の既定エンコーディングに依存せず、hook の UTF-8 を読む。
    buffer = getattr(sys.stdin, "buffer", None)
    return buffer.read().decode("utf-8") if buffer is not None else sys.stdin.read()


def extract_prompt(payload: object) -> str:
    if isinstance(payload, dict) and isinstance(payload.get("prompt"), str):
        return payload["prompt"]
    raise ValueError("prompt is not a string")


def _shape(value: object) -> object:
    if isinstance(value, dict):
        return {k: _shape(v) for k, v in value.items()}
    return type(value).__name__


def _log(**fields: object) -> None:
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        record = {"at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), **fields}
        with LOG_PATH.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    except OSError:
        # 診断ログの保存失敗は承認の判定結果と区別する。
        pass


def _emit(output: dict) -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(output, ensure_ascii=False), flush=True)


def main() -> int:
    payload: object = None
    try:
        payload = json.loads(_read_stdin() or "{}")
        prompt = extract_prompt(payload)
        context = _prompt_gate.apply(prompt)
    except Exception as exc:  # noqa: BLE001 - 不正入力・状態更新失敗から承認を発行しない
        try:
            _prompt_gate.approval.clear_all()
        except Exception:  # noqa: BLE001 - 取消不能なら継続を止める
            _log(result="CLEAR_FAILED", shape=_shape(payload), error=type(exc).__name__)
            _emit({"decision": "block", "reason": "prompt_gate: 承認を取り消せませんでした。操作を停止します。"})
            return 0
        _log(result="UNREADABLE", shape=_shape(payload), error=type(exc).__name__)
        _emit({})
        return 0
    _log(
        result="OK",
        shape=_shape(payload),
        prompt_chars=len(prompt),
        context=[word for word in _prompt_gate.CONTEXT if word in context],
    )
    _emit({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": context}}
          if context else {})
    return 0


if __name__ == "__main__":
    sys.exit(main())
