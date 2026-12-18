import json
import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class Examples(unittest.TestCase):
    def test_price(self):
        code = runpy.run_path(str(ROOT / "examples/price.py"))
        self.assertEqual(code["before"](100, 0), 0)
        self.assertEqual(code["after"](100, 0), 100)  # Deliberate regression

    def test_node(self):
        node = runpy.run_path(str(SKILLS / "dingtalk-python-node/scripts/node.py"))["main"]
        self.assertEqual(node({"records": [{"amount": 0}, {"amount": None}]}),
                         {"values": [0], "missing": 1})
        self.assertEqual(node({"records": []}), {"values": [], "missing": 0})
        for bad in (None, {}, {"records": [{}]}, {"records": "[]"}):
            with self.assertRaises(ValueError):
                node(bad)

    def test_catalog(self):
        folder = SKILLS / "dingtalk-aitable-fields-excel"
        export = runpy.run_path(str(folder / "scripts/catalog.py"))["export"]
        data = json.loads((folder / "examples/schema.json").read_text(encoding="utf8"))
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalog.xlsx"
            export(data, path)
            book = load_workbook(path)
            self.assertEqual(book["字段"].max_row, 5)
            self.assertEqual(book["视图"].max_row, 2)
            self.assertEqual(book["字段"]["G3"].data_type, "s")
            self.assertEqual(book["字段"]["G3"].value, "=[数量]*10")
            self.assertEqual(book["字段"]["H4"].value, "商品")
            book.close()
            with self.assertRaises(FileExistsError):
                export(data, path)
