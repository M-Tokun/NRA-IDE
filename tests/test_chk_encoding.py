import codecs
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import chk_encoding as chk


class EncodingTests(unittest.TestCase):
    def test_csv_bom_roundtrip(self):
        for prefix in (b"", codecs.BOM_UTF8):
            raw = prefix + "名前,値\r\n日本,1\r\n".encode()
            expected = raw.replace(b"\r\n", b"\n")
            self.assertEqual(chk.inspect(raw, is_csv=True), (["CRLF"], expected))
            self.assertEqual(chk.inspect(expected, is_csv=True), ([], expected))

    def test_csv_refuses_cell_changes_and_invalid_bytes(self):
        for raw in (b'1,"a\r\nb"\r\n', b"\xff", codecs.BOM_UTF8 * 2):
            self.assertIsNone(chk.inspect(raw, is_csv=True)[1])

    def test_csv_apply_and_binary_skip(self):
        with tempfile.TemporaryDirectory(dir=chk.ROOT) as folder:
            path = Path(folder) / "sample.CSV"
            path.write_bytes(codecs.BOM_UTF8 + b"a,b\r\n")
            names = [path.name, "book.XLS", "book.xlsx", "image.png"]
            attrs = b"".join(n.encode() + b"\0text\0auto\0" for n in names)
            with patch.object(chk, "ROOT", Path(folder)), \
                 patch.object(chk, "inventory", return_value=dict.fromkeys(names, "oid")), \
                 patch.object(chk, "git", return_value=attrs):
                self.assertEqual(chk.scan(names, fix=True, apply=True), 0)
                self.assertEqual(path.read_bytes(), codecs.BOM_UTF8 + b"a,b\n")
                self.assertEqual(chk.scan(names), 0)

    def test_non_utf8_and_ambiguous(self):
        for raw in ("日本".encode("cp932"), b"a\0b", codecs.BOM_UTF8 * 2):
            self.assertIsNone(chk.inspect(raw)[1])

    def test_explicit_only(self):
        with self.assertRaises(ValueError):
            chk.scan([], fix=True, apply=True)
        with self.assertRaises(ValueError):
            chk.scan(["../outside.md"], fix=True, apply=True)

    def test_preview_apply_and_repeat(self):
        with tempfile.TemporaryDirectory(dir=chk.ROOT) as folder:
            path = Path(folder) / "sample.md"
            raw = codecs.BOM_UTF8 + "日本語  \r\nB\rC\nD".encode()
            path.write_bytes(raw)
            with patch.object(chk, "ROOT", Path(folder)), \
                 patch.object(chk, "inventory", return_value={path.name: "oid"}), \
                 patch.object(chk, "git", return_value=b"sample.md\0text\0auto\0"):
                self.assertEqual(chk.scan([path.name], fix=True), 1)
                self.assertEqual(path.read_bytes(), raw)
                for _ in range(2):
                    self.assertEqual(chk.scan([path.name], fix=True, apply=True), 0)
                    self.assertEqual(path.read_bytes(), "日本語  \nB\nC\nD".encode())
