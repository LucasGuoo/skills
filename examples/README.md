[中文首页](../README.md) · [English home](../README.en.md)

# 同一个改动，两种用法

[price.py](price.py) 模拟了一次精简代码的改动。规则很简单，只有没指定价格时才用原价，指定为 0 表示免费。文件故意保留了错误，便于反复试用。

从仓库根目录运行 `python examples/price.py`，Windows 也可以使用 `py examples/price.py`。三列依次为指定价格、改动前、改动后。

```text
None 100 100
80 80 80
0 0 100
```

### 提交前审查

> $change-review 比较 examples/price.py 里的 before 和 after。只有 None 表示没指定价格。先别改代码。

一条有用的审查意见会指出 `after` 里的 `override or price` 将 0 当成假值，导致免费商品按原价收费。可用 `after(100, 0) == 0` 做回归检查，同时保留对 None 和普通折扣的覆盖。

### 换个会话继续

> $project-handoff 把刚才的检查结果交给下一位开发者。这里只是演示，请把交接写在对话里，保留原文件。

交接示例（假设已运行示例）：

> 比较了 examples/price.py 中的两个实现。运行 python examples/price.py 后，只有指定价为 0 的结果发生变化，从 0 变成了 100。尚未修改代码。下一步在临时副本中试用显式的 None 判断。原价为 100 时，三个返回值应依次为 100、80、0。保留仓库里的错误示例。

## English

Run `python examples/price.py` from the repository root. The columns are the override, the old result and the new result. Only None means “use the original price.”

> $change-review Compare before and after in examples/price.py. Zero is a valid price. Leave the file unchanged.

Look for a concrete finding. In `after`, the expression `override or price` treats zero as missing and charges 100 for a free item. A regression test should cover `after(100, 0) == 0`.

> $project-handoff Leave the next developer a short note about the check in this chat. Keep the example intact.

After running the example, a useful note records the command and the 0 → 100 discrepancy, then suggests trying an explicit None check in a scratch copy. The corrected results should be 100, 80 and 0.
