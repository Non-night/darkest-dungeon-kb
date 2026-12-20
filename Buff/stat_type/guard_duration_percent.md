# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

guard_duration_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正持有者施加的 Effect 型守护的持续时间。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`78`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- `.guard 1` 配 `after_round` 时，默认 `bsrc_guard` 源的被守护 Buff 不按整轮扣减；不另行清除时等效持续整战。改成 `bsrc_vampire` 或 `bsrc_item` 源实测会逐轮扣减。其他非默认源都能扣减是推测。无论来源，守护在脱战时解除；官方描述固定写“回合”，不能据此判断计时类型。
- 单挂 `guarded` 不建立双方关系；建立守护前需清除已有关系，见专题 03、19。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:2052`，`TRINKET_com_hnd_huskfang_whistle_guard_duration_B1`，只摘录属性字段。

```json
{"stat_type":"guard_duration_percent","stat_sub_type":"","amount":0.66}
```
# 来源与可信度
- 整合版 Buff Types!A132:E133。迂回表第 292 条；专题 19、86。
