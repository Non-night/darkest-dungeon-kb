# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_dot_burn_decay_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正燃烧层数在结算后的衰减速度。新版正值加快，整合表另记负值减慢。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`92`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 整合版 D111 给出负值方向，但未给现行公式、边界和死亡野火的取值规则；不沿用旧正值减慢公式。
- 默认行动结束后衰减一半，剩余向下取整；先结算燃烧，再扣减 round、after_turn 时长。正值加快见 B074–B075，负值减慢见整合版 Buff Types!D111。
- 默认增减益分类仍为历史表数据，不能从效果正负反推显示分类。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/runaway/shared/buffs/runaway.buffs.json:5`，`rw_burn_decay_debuff`，只摘录属性字段。

```json
{"stat_type":"hp_dot_burn_decay_percent","stat_sub_type":"","amount":0.5}
```
# 来源与可信度
- 整合版 Buff Types!A111:E131。专题 17、96；整合版 Buff Types!D111。
