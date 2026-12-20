# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

heal_crit_chance_multiply
# 分类
Buff `stat_type`；2026-11-05 新增
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 按倍率修改施术者治疗暴击率，不等同于普通攻击暴击率。
## 存档数字 ID 与 amount 默认分类
- 新版说明未列出该主类的存档数字 ID 和默认增减益分类。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 治疗源给出基础暴击率；`.can_crit_heal false` 则禁止该逻辑 Effect 的直接治疗暴击。AD 中注意治疗暴击与另一条 AD 减压同时触发的卡死，见[专题 27](../../Mechanics/27-治疗源与真吸血.md#ad-治疗暴击与减压同时发生的回合卡死)。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
只示意主副类型；完整定义还须填写数值 `amount`、Rule 等字段。

```json
{"stat_type":"heal_crit_chance_multiply","stat_sub_type":""}
```
# 来源与可信度
- 整合版 Buff Types!A154:E155。专题 27、32、96。
