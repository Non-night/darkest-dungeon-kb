# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

target_in_rank
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 填目标站位（零基），`string` 为空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": ""}`（示例，不是枚举）。
# 语义
- 检查目标站位，普通一至四号位填 0、1、2、3。size0 目标也可能填 −1，这只是类比 `in_rank` 的推测。
- Build 28385 自用技能 `effect_chance` 实测：二号位本人用 `target` 和 `performer` 查 `float: 1` 均成立，前方一号位队友只有取反成立。查 `float: 0` 时 `target` 仅取反成立，队友成立，未设 `performer` 对照。未测 size0。 [正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
- 划过驱散风险（推断，Win64 Build 28385 未测）：若取反配 `clear_buffs_on_rule_active`，鼠标只划过非匹配站位就可能清掉修饰，移回也不会自动补回。已测悬停重判的是 `actorStatus`，不是本组合。普通站位条件暂不生效不等于驱散。见[对照方法](../../Mechanics/104-连续对同一目标使用技能、历史目标记忆与结算前置.md#只限近战时为什么不宜靠划过目标驱散)。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/580100_crimson_court/features/crimson_court/shared/buffs/crimson_court.buffs.json:2596`，`TRINKET_DUELIST_SET_DMG_VS_RANK1`，只摘录Rule字段。

```json
{"rule_type":"target_in_rank","is_false_rule":false,"rule_data":{"float":0,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B85:F85。知识库编写者关于 size0 目标的类比，未实测。 Fire’s Edge Modding Features翻译（无夜译注）.xlsx：Buffs 工作表第 17 行；英文原表未收录。 知识库编写者 2026-12-22 自用实测见专题 78；悬停驱散风险另见专题 104，非该次实测。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`17`（打标存档第 1397、1399 行，游戏 Build 未核实）。
