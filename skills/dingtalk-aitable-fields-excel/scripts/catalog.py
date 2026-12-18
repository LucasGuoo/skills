"""Export a normalized, local schema. No network calls."""
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def add(sheet, values):
    text = [str(v) for v in values]
    if any(len(v) > 32767 for v in text):
        raise ValueError("Cell too long for Excel")
    sheet.append(text)
    for cell in sheet[sheet.max_row]:
        cell.data_type = "s"


def export(data, output):
    book = Workbook()
    fields = book.active
    fields.title = "字段"
    views = book.create_sheet("视图")
    add(fields, ["表 ID", "表名", "字段 ID", "字段名", "类型", "说明", "公式", "关联表", "配置"])
    add(views, ["表 ID", "表名", "视图 ID", "视图名", "类型"])
    tables = data["tables"]
    names = {t["tableId"]: t["tableName"] for t in tables}
    if not tables or len(names) != len(tables):
        raise ValueError("Expected nonempty tables with unique IDs")
    for table in tables:
        prefix = [table["tableId"], table["tableName"]]
        for f in table["fields"]:
            cfg = f.get("config") or {}
            target = cfg.get("linkedTableId") or cfg.get("targetSheet")
            link = names.get(target, f"未解析 {target}") if target else ""
            formula = cfg.get("formula", "未提供" if f["type"] == "formula" else "")
            add(fields, prefix + [f["fieldId"], f["fieldName"], f["type"],
                f.get("description", ""), formula, link, json.dumps(cfg, ensure_ascii=False)])
        for v in table["views"]:
            add(views, prefix + [v["viewId"], v["viewName"], v["type"]])
    for sheet in book:
        sheet.freeze_panes = "C2"
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="215559")
            sheet.column_dimensions[get_column_letter(cell.column)].width = 22 if cell.column < 6 else 44
    with Path(output).open("xb") as stream:
        book.save(stream)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python catalog.py input.json output.xlsx")
    export(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")), sys.argv[2])
