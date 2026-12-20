# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.riposte_on_miss_chance_add
# 分类
反击
# 参数类型
一个概率修正值
# 参数约束
- 与能生成反击 Buff 的写法配套，也可配 `.combat_stat_buff 1`。英雄对应的基础反击率为 0，单独乘算不能把 0 变成正值。
# 固定值 / 参数候选
- 一个概率修正值
# 语义
- `.combat_stat_buff` 系简写字段，对 `riposte_on_miss_chance` 施加固定量／加法修正。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 英雄默认 `riposte_on_miss_chance = 0`。本字段可写在 `.combat_stat_buff 1` 后并正常生效。
- 战斗属性简写：固定量增加闪避时反击概率；英雄基础值为 `0`。
# 常见错误
- 混用命中与闪避两条触发路径，或只用乘算提高原本为 0 的概率。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2101`
```darkest
effect: .name "brigand_barrel_spawn_riposte" .target "performer" .chance 100% .riposte 1 .riposte_on_hit_chance_add 100% .riposte_on_miss_chance_add 100% .duration -1 .on_hit true .on_miss false
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\duelist\effects\duelist.effects.darkest:11`
```darkest
effect: .name "duelist_riposte"  .target "performer" .curio_result_type "positive" .chance 100% .riposte 1 .riposte_on_hit_chance_add 100% .riposte_on_miss_chance_add 100% .duration 2  .on_hit true .on_miss true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:83`
```darkest
effect: .name "RevenantRiposteA"  .target "target" .chance 100% .riposte 1 .riposte_on_hit_chance_add 100% .riposte_on_miss_chance_add 100% .duration -1 .on_hit true .on_miss true .damage_low_multiply -40% .damage_high_multiply -40% .crit_chance_add 0%
```

# 来源与可信度
- 整合版 Effects!A90:D90
- Oni 校对版 Effects!A71
- 配置定位：`effects/base.effects.darkest:19`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
