# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

target_hpabove
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 填目标当前生命／最大生命的阈值，`string` 为空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0.5, "string": ""}`（示例，不是枚举）。
# 语义
- 判定目标的当前生命比例 ≥ 阈值，取反为 <。
- Build 28385 自用技能 `effect_chance` 实测：阈值 0.01，查本人和队友均成立；本例不裁决等号。 [正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
- 在通常的 0～1 生命比例内，阈值大于 1 时未取反不会成立，阈值小于等于 0 时取反不会成立。这是可达条件，不是参数语法边界。
- 战斗中悬停怪物碰撞箱时可能重新判断，依据是 `actorStatus` 的表现，尚未直接测试这条生命比例 Rule。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
Rule参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"rule_type":"target_hpabove","is_false_rule":false,"rule_data":{"float":0.5,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B80:F80。 知识库编写者对生命比例 Rule 阈值边界及目标类 Rule 悬停判定的补充说明。 知识库编写者 2026-12-22 实测，见专题 78 自用技能对照。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`44`（打标存档第 1277、1279 行，游戏 Build 未核实）。
