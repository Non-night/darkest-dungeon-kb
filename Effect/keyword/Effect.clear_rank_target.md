# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.clear_rank_target
# 分类
扩展/专项字段
# 参数类型
一个站位表达式；检查当前目标时仅一个站位数字
# 参数约束
- 参数为一个站位表达式；常规单位最多有一号位至四号位，站位以数字表示。例如 `1` 表示一号位，`12` 表示由一号位和二号位组成的站位范围，`1234` 可表示一至四号位。
- 通用站位表达式可见 `~12`、`?12`、`@12` 等形式，但不同字段支持的前缀并不完全相同。
- 清记号时，资料记载 `.clear_rank_target` 接受 `@` 与 `~`，不接受 `?`。当前目标筛选只用单一站位。
# 固定值 / 参数候选
- 一个站位表达式；检查当前目标时仅一个站位数字
# 语义
- 清怪物 AI 的站位记号时，原版先知与头狼用 `.clear_rank_target 1234`。
- 配合 `.target target_enemy_rank` 时，只用一个站位数字检查当前目标，例如 `.clear_rank_target 2` 只在当前目标位于二号位时生效，不改选二号位。
# 作用范围
- 多位范围与前缀只讨论清除记号。目标站位筛选还可用于英雄，不套用清记号的范围写法。
# 引擎行为（重要）
- 配 `.target target_enemy_rank` 时只填单个站位，检测已选中的目标。怪物侧清记号的原版实例则写 `1234`。
- 在 `*.info.darkest` 的技能定义中，`12` 表示一号位或二号位构成的可选范围，`1234` 同理表示一至四号位构成的可选范围；`@12` 表示友方一号位或二号位构成的可选范围。它们本身都不是 AOE。
- `~12` 表示同时选择一号位和二号位；`?12` 表示从一号位和二号位中随机选择一个。
- 当前尚不确定 `12` 与 `@12` 在 `.clear_rank_target` 中是否完全沿用 `*.info.darkest` 的非 AOE、可选范围语义。
- 参数是站位表达式；`12`、`@12` 在 info 技能中表示可选范围而不是 AOE，但该语义是否完整适用于本字段尚未确认。
- 当前资料记载本字段接受 `@` 与 `~`，不接受 `?`。
# 常见错误
- 看到 `12` 或 `@12` 就直接把它解释为同时作用于一、二号位。
- 未区分字段上下文，直接把 `*.info.darkest` 的技能站位语义完整套用到 `.clear_rank_target`。
- 在 `.clear_rank_target` 中使用当前资料记载为不接受的 `?` 前缀。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2083`
```darkest
effect: .name "Clear Enemy Rank Target" .target "performer" .chance 100% .clear_rank_target 1234 .on_hit true .on_miss true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:98`
```darkest
effect: .name "RW Backdraft Cure Burn" .target "target_enemy_rank" .clear_rank_target 1 .chance 100% .cure_burn 1 .on_hit true .on_miss true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2085`
```darkest
effect: .name "Clear Target Enemy Rank Target" .target "target" .chance 100% .clear_rank_target 1234 .on_hit true .on_miss true
```

# 来源与可信度
- 整合版 Effects!A168:D168
- Oni 校对版 Effects!A149
- 专题 20 先知、头狼的清除记号实例与专题 91 当前目标站位测试。
- 原版 Effect：`DarkestDungeon\effects\base.effects.darkest:2083-2085`。
- 站位表达式及 `.clear_rank_target` 的上下文边界来自知识库编写者补充说明与现有社区术语表。
- 配置定位：`effects/base.effects.darkest:2083`。
- 相关专题：[20-站位参数表达式](../../Mechanics/20-站位参数表达式.md)、[91-target_enemy_rank站位检测语义](../../Mechanics/91-target_enemy_rank站位检测语义.md)、[94-怪物 AI 机制与原版配置对照](../../Mechanics/94-怪物AI原表全量记录与补充说明.md)、[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)
