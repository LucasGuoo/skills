---
name: dingtalk-aitable-fields-excel
description: Export DingTalk AI Table field definitions, formulas, links and views into Excel (钉钉字段字典). For schema review only, not exporting record data.
---

# 钉钉字段字典

只处理元数据。优先使用已有脱敏导出；若用户要求在线读取，使用已授权的只读连接器，按当前工具说明枚举表、字段详情和视图，检查分页和权限范围。不要拉取业务记录、改表或猜测缺失的公式。

把数据整理成 [示例结构](examples/schema.json)。将字段详情按 tableId、fieldId 合并到各表，保留 config。导出前剔除无关标识和敏感常量。缺少权限时说明缺口，未知视图不要写成空数组。

使用 Python 3.10+ 和 openpyxl，从本 Skill 目录运行：

```sh
python scripts/catalog.py examples/schema.json catalog.xlsx
```

脚本接收本地 JSON，输出字段和视图两个工作表，配置以文本保存。公式不执行。按表核对字段和视图数量，检查关联目标是否可解析。未解析的 ID 要在交付说明中标明。基于样例生成的文件不能当成实表清单。
