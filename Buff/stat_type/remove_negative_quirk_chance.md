# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

remove_negative_quirk_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 移除负面怪癖（红癖）的概率不受此属性影响。[高度可信] Win64 Build 28385：疗养院、奇物净化、扎营和出本结算都不读取它。只有英雄会累加，怪物不能用它作 `has_buff` 正值标记。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`20`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- [`has_buff`](../rule_type/has_buff.md) 的 `rule_data.string` 填 `"remove_negative_quirk_chance"`。未取反时，英雄当前合计值大于 0 才成立；怪物不累加此项。
- 这是合法的无副类型百分比属性，仍可显示「移除负面特质概率」。`.buff_type` 简写和 `.steal_buff_stat_type` 按主类型匹配仍可识别它。此类型未启用暴击时长倍率，允许扎营清除；实际清除还要看来源。
- 原版保留 [9 条未被引用的模板](../../Reference/vanilla_raid_tables.md#移除负面特质概率的原版模板)。例如 `SANITARIUMTREATMENTCHANCE10` 的 `amount: 0.1` 是模板数值，不会让治疗成功率提高 10 个百分点。
# 常见错误
- 把界面上的百分比当成治疗成功率，或把英雄侧能读到的正值标记照搬给怪物。完整定义仍须保留 `stat_sub_type: ""`。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:4775`，`SANITARIUMTREATMENTCHANCE10`，只摘录属性字段。

```json
{"stat_type":"remove_negative_quirk_chance","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A57:E57 仅作名称与旧猜测对照。Build 28385 的适用范围、版本依据和配置见专题 15。
