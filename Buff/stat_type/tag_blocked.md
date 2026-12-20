# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

tag_blocked
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 阻止 Effect 型标记，正值生效，零值不生效；不阻止 Buff 型标记。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`41`。
- `amount` 正值：增益；负值：减益；零值：减益。
- 默认分类按无夜实测表；2026-09-20 的口述差异见专题 15。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 对照样本的 96 个扎营源旧实例（amount 0）在再次扎营后消失。是否有实例与能否阻止标记是两个问题。见专题 15、49。
- `tag_block` 是 Pop 类型名；此 Buff 的 stat_type 为 `tag_blocked`。零值按实测表归减益，但不阻止标记；不能从图标推断驱散行为。
- 知识库编写者2026-11-06明确补充：对Effect型标记声明强制过减益抗性，可使其像Buff型标记一样经过减益施加率与减益抗性判定，同时仍受‘无法被标记’干涉；Buff型标记则不受‘无法被标记’干涉。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/702540_shieldbreaker/shared/buffs/shieldbreaker.buffs.json:18`，`sb_camping_prevent_mark`，只摘录属性字段。

```json
{"stat_type":"tag_blocked","stat_sub_type":"","amount":1}
```
# 来源与可信度
- 整合版 Buff Types!A82:E83。专题 03。
