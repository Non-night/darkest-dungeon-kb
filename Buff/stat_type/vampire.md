# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

vampire
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 历史字段。整合表将其标作疑似猩红诅咒相关且已弃用，没有可据以施加诅咒的完整写法。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`31`。
- `amount` 正值：增益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 默认增减益分类与实际效果分开判断；`force_positive` 等显示设置不改变这里的参数含义。
# 常见错误
- 不要把历史字段存在视为其功能仍可用。
# 代码案例
只示意主副类型；完整定义还须填写数值 `amount`、Rule 等字段。

```json
{"stat_type":"vampire","stat_sub_type":""}
```
# 来源与可信度
- 整合版 Buff Types!A88:E92。整合版 Buff Types!C91。
