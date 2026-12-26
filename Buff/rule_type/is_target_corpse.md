# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

is_target_corpse
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- 无需额外参数，`float` 写 0，`string` 写空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": ""}`（示例，不是枚举）。
# 语义
- 目标是原版小尸体（大类 ID 为 `corpse`），不包括 `corpse_large` 或仅带 `corpse` 类型的其他怪物。
- Build 28385 自用技能 `effect_chance` 实测：本人和队友都是活英雄，均仅取反成立。本例不含任何尸体，不能用于确认尸体范围或击杀判定。 [正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
Rule参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"rule_type":"is_target_corpse","is_false_rule":false,"rule_data":{"float":0,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B86:F86。 Fire’s Edge Modding Features翻译（无夜译注）.xlsx：Buffs 工作表第 18 行；英文原表未收录。 知识库编写者 2026-12-22 实测，见专题 78 自用技能对照。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`54`（打标存档第 1421、1423 行，游戏 Build 未核实）。
