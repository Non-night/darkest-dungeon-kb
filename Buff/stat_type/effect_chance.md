# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

effect_chance
# 分类
Buff `stat_type`；2026-11-05 新增
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 必填完整 Effect 名，不是技能 ID。
# 固定值 / 参数候选
- 按上面的用途填写副类型。
# 语义
- 改变指定 Effect 的概率，与对应状态施加率叠加；不保证该调用本身读取概率。
## 存档数字 ID 与 amount 默认分类
- 新版说明未列出该主类的存档数字 ID 和默认增减益分类。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- Win64 Build 28385 英雄自用实测，`actor_base_class` 能匹配本人职业。`target` 与 `performer` 均指本人时，共测项目结果相同；不是所有目标 Rule 都能查英雄。DR287 的职业条件 `stun_chance` 没压住自晕，是另一概率属性，不能拿来否定此处的自身目标对照。见[13 类目标 Rule 正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
- 2026-11-05 更新（Build 28385）新增。知识库编写者 2026-11-06 记录 act_out 引出的 Effect 不读 effect_chance。第 251 条测的是状态施加率，非本项；除 attack_friendly 外另七种回合开始行为是否读状态施加率待测。
- 知识库编写者2026-11-05补充：守护及清除守护通常同时无视自身.chance与effect_chance；对该Effect声明.force_resist_type后，可用指定类型对应施加率及effect_chance控制是否生效。
- 社区测试反馈（暂行，非绝对结论）：九封2026-11-17报告，使用当前技能ID作为skill Rule条件的effect_chance Buff，其指定Effect概率修饰在所述测试中未生效；正向增加及负向抑制均有失效反馈。A为queue false，B为queue true，新增测试为AWR；不是A/B/C各在三个时序的九种组合全测。C未写特定技能限制时修饰生效，其Rule具体写法及时序未提供。仅报告effect_chance与skill Rule的组合表现，不判定skill Rule整体、其他施加率属性或Buff实体失效；其他Rule暂未发现问题不等于全部验证通过。详见Mechanics/72-skill-rule时效与全场范围.md。
- 已确认：英雄身上的effect_chance不能修饰饰品Trigger引出的、目标为this_trinket的Effect的.chance。来源为YuriRoseHime2026-11-17社区测试反馈，知识库编写者同日明确确认。仅限该持有者／调用方／目标组合，不推广到所有饰品Trigger、other_trinket或常规单位目标，也不表示Effect自身.chance无效；不与技能／饰品静态附魔中饰品目标不生效的独立测试混同。详见Mechanics/48-饰品AdditionalEffects触发与顺序.md。
- Win64 Build 28385 中，单写燃烧、恐惧、愈合仍受施术者当前生效且同名的 effect_chance 正负修正。普通 DOT 判定使用包含等号的比较。详见 Mechanics/19-Effect性质不够确定.md。
- 社区补充测试反馈（暂行，非绝对结论）：YuriRoseHime于2026-11-17 13:21:52报告，即使effect_chance来自静态Buff，也不能修饰目标为this_trinket的Effect的.chance。未提供该静态Buff的具体载体、完整代码及调用参数；不能据此推广至other_trinket、所有Effect目标或静态Buff整体失效。此前英雄持有effect_chance、饰品Trigger调用this_trinket的已确认记录保留原有证据状态；本次新增范围单独暂行记录。
- 知识库编写者2026-11-05补充：effect_chance配合actor_base_class Rule及对群Effect，可按每个最终目标筛选生效对象，模拟Spawn定向；生命反馈二段式中仅为定向存在的二号机可省去，仅为定向存在的单台size0大概率也可替换。目标已确定为自己时可省去定向和职业筛选，直接限制最终Effect。须核对概率门、其他抗性及原载体是否有额外职责。详见Mechanics/07-spawn定向.md。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"effect_chance","stat_sub_type":"<Effect ID>","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A151:E151。专题 03、07、19、96。 专题 06、第 251 条与 2026-11-06 补充。D251。迂回表第 79 条与 2026-12-22 自用对照的适用边界：专题 78 的自用技能对照。
