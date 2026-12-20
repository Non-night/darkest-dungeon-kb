# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

torch_decrease_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 按比例修正 Effect 的 `.torch_decrease` 减亮量。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`71`。
- `amount` 正值：增益；负值：减益；零值：减益。
- 默认分类按无夜实测表；2026-09-20 的口述差异见专题 15。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 整合表例：+0.25 时基础减亮量 × 0.75，结果向上取整。与增亮修正的符号不同。原表还警告极端负倍率可能反而加满亮度，版本与边界未注明。
- 默认分类按实测表，2026-09-20 的口述差异见专题 15。force_positive: true 可强制进入增益显示；bsrc_never_again（余生不回源）下同类 Buff 自动合并正负数值。该补充仅涉及显示分类，不修改数值计算、Rule 或生命周期。详见 Mechanics/15-Buff源与真驱散.md。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"torch_decrease_percent","stat_sub_type":"","amount":0.25}
```
# 来源与可信度
- 整合版 Buff Types!A99:E101。整合版 Buff Types!C100、D99、C101。
