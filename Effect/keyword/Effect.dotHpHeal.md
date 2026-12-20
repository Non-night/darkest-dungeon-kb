# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dotHpHeal
# 分类
扩展/专项字段
# 参数类型
一个数值
# 参数约束
- 用 `.duration` 指定时长。愈合在流血和腐蚀前结算。实际回复至少 1 点生命时，英雄不会死于紧接的这次流血、腐蚀结算。
# 固定值 / 参数候选
- 一个数值
# 语义
- 给最终目标施加 Effect 型愈合，数值为每次结算的量。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 同一逻辑行有多个 DOT 时至多生成一种。需要同时施加多种时，拆成不同 Effect。
- 知识库编写者于2026-10-26明确确认：愈合的结算早于流血、腐蚀；只要该次愈合实际恢复至少1点生命，英雄就不会死于随后这次流血、腐蚀结算。这里指实际恢复量，不是仅有愈合图标或配置值；不代表不会再次进入死亡之门，不表示免疫其他伤害，也不保证愈合失效、实际治疗为0或后续其他时点仍不死亡。知识库编写者于 2026-11-30 补充，基础 1 点愈合在合计受疗高于 −100% 且固定值减疗等未使实际治疗归零时，仍向上取整到至少 1 点。同一英雄在同一次回合开始结算中的流血和腐蚀伤害合并为一次扣血。若英雄结算伤害时已在死门，且硬减伤后仍受到正伤害，只做一次死亡抗性判定。若本次愈合先将英雄抬到正血量，合并伤害最多使其重新进入死门，本次不会进行死亡抗性判定。不扩展到燃烧、怪物或其他未经本次确认的调用链。依据：知识库编写者确认。
- Win64 Build 28385 版本核对：单写此 DOT 时，常规判定无默认抗性项，仍受同名 effect_chance 修正。常规 DOT 掷骰失败没有抵抗跳字。强制过抗失败的跳字单独处理。详见 Mechanics/19-Effect性质不够确定.md。
- 写有有效 DOT 的 Effect 通常同时写 `.can_apply_on_death true`；漏写会产生红字报错。
- Win64 Build 28385 核验：同一逻辑 Effect 行的多个 DOT 字段至多生成一种，优先级为腐蚀 > 流血 > 燃烧 > 恐惧 > 延迟扰乱 > 愈合，与书写顺序无关。常规抗性及分类施加率另按非零的 `.dotPoison > .dotBleed > .dotShuffle` 查找。迂回表第113条（P1745、P1754–P1755、P1764–P1765、P1770、P1783–P1792、P1794–P1798/X2211–X2291，知识库编写者 2026-11-04 确认）列出除燃烧外的五项，版本核对补足燃烧位置。Buff 型 DOT 按各自定义处理；`.buff_ids` 可按多参数分行。标记和潜行不受此互斥限制。详见 Mechanics/66-负数DOT与不可治愈边界.md。
# 常见错误
- 把多种原生 DOT 同写到一个逻辑 Effect，以为每种都会生成。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:105`
```darkest
effect: .name "Scarecrow Party Regen" .target "target" .chance 100% .dotHpHeal 5 .duration 2	.on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\effects\flagellant.effects.darkest:105`
```darkest
effect: .name "hp_heal_dot" .target "target" .curio_result_type "positive" .chance 100% .dotHpHeal 2 .duration 10	.on_hit true .on_miss true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:116`
```darkest
effect: .name "On Friendly Skill Other Heroes Heal"  .target "performer_group_other" .curio_result_type "positive" .chance 100% .dotHpHeal 5 .duration 1 .on_hit true .on_miss true .queue true .apply_once true .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A49:D49
- Oni 校对版 Effects!A35
- Win64 Build 28385 同行 DOT 的优先级见专题 66，整合版 Effects!A45:D49。
- 知识库编写者于2026-10-26当前会话明确确认结算先后与实际恢复至少1点的保命范围。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:116`。
- 相关专题：[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[27-治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
