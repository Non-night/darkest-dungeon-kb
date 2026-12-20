# 魔免写法与 DOT 负向边界

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 三类写法

- **假魔免**：把流血、腐蚀等抗性提高到已知上限附近；超过该抗性上限的施加率仍可能穿透，因此不是严格免疫。
- **真魔免（弱魔免）**：常驻硬减挡住流血、腐蚀等伤害；在有效技能判定中，用 `skill` Rule 让另一条等量易伤抵消硬减，保留技能直伤。上次技能的判定可能残留到下一位受术者的回合开始，致使该挡的 DOT 没挡住。怪物侧可用，注意下文清残留的时机。
- **真魔免（强魔免）**：把弱魔免的条件项换成英雄持有的 `attacking_monster_type`。只有进入怪物攻击／反击的有效判定时，才抵消常驻硬减。除流血、腐蚀外，还会挡住反伤、道具真伤、友方及自身造成的真伤。英雄侧通常优先使用，怪物持有该 Rule 不生效。

## 两条 Buff 如何相抵

两条都用主类型 `damage_received_percent`，副类型写 `""`。这里不是 `combat_stat_multiply`，也不是 DOT 所受量修正。设 `M` 是正数，`1` 代表 100%。以没有其他易伤／硬减为例：

|写法|常驻项 A（`always`）|条件项 B（取反）|没有有效判定时|有效且不匹配时|
|---|---:|---|---|---|
|弱魔免|−M|+M，`skill`，填不存在的技能 ID|A 保留，M ≥ 1 时压到 0|A+B=0，正常结算|
|强魔免|−M|+M，`attacking_monster_type`，填不存在的怪物类型 ID|仅 A 生效，M ≥ 1 时压到 0|A+B=0，正常结算|
|反向弱魔免|+M|−M，`skill`，填不存在的技能 ID|M=1 时该乘区变为 2 倍|A+B=0，正常结算|

B 的 `is_false_rule` 为 `true`：有判定对象且 ID 不匹配，才会从普通 `false` 翻成 `true`。不在判定期间为 `null`，取反也不激活 B。若填了实际存在的 ID，遇到该 ID 时 B 反而不生效，不能用于覆盖全部技能／怪物攻击。`attacking_monster_type` 匹配的是 `monster_type`，不是怪物职业名、小类名或中文显示名。

以下是英雄侧强魔免的成对 Buff 定义示例。`kb_no_such_monster_type` 必须不在实际怪物类型中。演示取 M=1，额外易伤可能穿透；应按环境选择幅度，注意不同数量级的精度损失。要改弱魔免，只把 B 的 Rule 换成 `skill` 并把其 `string` 换成不存在的技能 ID。两条均须同时给同一持有者，保持相同的来源、持续与清除时点，`remove_if_not_active` 都写 `false`，否则 B 在条件不成立时被删掉会留下常驻硬减。此处未配施加入口，不是即装即用的 Mod。

```json
{
  "buffs": [
    {
      "id": "KB_StrongMagicImmunity_A",
      "stat_type": "damage_received_percent", "stat_sub_type": "", "amount": -1.0,
      "rule_type": "always", "is_false_rule": false, "rule_data": {"float": 0, "string": ""},
      "remove_if_not_active": false, "is_clear_debuff_valid": false, "has_description": false
    },
    {
      "id": "KB_StrongMagicImmunity_B",
      "stat_type": "damage_received_percent", "stat_sub_type": "", "amount": 1.0,
      "rule_type": "attacking_monster_type", "is_false_rule": true,
      "rule_data": {"float": 0, "string": "kb_no_such_monster_type"},
      "remove_if_not_active": false, "is_clear_debuff_valid": false, "has_description": false
    }
  ]
}
```

依据：迂回表第 20、28、30、31（P736、P818、P822–823）、154、208 条。第 31 条给出加倍对照；第 208 条说明无判定时两种 Rule 均返回 `null`。符号与净值按两项加算推得，成对写法另有 Mod 配置佐证。测试构建未注明。`skill` 判定残留、清除和分段真伤见[专题 72](72-skill-rule时效与全场范围.md)。

**与负量抵消的区别**：弱魔免按上述技能 Rule 做硬减伤；负量 DOT 的正负相抵、元素护盾按同类 DOT 的合计量处理。两类方案均可用，但失效条件不同：前者要考虑 Rule 的生效窗口和残留，后者要防止负量被转移或偷取。见[负量 DOT 的抵消与善后](66-负数DOT与不可治愈边界.md)。

知识库编写者此前记录过旧版本/早期观察：怪物侧硬减伤低于 `-100%` 时可能使生命值上升。知识库编写者于 2026-10-08 更正：在未知的某次更新之后，怪物侧现已与英雄侧表现一致，硬减伤低于 `-100%` 时只会把伤害压为 `0`，不会导致生命值上升；当前也不应再按“超量回血”或该路径触发向上生命反馈处理。更新发生的具体版本和时间未知。

以上为当前版本观察与历史边界的并列记录；不同版本、死门源和 ActorDot 组合的完整边界仍未全部确认。
