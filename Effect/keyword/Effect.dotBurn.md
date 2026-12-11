# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dotBurn
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 参数为单个整数，表示施加的燃烧 DOT 数量。
# 固定值 / 参数候选
- 无固定候选表；按下方参数说明填写。
# 语义
- `.dotBurn <amount>`：给目标施加指定数量的 Effect 型燃烧。
# 作用范围
- Effect 定义行；实际作用对象由调用方目标与 `.target` 等字段共同决定。
- 可能被技能、饰品触发器、ActorDot、spawn、hp_reaction、奇物等系统引用。
# 引擎行为（重要）
- 原版确认：游戏本体或官方 DLC 的 effect 定义直接使用该字段。
- 写有有效 DOT 的 Effect 通常同时写 `.can_apply_on_death true`；漏写会产生红字报错。
- 迂回表第113条P1745、P1754–P1755、P1764–P1765、P1770、P1783–P1792、P1794–P1798/X2211–X2291记录：同一逻辑Effect定义行同时声明 `.dotPoison`、`.dotBleed`、`.dotStress`、`.dotShuffle`、`.dotHpHeal` 中多个字段时，仅优先级最高的一种Effect型DOT生效，书写顺序不改变结果；优先级为腐蚀 > 流血 > 恐惧 > 延迟扰乱 > 愈合。Buff型DOT仍按其Buff定义处理；通过 `.buff_ids` 引用多个Buff时，可按既有多参数分行规则拆分。标记与潜行不受此限制；Win64 Build 28385 的 DOT 生成优先级在流血与恐惧之间包含燃烧；DOT 生成与施加率／抗性分类的优先级应分别判断。当前用户于2026-11-04确认按此边界补入；本轮未新增游戏测试。详见 Mechanics/66-负数DOT与不可治愈边界.md。
- 详见：[Mechanics/40-Effect防红字配套字段.md](../../Mechanics/40-Effect防红字配套字段.md)
- 纯燃烧没有默认目标燃烧抗性。Win64 Build 28385 中，同名 effect_chance 仍修正其施加概率，常规掷骰失败无抵抗跳字。
- 成功施加正层数时在施加瞬间与首个已有正层燃烧合并。历史存档观察为 8 + 7 合并为 15。此结论限 Effect 施加路径。
- 新建 Effect 型燃烧的初始持续值为 9999，Effect 的 .duration 不参与。与历史 duration 10000 的关系待核。
- 暴击先将基础层数乘 1.5 向上取整，其后乘以 1 加两侧层数修正之和，最终层数再取整。
- 持有者行动结束后结算，默认剩余层数减半并向下取整。死亡时随机向一侧相邻目标蔓延一半层数并向下取整，是否受燃烧衰减速率 Buff 影响尚未确认。
- 概率后缀见 .dot_irresistible，时长、合并及偷取边界见 Mechanics/17-Buff持续时间类型与实际清除.md。
# 常见错误
- 把字段已收录或格式看似正确误当成“引擎行为已验证”。
- 忽略调用方目标、queue、apply_once、死亡/回合外时序等上下文。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:368`
```darkest
effect: .name "RW Sunstone Searing Self Burn" .target "performer" .chance 100% .dotBurn 2 .dot_irresistible true .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:5`
```darkest
effect: .name "RW Burn 2" .target "target" .curio_result_type "negative" .chance 100% .dotBurn 2 .dot_irresistible true .on_hit true .on_miss false .can_apply_on_death true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:566`
```darkest
effect: .name "When hit Self Burn"  .target "performer" .curio_result_type "negative" .chance 100% .dotBurn 1 .dot_irresistible true .on_hit true .on_miss false .apply_once true
```

# 来源与可信度
- 案例优先级：已找到游戏本体/官方 DLC 实例，因此未混入任何 Mod 案例。
- Fire’s Edge Modding Features 无夜译注表。
- 知识库编写者历史实测。
- 适用版本：Win64 Build 28385，针对性实机复测待补。
- 可信度原则：本词条已有原版配置直接实例，可确认字段存在及示例写法；已收录的明确行为结论可直接作为创作依据，不要求重复测试。未确认或未知边界仍应避免依赖，必要时再针对性验证。
