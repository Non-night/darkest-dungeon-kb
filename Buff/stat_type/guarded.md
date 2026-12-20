# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

guarded
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 守护状态主类。单挂 `guarded` Buff 不能建立守护者和被守护者的关系。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`27`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 要建立关系用 `.guard` 或模式定向守护；先清理守护／被守护关系。
- Win64 Build 28385 实测（G1）：`has_buff` 填 `"guarded"` 检不出 `.guard 1` 建立的被守护状态。这里并未测试 `has_buff` 能否检出手写的 `stat_type: guarded` Buff。见[守护状态探测](../../Mechanics/19-Effect性质不够确定.md#用-has_buff-探测被守护状态)。
# 常见错误
- 以下只标识主类，不能用于代替真正的守护。
# 代码案例
只示意主副类型；完整定义还须填写数值 `amount`、Rule 等字段。

```json
{"stat_type":"guarded","stat_sub_type":""}
```
# 来源与可信度
- 整合版 Buff Types!A88:E92。专题 19、86；整合版 Buff Types!C90。 知识库编写者 2026-12-20 实机测试（Win64 Build 28385），见 `guard_tests_20261220` G1。
