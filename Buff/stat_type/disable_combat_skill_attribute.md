# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

disable_combat_skill_attribute
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 必填技能效果类别，不填技能 ID。须填写下列候选之一。
# 固定值 / 参数候选
- `heal`：治疗
- `buff`：增益
- `debuff`：减益
- `bleed`：流血
- `poison`：腐蚀
- `stun`：眩晕
- `tag`：标记
- `stress`：加压（减压不触发）
- `move`：位移
- `guard`：守护
- `daze`：迷乱
# 语义
- 按技能所含效果类别禁用匹配技能。同类禁用的有效 `amount` 之和大于 0 才生效；等于或小于 0 不禁用。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`33`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 结构表限定使用通用型 Rule，不用只在施术或受术瞬间成立的 Rule。
# 引擎行为（重要）
- 例如治疗禁用 +7 和 −10 合为 −3，不禁用，即使图标仍在。`disease` 已从候选排除。对容器 Boss 限制技能前核对 AI 的可用分支。
- 要按技能 ID 禁用，改用 `disable_combat_skill`。它按同一技能 ID 而非同一效果类别求和，同样是合计大于 0 才禁用。见专题 96。
- 以扎营源禁用技能可跨过再次扎营，不能仅靠换来源实现扎营时重置冷却。见专题 15、49。
- 禁用式冷却采用 `after_round` 时，若禁用 Buff 跨战保留且未被其他机制提前移除，可实现脱战不消耗冷却，重新进入战斗后按整轮继续扣减。此处仅说明基于禁用 Buff 的冷却用途，不推广到怪物 AI 自带冷却，也不提供完整实现。证据：迂回表第35条 P911/X1066，知识库编写者于2026-11-03确认。
- 知识库编写者明确补充（2026-09-24）：在绝大多数情况下，不应设计或使用 `stat_sub_type` 为 `buff` 或 `debuff` 的禁用增益技能/禁用减益技能，因为这极易误伤自定义文本。只有确有必要且已检查自定义文本影响范围时才考虑例外；该警告只针对 `buff`/`debuff` 两个副类型，不推广到其他禁用技能属性。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `shared/buffs/non_exported.buffs.json:5`，`disable_heal`，只摘录属性字段。

```json
{"stat_type":"disable_combat_skill_attribute","stat_sub_type":"heal","amount":1.0}
```
# 来源与可信度
- 整合版 Buff Types!A69:E80。专题 35、83、96；迂回表第 35、200 条。
