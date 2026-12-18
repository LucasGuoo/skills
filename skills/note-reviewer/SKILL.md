---
name: note-reviewer
description: Audit Markdown or Obsidian notes for broken links, orphan candidates, duplicates and metadata gaps (笔记体检). Use for review rather than building an index.
---

# 笔记体检

默认只读。限定用户指定的目录，跳过隐藏目录、链接到外部的目录和生成物。先识别本库的元数据约定；没有明确要求的属性不作为缺陷。

- 忽略代码块、行内代码和外部网址。解析 Markdown 相对链接与 Wiki 链接，分离别名、标题锚点和块引用。文件缺失与锚点无法核实分开报告。
- 对同名短链接列出候选路径，不自动选一个。范围外的链接标为未检查。仅在扫描范围完整时报告没有入链的候选，排除自引用并标明目录页和日记等可能的例外。
- 正文完全相同才报告内容重复。标题相同只提示消歧，主题相似只给出可核对的重叠段落。避免摘录私密正文。
- 按影响列出来源路径、行号、目标、证据和建议。汇总扫描范围与漏检项。不要自动合并、移动或删除笔记。

示例：有 work/缓存.md、study/缓存.md 时，`[[缓存|读书笔记]]` 属于歧义引用。若正文不同，不能据此推断为重复。
