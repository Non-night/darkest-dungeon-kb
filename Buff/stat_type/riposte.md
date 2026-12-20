# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

riposte
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 要附带效果时填 Effect ID。此处不是反击技能 ID。
# 固定值 / 参数候选
- 按上面的用途填写副类型。
# 语义
- 反击第一要素，即主类型为 `riposte` 的 Buff。反击时调用其副类型指定的 Effect。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`26`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 受击和闪避时的反击概率另写，这两项合称第二、第三要素，没有固定的对应顺序。开启反击可不带第一要素。
- 不同 ID 的附加效果可共存，同 ID 去重；第一要素即使不在反击源也会脱战清除。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"riposte","stat_sub_type":"<Effect ID>","amount":1}
```
# 来源与可信度
- 整合版 2026.12.14 Buff Types!A87:E87、Effects!C89。专题 14、32；迂回表第 108、109、175 条及第 305 条 P6016/X7887。三要素称呼由知识库编写者确认。
