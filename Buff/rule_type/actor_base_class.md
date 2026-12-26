# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

actor_base_class
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填英雄职业 ID 或怪物大类 ID，不填 A/B/C 小类后缀。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": "fanatic"}`（示例，不是枚举）。
# 语义
- 逐个检查实际目标的英雄职业或怪物大类 ID。自用 `effect_chance` 能匹配本人职业；不能把职业当作唯一身份，或靠自己的职业 ID 排除本人。
- Build 28385 自用技能 `effect_chance` 实测：以本职业 ID 匹配，`.target target` 和 `.target performer` 指向本人时都成立；指向前方十字军时只有取反成立，改查 `crusader` 则成立。同 Build 的 DR287 五条自晕路径中，`stun_chance` 用本职业条件未压住自晕，无条件同量则压住；不能概括为 Rule 遇本人一定无效。见[两组实测对读](../../Mechanics/78-actor_base_class目标判定.md#自晕对照effect_chance-与-stun_chance)。
- 第 32 条 P882/X1030 末句的备选：把限定目标的概率 Buff 偷回英雄，再让 size0 通过 spawn 定向分别检查。原表只写计划，未确认实装。标志物仍是概率 Buff，偷取可能误带其他效果，只适合严格受控的环境。知识库编写者于 2026-11-03 确认该思路。
- 这条进攻型 Rule 也能修饰非技能 Effect 的适用属性，不适合防御向 Buff。技能层看技能目标，Effect 层看最终目标。见专题 79、迂回表第 62 条 P1204/X1411，知识库编写者 2026-11-03 确认。
- 知识库编写者 2026-11-05 补充：配合 `effect_chance` 和对群 Effect 可逐目标筛选，取代仅为定向而设的二段式二号机。单台定向 size0 也可能这样替换。目标已确定为自己时无需再筛职业，直接限制最终 Effect 即可。见专题 07。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/580100_crimson_court/features/crimson_court/shared/buffs/crimson_court.buffs.json:554`，`cc_trinket_dmgL_vs_fanatic`，只摘录Rule字段。

```json
{"rule_type":"actor_base_class","is_false_rule":false,"rule_data":{"float":0,"string":"fanatic"}}
```

# 来源与可信度
- 整合版 Buff Rules!B61:F61。迂回表第 62、79 条；专题 78、79；DR287。 迂回表第32条 P882/X1030末句；知识库编写者2026-11-03确认的有条件备选思路。 知识库编写者 2026-12-22 实测，见专题 78 自用技能对照。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`28`（打标存档第 989、991 行，游戏 Build 未核实）。
