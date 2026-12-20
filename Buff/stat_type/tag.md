# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

tag
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- Buff 型标记。负值也能形成标记；不能当成抵消或移除标记。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`1`。
- `amount` 正值：增益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 异侧按减益判定，不受 `tag_blocked` 阻止；Effect 型标记另判。
- 知识库编写者明确补充（2026-09-24）：不要把自定义文本（`description_tooltip_id`）挂载在 Buff 型 `tag`（`stat_type: tag`）上；这会使 Buff 栏强制渲染标记图标和内容。常驻驱散 Buff 等不需要标记出现的场合也不要使用 Buff 型 `tag`，即使 `amount` 为 0 也不能用来规避。凡是不需要标记出现的场合，都不要使用 Buff 型标记。
- 知识库编写者2026-11-06明确补充：对Effect型标记声明强制过减益抗性，可使其像Buff型标记一样经过减益施加率与减益抗性判定，同时仍受‘无法被标记’干涉；Buff型标记则不受‘无法被标记’干涉。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"tag","stat_sub_type":"","amount":1}
```
# 来源与可信度
- 整合版 Buff Types!A88:E92。专题 03、15。
