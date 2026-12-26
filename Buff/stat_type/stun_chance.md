# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

stun_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正持有者作为施术者的眩晕施加率。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`14`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 不等于延长眩晕；目标眩晕与迷乱同技能并存的时序问题见专题 19。 `.force_resist_type` 替换原判定类别，不是再过一次抗。
- 迂回表第 79 条自晕案例：对各单位施加以 `actor_base_class` 筛选指定英雄的极低眩晕施加率，队友和怪物不能晕该英雄，该英雄仍可自晕。历史 Build 未注明，DR287 未复测旧例的队友和怪物施晕。
- Win64 Build 28385 DR287：五条自晕路径，无条件 `amount: -40` 合计 0/10 自晕；同量 `actor_base_class` 匹配本人职业、取反、查十字军各 10/10。不要用这组职业条件当自晕开关，也不要把 `effect_chance` 能筛自身的对照套到这里。见[专题 78](../../Mechanics/78-actor_base_class目标判定.md#自晕对照effect_chance-与-stun_chance)。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:4073`，`STUNSKILL10`，只摘录属性字段。

```json
{"stat_type":"stun_chance","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A55:E55。专题 03、19、95；迂回表第 79 条；Win64 Build 28385 自晕实测 DR287；对读专题 78 自用技能对照。
