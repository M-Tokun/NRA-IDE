"""mention_flag.py — 標識語が「言及」か「使用」かを位置で分けるフラグ（1本だけ）

Python 3.9+ 標準ライブラリのみ。

規則:
  対象は状態の標識語（未確定 U・推定 E）だけ。量・程度・評価の曖昧語（A）は名詞を修飾するのが
  ふつうの使い方なので対象外（例:「1,200体以上の」は言及ではない）。
  v0.1 がラベルを決めた標識語（u.reasons）の、文中のすべての出現について直後を見る。
  直後が名詞句をつなぐ語（と／を／の／は／が／も／・／情報／事項）なら、その出現は「言及」。
  ただし「とされ」「と言われ」「とみ」「と思」「と考」（伝聞・推量の述語）と「のまま」は使用として扱う。
  それ以外（文末・である・だ・であり・ながら・に・では 等）は「使用」。
  標識語の出現がすべて言及なら True（＝この文の標識は話題として挙げられているだけ）。
"""
from __future__ import annotations

import re

MENTION_AFTER = re.compile(
    r"^(?:と(?!され|言われ|いわれ|み|思|考)|を|の(?!まま)|は|が|も|・|情報|事項)"
)


def all_mention(s: str, u) -> bool:
    hits = [h for h in u.reasons if h.rule[0] in "UE"]
    if not hits or len(hits) != len(u.reasons):
        return False
    for h in hits:
        for m in re.finditer(re.escape(h.text), s):
            if not MENTION_AFTER.match(s[m.end():]):
                return False
    return True
