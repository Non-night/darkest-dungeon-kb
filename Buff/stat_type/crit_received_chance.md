# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

crit_received_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正持有者被暴击的概率；和攻击方暴击项加算，最后限制为 0%～100%。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`45`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 目标的 `crit_received_chance` 会加入攻击者针对该目标的最终暴击率计算；正值提高被暴击概率，负值降低被暴击概率。
- 攻击者自身暴击率修正、目标所受暴击率修正及其他相关项采用加算；所有修正汇总后，实际生效概率才截断在 0% 至 100%。
- 中间合计值允许超出上下限并保留抵消意义。例如合计暴击率先达到 110%，再受到 -10% 修正，最终为 100%，不是先把 110% 截断为 100% 再降到 90%。
- 反击是特殊的攻击技能，暴击与伤害等常规战斗数值沿用攻击技能结算，因此 `crit_received_chance` 同样参与反击的暴击判定。反击是否触发普通攻击类饰品 Trigger 或具有普通技能 AWR 层，必须按各机制的特殊规则另行判断。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:577`，`MAA_Bellow_CritReceived_1`，只摘录属性字段。

```json
{"stat_type":"crit_received_chance","stat_sub_type":"","amount":0.05}
```
# 来源与可信度
- 整合版 Buff Types!A86:E86。专题 32。
