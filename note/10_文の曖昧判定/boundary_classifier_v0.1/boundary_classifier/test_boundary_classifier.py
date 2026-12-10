import unittest, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boundary_classifier import classify_sentence as c

CASES = [
    ("2026-08-26に技術報告書が公開された。", "確定"),
    ("停止の原因は未確定である。", "未確定"),
    ("どちらが原典に忠実かは判定していない。", "未確定"),
    ("被害は4つのリージョンに及んだとされる。", "未確定"),
    ("外部プロセスによって停止された可能性がある。", "推定"),
    ("外部からの関与は否定できない。", "推定"),
    ("この手法は間違いではない。", "曖昧語を含む"),
    ("監視に問題はなかった。", "曖昧語を含む"),
    ("掲示板を利用したエージェントは約1,200体である。", "曖昧語を含む"),
    ("HF事件の時系列", "判定保留"),
]

class T(unittest.TestCase):
    def test_labels(self):
        for s, want in CASES:
            with self.subTest(s=s):
                self.assertEqual(c(1, 1, s).label, want)
    def test_denominator_warning(self):
        self.assertTrue(any("分母" in w for w in c(1, 1, "攻撃関連の割合は約60%だった。").warnings))
    def test_causal_warning(self):
        self.assertTrue(any("因果" in w for w in c(1, 1, "キルスイッチが作動したため攻撃が止まった。").warnings))
    def test_no_inner_hit(self):  # 『否定できない』の中の語を二重に拾わない
        u = c(1, 1, "外部からの関与は否定できない。")
        self.assertEqual([h.rule for h in u.reasons], ["E6"])

if __name__ == "__main__":
    unittest.main()
