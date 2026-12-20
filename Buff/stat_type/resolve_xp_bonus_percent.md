# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

resolve_xp_bonus_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正英雄正常完成任务的历练值。原版按基础奖励 ×（1＋加成合计）向上取整；Build 28385 后低于 −100% 不会倒扣。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`18`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 结构表限定使用通用型 Rule，不用只在施术或受术瞬间成立的 Rule。
# 引擎行为（重要）
- 正常成功完成任务时会结算历练值奖励；任务失败、撤退等非正常完成结果不属于这里已确认的奖励条件。
- 多个同类 `resolve_xp_bonus_percent` Buff 的数值相互加算，再用于修正历练值奖励。例如 `amount: 0.1` 表示增加 10%。
- 随机本按 `resolve_xp_table` 查表，固定本读取任务定义的 `resolve_xp`。先合并修正，再对乘积向上取整；不是逐项向上取整。见[原版速查](../../Reference/vanilla_raid_tables.md)与专题 101。
- 据知识库编写者补充，2026 年 11 月 5 日更新（Build 28385）后，低于 `-100%` 的 `resolve_xp_bonus_percent` 不再使任务结算扣减英雄已有历练值，也不再通过这条路径触发 0 级直接变为 6 级的负溢出。旧版曾记录这类修正可能导致降级，或发生 0 级变 6 级的负溢出。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:3007`，`RESOLVEXPBONUS10`，只摘录属性字段。

```json
{"stat_type":"resolve_xp_bonus_percent","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A59:E59。专题 14、101；清丽静《地牢大学习》图 63–69，原版奖励见 Reference/vanilla_raid_tables.md。
