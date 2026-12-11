# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

resolve_xp_bonus_percent
# 分类
Buff `stat_type`
# 参数类型
固定字符串；配套 `amount` 为数值，`stat_sub_type` 为字符串。
# 参数约束
- 该类型没有副类型；JSON 中字段仍必须存在，并写为空字符串 `""`。
- 只能使用通用型（条件型）rule；不能在战斗过程中瞬时生效。
# 固定值 / 参数候选
- 无固定副类型候选。
# 语义
- 修正 Buff 持有者在正常成功完成任务时获得的历练值（百分比）。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`18`。
- `amount` 正值：增益；负值：减益；零值：减益。
- 这是默认增益/减益分类，不直接说明效果对游戏玩家有益或有害；Buff 型 DOT 的分类边界见[完整数字 ID 与 amount 分类表](../stat_type_amount_classification.md)。
# 作用范围
- `.buff_type resolve_xp_bonus_percent` 与 buffs.json 的 `"stat_type":"resolve_xp_bonus_percent"` 对应。
# 引擎行为（重要）
- 正常成功完成任务时会结算历练值奖励；任务失败、撤退等非正常完成结果不属于这里已确认的奖励条件。
- 多个同类 `resolve_xp_bonus_percent` Buff 的数值相互加算，再用于修正历练值奖励。例如 `amount: 0.1` 表示增加 10%。
- 不同任务或难度对应的基础历练值奖励，以及计算产生非整数历练值时的取整方式，目前尚未确认。
- 据知识库编写者补充，2026 年 11 月 5 日更新（Build 28385）后，低于 `-100%` 的 `resolve_xp_bonus_percent` 不再使任务结算扣减英雄已有历练值，也不再通过这条路径触发 0 级直接变为 6 级的负溢出。旧版曾记录这类修正可能导致降级，或发生 0 级变 6 级的负溢出。
# 常见错误
- 百分比型 amount 忘记使用小数（例如 30% 常写作 `0.3`）。
- 固定加减与倍率乘除顺序不同，极端负值可能出现反向增长等异常结果。
- `stat_sub_type` 缺失、误拼或错误地填写了不属于该主类型的值。
# 代码案例
```json
{"stat_type":"resolve_xp_bonus_percent","stat_sub_type":"","amount":0.1}
```

# 来源与可信度
- 当前知识库的结构化字段表：主类型及主副类型关系。
- `Sources/buff_stat_type_amount_classification.tsv`：存档主类型数字 ID 与 amount 正、负、零的默认增益/减益分类；Buff 型 DOT 不归入这两类。
- 主术语表 `Buff Types`：社区语义、运算与边界备注。
