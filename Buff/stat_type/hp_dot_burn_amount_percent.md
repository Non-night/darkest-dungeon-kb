# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_dot_burn_amount_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 按比例修正持有者施加的燃烧量。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`89`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 同种量修正只影响新施加的 Effect 型，不追溯已有 DOT，不修饰 Buff 型的量。量可以为负；正值四舍五入，负半整数的取整未定。
- 再次扎营后的存档对照中，14 个旧实例全部保留，另加 14 个新实例。见专题 15、49。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/runaway/shared/buffs/runaway.buffs.json:98`，`rw_burn_amount_stealthed`，只摘录属性字段。

```json
{"stat_type":"hp_dot_burn_amount_percent","stat_sub_type":"","amount":0.5}
```
# 来源与可信度
- 整合版 Buff Types!A111:E131。专题 17、66；整合版 Buff Types!D111 后段及本行。
