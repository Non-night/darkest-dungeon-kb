# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_heal_dot_duration_received_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 按比例修正持有者受到的愈合持续时间。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`70`。
- `amount` 正值：增益；负值：减益（CSV 与整合表补充）；零值：减益。
- 原 TSV 的负值栏留空；无夜 CSV 和六版整合表 D71 均为减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 同种时长修正影响 Effect 和 Buff 两型。按施加时状态确定，不追溯已挂上的 DOT；最终时长为负不能施加，为 0 时非燃烧 DOT 仍触发一次。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/runaway/shared/buffs/runaway.buffs.json:387`，`TRINKET_RW_RESCUERS_RUCKSACK_RESTORATION`，只摘录属性字段。

```json
{"stat_type":"hp_heal_dot_duration_received_percent","stat_sub_type":"","amount":-0.5}
```
# 来源与可信度
- 整合版 Buff Types!A111:E131。专题 17、66；整合版 Buff Types!D111 后段及本行。
