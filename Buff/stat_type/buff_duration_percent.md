# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

buff_duration_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正持有者作为施术者新施加的 Buff 时长。先读基础值 D，再算 D ×（1＋同类修正合计）并取整。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`86`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 2026-11-27 常规技能普通 Buff 实测：先读基础时长 D，按 D × (1 + Σ amount) 算出时长，再就近取整。正值恰好半单位向上，实测 2.5 → 3。同类 amount 加算。
- 常规技能的简写 Effect .duration 对已测正小数先截断，完整 Buff JSON 的 duration 对已测带小数点写法回退到默认 3。两者在本测试中省略或取到基础 0 均按默认 3。
- 乘算取整后的 0 可以施加，after_turn 在本次个人回合结束时移除。结果 -1 表示无限计时。一般 skill 源 Buff 扎营时清除，此例显示持续至扎营，实际清除取决于 Buff 源和特殊类型的规则。其他负整数与负半数边界待测。
- 迂回表第 268 条 P5018/X6532 实测：作为修正属性本身，buff_duration_percent 在 bsrc_campingskill 源下可跨过再次扎营。受修正的新 Buff 按其自身规则清除。详见 [扎营清除例外](../../Mechanics/15-Buff源与真驱散.md#扎营有自动清除例外的-buff-类型)。
- 旧术语表关于低于 100% 即永久的概括已被普通 Buff 实测修正。社区反馈反击、守护、标记也受影响，可暂按同一公式估算，具体计算规则仍待实测。DOT 是否受影响仍待确认。详见 [持续时间专题](../../Mechanics/17-Buff持续时间类型与实际清除.md)。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"buff_duration_percent","stat_sub_type":"","amount":0.25}
```
# 来源与可信度
- 整合版 Buff Types!A149:E149。专题 17。
