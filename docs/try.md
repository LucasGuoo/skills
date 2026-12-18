# 试用说明 / Examples

开发类的两个 Skill 共用[价格示例](../examples/README.md)。

## 节点转换 / Python node

在仓库根目录运行以下命令。预期返回一个 0 和一个缺失计数。把第二条记录换成空对象时，应指出缺失的键。

```sh
python -c "import runpy; node=runpy.run_path('skills/dingtalk-python-node/scripts/node.py')['main']; print(node({'records':[{'amount':0},{'amount':None}]}))"
```

## 字段字典 / Excel catalog

```sh
python skills/dingtalk-aitable-fields-excel/scripts/catalog.py skills/dingtalk-aitable-fields-excel/examples/schema.json catalog.xlsx
```

期望四个字段、一个视图，公式保留为文本，关联表显示“商品”。输出文件已存在时换一个新名字。

## 知识库 / Notes

在临时目录创建三篇笔记。work/缓存.md 写“服务缓存”，study/缓存.md 写“浏览器缓存”，入口.md 写入以下内容：

```text
[[缓存]]
[失效](missing.md)
```

- `$knowledge-indexer 请为这个临时目录生成索引预览。` 应保留三篇笔记和两个不同的缓存路径。
- `$note-reviewer 检查这个目录的链接。` 应提示一个同名歧义和一处断链，不能把两篇缓存笔记合并。

以上均为预期行为。使用真实笔记库前先在临时目录试用。
