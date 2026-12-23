# 试用说明 / Examples

[English](#english) · [中文首页](../README.md)

从仓库根目录运行命令。Windows 上如果只有 `py`，可用它代替 `python`。示例使用虚构数据，无需钉钉账号。

## 价格审查与交接

运行 `python examples/price.py`。原价 100 元，指定价 0 元时，旧版收费 0 元，新版误收 100 元。用 [change-review 和 project-handoff 的两段提示](../examples/README.md)试一次审查和交接，保留原文件中的错误。

## 节点转换 / Python node

上游传来金额 0 和空值，`dingtalk-python-node` 示例保留 0 并单独计算空值。

```sh
python -c "import runpy; node=runpy.run_path('skills/dingtalk-python-node/scripts/node.py')['main']; print(node({'records':[{'amount':0},{'amount':None}]}))"
```

输出为 `{'values': [0], 'missing': 1}`。把第二条记录换成 `{}` 时，报错 `records[1].amount is missing`。这样能发现输入字段映射错误。

## 字段字典 / Excel catalog

```sh
python skills/dingtalk-aitable-fields-excel/scripts/catalog.py skills/dingtalk-aitable-fields-excel/examples/schema.json catalog.xlsx
```

打开 `catalog.xlsx` 检查四个字段和一个视图。工作表“字段”中，G3 的 `=[数量]*10` 以文本保存，H4 显示关联表“商品”。输出文件已存在时换一个新名字。测试里的残缺样例会省去公式和商品表，此时 G3 显示“未提供”，H4 显示“未解析 products”。

## 知识库 / Notes

打开[三篇示例笔记](../examples/notes/)，在已安装对应技能的会话里分别试用。

> $knowledge-indexer 只看 examples/notes，按目录给我一份索引预览，保留所有路径。

应保留三条路径，包括 [work/缓存.md](../examples/notes/work/缓存.md) 和 [study/缓存.md](../examples/notes/study/缓存.md)。两篇同名笔记分别讨论服务端和浏览器缓存。

> $note-reviewer 只检查 examples/notes 里的链接，给我文件、行号和修复建议，不改原文。

[start.md](../examples/notes/start.md) 第 3 行有两个同名候选，第 4 行指向缺失的 `missing.md`。行内代码里的 `example.md` 应跳过。

## English

Run the commands above from the repository root. On Windows, `py` can replace `python`. All inputs are fictional.

| Exercise | What to check |
| --- | --- |
| [Review a price change and hand it off](../examples/README.md#english) | A free item now costs 100. Record the command and the exact input that exposes this regression. |
| Python node | Zero survives and one null counts as missing. Replace the second record with `{}` to see `records[1].amount is missing`. |
| Excel catalog | Four fields, one view. Cell G3 on the first sheet holds the formula as text. H4 resolves to the products table (商品). Use a fresh filename on each run. |
| `$knowledge-indexer Preview an index of examples/notes by folder.` | Keep all three paths, including the two distinct files named 缓存.md. |
| `$note-reviewer Check links in examples/notes without editing.` | In start.md, line 3 has two possible targets. Line 4 points to a missing file. Ignore the inline code. |

## 离线核对 / Offline checks

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

依赖安装后，[测试](../tests/test_examples.py)在本机核对脚本输出、示例笔记和技能入口。Agent 的实际回答及钉钉平台行为需另行核验。

After installing dependencies, tests run locally against scripts, sample notes and skill entries. Agent responses and live DingTalk behavior need separate verification.
