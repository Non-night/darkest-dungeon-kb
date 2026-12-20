# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

activated_last
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- 无需额外参数，`float` 写 0，`string` 写空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": ""}`（示例，不是枚举）。
# 语义
- 持有英雄行动序列的末个行动点或正在执行该行动点。单刷对照中，天然回合及随后三次额外行动都满足末位（专题 88）。
- 仅适用于英雄，轮初速度结算并排好行动点后按英雄序列判断。心控英雄仍计入，怪物不计；战斗外两项都不成立。
- 同一英雄的两个行动点分占首尾时可同时满足 activated_first 和 activated_last，并不证明单刷。取反表示不持有对应的末位行动点。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
Rule参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"rule_type":"activated_last","is_false_rule":false,"rule_data":{"float":0,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B82:F82。专题 88。 知识库编写者提供的行动队列相关 Buff Rule 专项测试。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`48`（打标存档第 1325、1327 行，游戏 Build 未核实）。
