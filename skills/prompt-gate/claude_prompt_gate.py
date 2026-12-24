"""Claude Code の UserPromptSubmit hook。共通判定 _prompt_gate.apply() を呼ぶ薄いラッパー。

入力（stdin の JSON）の "prompt" を判定し、注入する文脈があれば
hookSpecificOutput.additionalContext として返す。入力は止めない（常に終了コード 0）。
判定できない入力（JSON でない等）は承認を書かず、残りの承認を消す（安全側）。
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _prompt_gate  # noqa: E402

# IDE 拡張が入力の先頭に付ける「開いているファイル」の情報。文面全体が一致するときだけ対象にする
IDE_OPENED_FILE_RE = re.compile(
    r"<ide_opened_file>The user opened the file [^<>\r\n]+ in the IDE\. "
    r"This may or may not be related to the current task\.</ide_opened_file>")


def strip_ide_opened_file(prompt: str) -> str:
    """先頭の IDE 情報を1個だけ取り除く。それ以外の形には手を加えない（合言葉と一致せず、承認は作られない）。"""
    text = prompt.strip(_prompt_gate.STRIP)
    match = IDE_OPENED_FILE_RE.match(text)
    return text[match.end():] if match else prompt


def _read_stdin() -> str:
    """hook の入力は UTF-8。Windows の既定（cp932）で読むと日本語が化けて一致しない。"""
    buffer = getattr(sys.stdin, "buffer", None)
    if buffer is None:  # 試験で StringIO に差し替えたとき
        return sys.stdin.read()
    return buffer.read().decode("utf-8")


def main() -> int:
    try:
        payload = json.loads(_read_stdin() or "{}")
        prompt = payload.get("prompt")
        if not isinstance(prompt, str):
            raise ValueError("prompt is not a string")
        context = _prompt_gate.apply(strip_ide_opened_file(prompt))
    except Exception:  # noqa: BLE001 - 判定不能は承認なしへ倒す
        _prompt_gate.approval.clear_all()
        return 0
    if context:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": context}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
