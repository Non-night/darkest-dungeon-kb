# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.refreshes_skill_uses
# 分类
扩展/专项字段
# 参数类型
布尔（`true`、`false` 或 `1`、`0`）
# 参数约束
- 设为 `true` 时，`.chance 0` 也能刷新次数。技能直接刷新自己时，普通 `queue false` 及更早时序不能刷新当前技能，`queue true` 可以。饰品击杀 Trigger 刷新击杀者时不受这项时序限制。
# 固定值 / 参数候选
- `0`
- `1`
- `true`
- `false`
- `True`
- `False`
- `TRUE`
- `FALSE`
# 语义
- 刷新目标的每场战斗限用技能次数。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 饰品击杀 Trigger（`kill_performer_additional_effects`）的例子：小丑用终曲击杀并触发该饰品效果，刷新对象是小丑时，终曲也会恢复使用次数。Buff 击杀附魔（`kill_performer_additional_effect_ids`）是否相同尚未确认。
- 攻击附魔（`attack_additional_effect_ids`）引出的 Effect，实测以 `.target performer .refreshes_skill_uses true .requires_kill_target true .queue true` 刷新击杀者时，能刷新本次造成击杀的技能。这里的调用方是攻击附魔，不是 Buff 击杀附魔；本例不覆盖 `queue false` 或更早时序。
- 旧社区代码表（2025-08-17 版 Effects!D199；2026.12.01 整合版 Effects!D220 同文）记载：即使 Effect 的 chance 为 0 也会刷新，并称执行此 Effect 的当前技能不会被刷新。原备注未注明测试版本、调用方和时序；后半句不能当通则。
- 技能定义直接引用用于刷新施术者的 Effect 时，知识库编写者确认：普通 `queue false` 不能刷新当前使用的技能，`queue true` 可以。旧表的限制在前者仍可重现，并非仅旧版现象，也并非直接引用一律不能刷新。
- 由这组对照推断：技能次数的本次扣减发生在技能自身的普通 `queue false` 阶段之后，到技能自身的 `queue true` 刷新 Effect 执行时已经扣过。具体扣减点不能只靠这组对照确定。更早时序和饰品击杀 Trigger 的适用范围来自 2026.12.14 整合版 `Effects!D220` 的补注，不是从扣减点猜出的。
# 常见错误
- 按英文名字推断所有调用方和所有次数类型都会重置。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:302`
```darkest
effect: .name "spice_2"  .target "target" .curio_result_type "positive" .chance 100% .stress 40 .buff_ids "com_shard_dust_thirdhit_spd_buff"      "com_shard_dust_thirdhit_dmg_low_buff" "com_shard_dust_thirdhit_dmg_high_buff" "com_shard_dust_thirdhit_crit_buff" .on_hit true .on_miss false .queue true .refreshes_skill_uses true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:298`
```darkest
effect: .name "spice_0"  .target "target" .curio_result_type "positive" .chance 100% .stress 10 .buff_ids "com_shard_dust_firsthit_spd_buff"      "com_shard_dust_firsthit_dmg_low_buff" "com_shard_dust_firsthit_dmg_high_buff" "com_shard_dust_firsthit_resolve_check_debuff" "com_shard_dust_firsthit_stress_dmg_debuff" .on_hit true .on_miss false .queue true .refreshes_skill_uses true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:300`
```darkest
effect: .name "spice_1"  .target "target" .curio_result_type "positive" .chance 100%  .stress 20 .buff_ids "com_shard_dust_secondhit_dmg_low_buff" "com_shard_dust_secondhit_dmg_high_buff" "com_shard_dust_secondhit_spd_buff" "com_shard_dust_secondhit_resolve_check_debuff" "com_shard_dust_secondhit_stress_dmg_debuff" .on_hit true .on_miss false .queue true .refreshes_skill_uses true
```

# 来源与可信度
- 整合版 Effects!A220:D220
- Oni 校对版 Effects!A199
- 知识库编写者于 2026-12-06 补充饰品击杀 Trigger、攻击附魔及技能直接引用的案例，确认攻击附魔案例为 `queue true`，并确认技能直接引用的两种 queue 表现。饰品击杀刷新案例见专题 48。
- 整合版 2026.12.14 Effects!A220:D220、C30。括注限定旧说法：技能直接刷新自己时，普通 queue false 及以前不能刷到当前技能，queue true 能；饰品击杀 Trigger 刷新击杀者时不受此限。未提供构建号。
- 配置定位：`dlc/735730_color_of_madness/effects/color_of_madness.effects.darkest:298`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[92-附魔自附魔时序与 AWR 边界](../../Mechanics/92-附魔自附魔时序与%20AWR%20边界.md)
