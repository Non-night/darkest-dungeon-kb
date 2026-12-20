# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

stress_dmg_received_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 可限定压力来源；空串不限源。`unkown` 是结构表原拼法。副类型可为 `""`，非空时在下列候选中选择。
# 固定值 / 参数候选
- `hunger`
- `death_blow`
- `hero_crit`
- `hero_killing_blow`
- `mode`
- `control`
- `unkown`
- `town_idle`
- `quest_fail`
- `pass`
- `camping_relieve_stress`
- `camping_eat`
- `tile`
- `retreat`
- `effect`
- `capture`
- `monster_crit`
# 语义
- 按比例修正持有者受到的压力伤害。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`30`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 它与施术英雄的 `stress_dmg_percent` 位于同一Buff乘区，所有修正先加算；原版最终系数受全局规则限制在 20% 至 300%，之后再乘环境乘区（1＋亮度额外压力修正＋等级差额外压力修正）。亮度与等级差互相加算，见机制52及全局规则第37行。
- 不要把该压力伤害乘区、全局上下限或亮度修正外推到压力治疗、惊恐 DOT 或未测试的调用链。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:34`，`mortal_weakness_stress`，只摘录属性字段。

```json
{"stat_type":"stress_dmg_received_percent","stat_sub_type":"","amount":1}
```
# 来源与可信度
- 整合版 Buff Types!A37:E40。专题 52、54；迂回表第 53、54 条。
