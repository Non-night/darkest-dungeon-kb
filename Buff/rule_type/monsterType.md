# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

monsterType
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填目标的 monster_type，例如 man、beast、unholy、eldritch、vampire、corpse、husk 或自定义类型。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": "eldritch"}`（示例，不是枚举）。
# 语义
- 进攻时逐个检查技能或 Effect 的实际目标是否具备指定怪物类型。文和实测与击杀附魔搭配时无法触发该附魔；这不否定普通进攻属性的目标筛选。见专题 96。
- Build 28385 自用技能 `effect_chance` 实测：`string: "man"` 对本人和队友两个英雄都正反双空，不是普通假，也不是只对自己失效。未据此证明内部返回值。 [正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
- 这条进攻型 Rule 也能修饰非技能 Effect 的适用属性，不适合防御向 Buff。技能层看技能目标，Effect 层看最终目标。见专题 79、迂回表第 62 条 P1204/X1411，知识库编写者 2026-11-03 确认。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:7187`，`QUIRK_monsterType_eldritch_ACC_D`，只摘录Rule字段。

```json
{"rule_type":"monsterType","is_false_rule":false,"rule_data":{"float":0,"string":"eldritch"}}
```

# 来源与可信度
- 整合版 Buff Rules!B47:F54。迂回表第 62 条；专题 79、96。 知识库编写者 2026-12-22 实测，见专题 78 自用技能对照。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`14`（打标存档第 821、823 行，游戏 Build 未核实）。
