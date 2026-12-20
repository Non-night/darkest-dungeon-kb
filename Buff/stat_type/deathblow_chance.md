# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

deathblow_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正伤害发起者对死门英雄的致死率，而非提高受害者的死亡抗性。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`83`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- Build 28385 常规比较为：骰点 < 全局致死率＋发起者致死率修正－受害者有效死抗。反伤、流血与腐蚀不取发起者项；`.ignore_deathsdoor true`、死门心衰另判。
- `.force_resist_type death_blow` 另按前置过抗计算，取实际施术者的 `deathblow_chance`。读取时有效施加率每增 10 个百分点，量程内的等效读值减 10 个百分点。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"deathblow_chance","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A146:E146。专题 63；迂回表第 16 条。 专题 03：对应施加率干扰、原值、加减与转化用途。
