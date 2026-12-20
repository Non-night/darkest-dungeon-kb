# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

wildfire_apply_adjacent_targets
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 队中任一英雄持有时，死亡野火改为向两个相邻目标传播，不看燃烧施加者。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`91`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 原版煤石 Buff 的 amount 为 0。不要按通用正值开关规则改写。
- 无该 Buff 时，燃烧持有者死亡触发 Wildfire 时，左侧或右侧相邻目标随机一个获得死亡单位一半的燃烧层数，向下取整。
- 当任一英雄持有该 Buff 时，Wildfire 的传播目标机制改变为向相邻目标传播，现有记录将其描述为两个相邻目标；该 Buff 与燃烧施加者无关。
- 传播层数是否受 `hp_dot_burn_decay_percent` 等燃烧衰减速率 Buff 影响，尚未确认。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/runaway/shared/buffs/runaway.buffs.json:373`，`TRINKET_RW_INFERNAL_COALSTONE_WILDFIRE`，只摘录属性字段。

```json
{"stat_type":"wildfire_apply_adjacent_targets","stat_sub_type":"","amount":0}
```
# 来源与可信度
- 整合版 Buff Types!A140:E140。专题 17、48。
