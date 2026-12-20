# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

activity_side_effect_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 必填设施活动的附加结果。须填写下列候选之一。
# 固定值 / 参数候选
- `add_currency`：赢钱／获得货币
- `remove_currency`：输钱／失去货币
- `add_trinket`：获得饰品
- `remove_trinket`：丢失饰品
- `activity_lock`：在设施额外停留一周
- `apply_buff`：活动结束时获得 Buff
- `go_missing`：英雄失踪一周
# 语义
- 修正英雄参与城镇设施活动时某一附加结果发生的概率或权重，不直接修改奖励数量。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`32`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 活动的 `data.side_effects.results[]` 里必须已有对应 type；冥想没有 remove_currency，不能凭 Buff 添加。go_missing 不是固定一周。不同层次的 chance 与 Buff amount 要分开，不能把 amount: 0.2 当最终增加 20 个百分点。
- 旧文本载体带回城有黑屏或崩溃记录，两份来源对进程是否退出说法不同。不要用来挂文本，也不要把这条风险外推到原版正常副类型。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:8071`，`bad_gambler_gold`，只摘录属性字段。

```json
{"stat_type":"activity_side_effect_chance","stat_sub_type":"remove_currency","amount":3}
```
# 来源与可信度
- 整合版 Buff Types!A60:E66。专题 14、16。 迂回表第 198 条 P2948、第 263 条 P4936–4940。
