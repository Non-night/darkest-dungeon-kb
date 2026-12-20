# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.healstress
# 分类
扩展/专项字段
# 参数类型
一个减压量
# 参数约束
- 与固定生命治疗同行时按 `.healstress … .heal …` 的次序写，否则 `.heal` 可能不生效。
# 固定值 / 参数候选
- 一个减压量
# 语义
- 对最终目标减压。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- ActorDot 的技能来源治疗暴击与 AD 减压同时出现可导致卡回合。
- 迂回表第114条P1801/X2296、P1803/X2299、P1804/X2300、P1805/X2301、P1807/X2304记录：同一Effect定义行同时写压力治疗 `.healstress` 与固定值生命治疗 `.heal` 时，应先写 `.healstress`、后写 `.heal`；反向顺序会使 `.heal` 不生效。改用百分比治疗 `.heal_percent` 时不受此顺序限制。仅限同一Effect定义行，不推广到不同Effect、分行、queue/AWR或其他字段。知识库编写者于2026-11-04确认知识库尚无一般边界并要求补入。
# 常见错误
- 同一行先写 `.heal` 再写 `.healstress`，导致固定生命治疗不生效。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:487`
```darkest
effect: .name "human_stress_heal_party_1" .target "performer_group_other" .chance 100% .healstress 2 .on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:488`
```darkest
effect: .name "human_stress_heal_party_2" .target "performer_group_other" .chance 100% .healstress 2 .on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:489`
```darkest
effect: .name "human_stress_heal_party_3" .target "performer_group_other" .chance 100% .healstress 2 .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A51:D51
- Oni 校对版 Effects!A36
- 整合版 Effects!D51 与迂回表第 114、192 条。
- 配置定位：`effects/base.effects.darkest:344`。
- 相关专题：[27-治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)、[06-ActorDot](../../Mechanics/06-ActorDot.md)
