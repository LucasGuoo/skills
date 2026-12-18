---
name: dingtalk-python-node
description: Write or debug a Python step in DingTalk AI Table automation (钉钉自动化流 Python 节点), including input mapping and downstream output types.
---

# 钉钉自动化 Python 节点

先看用户提供的节点模板、脱敏输入和下游字段。只追问会改变实现的信息，例如输出是对象还是 JSON 文本。不要索取密钥或真实客户记录。

1. 从样例画出输入路径，区分数组、对象和序列化文本。仅在确实为 JSON 字符串时解析。确认字段显示名和实际键的对应关系，不能靠猜测生成字段 ID。
2. 沿用编辑器给出的入口签名。明确缺字段、空值、0、False 和空数组各自的处理规则。遇到未知结构，指出出错的记录位置和字段名，避免把整条记录写进日志。
3. 明确返回键、类型和下游绑定。若节点要求字符串，仅在输出边界序列化一次。涉及外部写入时将转换和发送分开，先用模拟响应验证，避免重复发送。
4. 交付可粘贴代码、输入输出示例和测试结果。区分本地验证和平台联调。

[示例代码](scripts/node.py) 约定 params.records 为对象数组，amount 为模拟键。输入 `{"records":[{"amount":0},{"amount":null}]}` 应返回 `{"values":[0],"missing":1}`。键缺失应报错，避免映射错误被当成空值。
