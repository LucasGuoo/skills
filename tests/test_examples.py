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
        # Only the zero-price case should expose the deliberate regression.
        for override, old, new in [(None, 100, 100), (80, 80, 80), (0, 0, 100)]:
            with self.subTest(override=override):
                self.assertEqual(code["before"](100, override), old)
                self.assertEqual(code["after"](100, override), new)

    def test_node(self):
        node = runpy.run_path(str(SKILLS / "dingtalk-python-node/scripts/node.py"))["main"]
        self.assertEqual(node({"records": [{"amount": 0}, {"amount": None}]}),
                         {"values": [0], "missing": 1})
        self.assertEqual(node({"records": []}), {"values": [], "missing": 0})
        for bad in (None, {}, {"records": [{}]}, {"records": "[]"}):
            with self.assertRaises(ValueError):
                node(bad)

    def test_node_reports_position_without_echoing_the_record(self):
        node = runpy.run_path(str(SKILLS / "dingtalk-python-node/scripts/node.py"))["main"]
        with self.assertRaises(ValueError) as caught:
            node({"records": [{"amount": 0}, {"memo": "sample"}]})
        self.assertEqual(str(caught.exception), "records[1].amount is missing")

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

    def test_catalog_marks_incomplete_metadata(self):
        folder = SKILLS / "dingtalk-aitable-fields-excel"
        export = runpy.run_path(str(folder / "scripts/catalog.py"))["export"]
        data = json.loads((folder / "examples/schema.json").read_text(encoding="utf8"))
        orders, _ = data["tables"]
        data["tables"] = [orders]
        del orders["fields"][1]["config"]["formula"]
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "partial.xlsx"
            export(data, path)
            book = load_workbook(path)
            self.assertEqual(book["字段"]["G3"].value, "未提供")
            self.assertEqual(book["字段"]["H4"].value, "未解析 products")
            book.close()

    def test_note_fixture(self):
        # Preserve the exercise inputs. The agent's analysis is checked manually.
        notes = ROOT / "examples/notes"
        self.assertEqual(len(list(notes.rglob("*.md"))), 3)
        work = (notes / "work/缓存.md").read_text(encoding="utf8")
        study = (notes / "study/缓存.md").read_text(encoding="utf8")
        self.assertNotEqual(work, study)
        start = (notes / "start.md").read_text(encoding="utf8").splitlines()
        self.assertIn("[[缓存|读书笔记]]", start[2])
        self.assertIn("(missing.md)", start[3])
        self.assertFalse((notes / "missing.md").exists())

    def test_skills_are_discoverable(self):
        for folder in SKILLS.iterdir():
            if not folder.is_dir() or folder.name.startswith("."):
                continue
            with self.subTest(skill=folder.name):
                skill = folder / "SKILL.md"
                header = skill.read_text(encoding="utf8").split("---", 2)[1].splitlines()
                self.assertIn(f"name: {folder.name}", header)
                self.assertTrue(any(line.startswith("description: ") for line in header))
                agent = (folder / "agents/openai.yaml").read_text(encoding="utf8")
                self.assertIn(f"${folder.name}", agent)
                for home in ("README.md", "README.en.md"):
                    self.assertIn(f"({skill.relative_to(ROOT).as_posix()})",
                                  (ROOT / home).read_text(encoding="utf8"))
