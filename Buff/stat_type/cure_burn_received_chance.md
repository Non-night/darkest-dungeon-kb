# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

cure_burn_received_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 持有者作为被治疗者，修正自身燃烧被治愈的概率。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`94`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 治愈燃烧不判定抗性；不要把治愈概率和燃烧施加率混用。
- 当前扫描的官方 DLC Buff JSON 未找到直接实例。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"cure_burn_received_chance","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A134:E139。专题 19、66。
