# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

attacking_monster_type
# 分类
防御型（受术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填攻击者的怪物类型，不是名字或职业 ID。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": "man"}`（示例，不是枚举）。
# 语义
- 英雄被指定类型怪物攻击时，判定攻击者的 `monster_type`，用来修饰抗性、闪避、防御、所受伤害等受击属性。没有怪物攻击判定时为 null，取反也不激活；怪物持有者不可用。与 `always` 硬减成对可做强魔免，见专题 71。与受击／闪避附魔组合另有未触发报告，见专题 96。
# 作用范围
- 防御型（受术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:19786`，`TB_BLEEDRESIST_D_1_MAN`，只摘录Rule字段。

```json
{"rule_type":"attacking_monster_type","is_false_rule":false,"rule_data":{"float":0,"string":"man"}}
```

# 来源与可信度
- 整合版 Buff Rules!B55:F55。迂回表第 20、28、154、208 条；专题 71、96。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`45`（打标存档第 845、847 行，游戏 Build 未核实）。
