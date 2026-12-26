# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.steal_buff_stat_type
# 分类
扩展/专项字段
# 参数类型
填写 Buff 主类型 stat_type，如 heal_crit_chance_multiply。候选表按已知主类型检查拼写，不表示每种属性都实测过偷取。
# 参数约束
- 旧式偷取／真驱散一次处理的 Buff 数量大于 `1024` 时必定崩溃；实际起崩点不确定。`1000` 是安全极限参考，大于 `1000` 有较高崩溃概率，小于 `1000` 也不保证不崩溃，只是概率更低；不得把该参考理解为安全保证。恰好 `1000` 或 `1024` 的必现性未单独确认。 数量边界由知识库编写者于2026-11-03补充确认。迂回表第34条 P902–P906/X1055–X1059 的963未崩溃、1005已崩溃仅保留为当时测试观察，不推导统一精确阈值。该问题亦称驱散溢出／偷取溢出；按源调用须检查单个目标指定源下的匹配数量。原表先集中多个目标 Buff 再对自身真驱散的流程会集中数量，不能泛化所有真驱散均经过此流程。
# 固定值 / 参数候选
- `hp_heal_amount`
- `hp_heal_percent`
- `hp_heal_received_percent`
- `combat_stat_multiply`
- `combat_stat_add`
- `resistance`
- `poison_chance`
- `bleed_chance`
- `stress_dmg_percent`
- `stress_dmg_received_percent`
- `stress_heal_percent`
- `stress_heal_received_percent`
- `party_surprise_chance`
- `monsters_surprise_chance`
- `ambush_chance`
- `scouting_chance`
- `starving_damage_percent`
- `upgrade_discount`
- `damage_received_percent`
- `debuff_chance`
- `resolve_check_percent`
- `stun_chance`
- `move_chance`
- `remove_negative_quirk_chance`
- `food_consumption_percent`
- `resolve_xp_bonus_percent`
- `activity_side_effect_chance`
- `vampire_evolution_duration`
- `quirk_evolution_death_immune`
- `disable_combat_skill_attribute`
- `guard_blocked`
- `tag_blocked`
- `ignore_protection`
- `ignore_stealth`
- `crit_received_chance`
- `riposte`
- `tag`
- `guarded`
- `vampire`
- `stealth`
- `hp_dot_bleed`
- `hp_dot_poison`
- `hp_dot_heal`
- `stress_dot`
- `shuffle_dot`
- `torch_increase_percent`
- `torch_decrease_percent`
- `torchlight_burn_percent`
- `stress_on_miss`
- `stress_from_idle_in_town`
- `shard_reward_percent`
- `shard_consume_percent`
- `damage_reflect_percent`
- `hp_dot_bleed_duration_received_percent`
- `hp_dot_bleed_duration_percent`
- `hp_dot_bleed_amount_received_percent`
- `hp_dot_bleed_amount_percent`
- `hp_dot_poison_duration_received_percent`
- `hp_dot_poison_duration_percent`
- `hp_dot_poison_amount_received_percent`
- `hp_dot_poison_amount_percent`
- `stress_dot_duration_received_percent`
- `stress_dot_duration_percent`
- `stress_dot_amount_received_percent`
- `stress_dot_amount_percent`
- `hp_heal_dot_duration_received_percent`
- `hp_heal_dot_duration_percent`
- `hp_heal_dot_amount_received_percent`
- `hp_heal_dot_amount_percent`
- `shuffle_dot_duration_received_percent`
- `shuffle_dot_duration_percent`
- `guard_duration_received_percent`
- `guard_duration_percent`
- `cure_bleed_received_chance`
- `cure_poison_received_chance`
- `cure_bleed_chance`
- `cure_poison_chance`
- `random_target_friendly_chance`
- `random_target_attack_chance`
- `transfer_debuff_from_attacker_chance`
- `transfer_buff_from_attacker_chance`
- `quirk_tag_evolution_duration`
- `deathblow_chance`
- `heartattack_stress_heal_percent`
- `ignore_guard`
- `buff_duration_percent`
- `riposte_duration_percent`
- `hp_dot_burn`
- `hp_dot_burn_decay_percent`
- `hp_dot_burn_amount_percent`
- `hp_dot_burn_amount_received_percent`
- `wildfire_apply_adjacent_targets`
- `cure_burn_chance`
- `cure_burn_received_chance`
- `effect_chance`
- `crit_dmg_multiply`
- `crit_dmg_add`
- `heal_crit_chance_add`
- `heal_crit_chance_multiply`
- `hp_heal_amount_received`
- `disable_combat_skill`
# 语义
- 按 `stat_type` 把目标身上匹配的 Buff 转给 Effect 发起者，不区分来源。自己偷自己会移除这些状态，称为超级真驱散。
- 流血、腐蚀、愈合、恐惧、延迟扰乱分别用 `hp_dot_bleed`、`hp_dot_poison`、`hp_dot_heal`、`stress_dot`、`shuffle_dot`。这五类可同时匹配 Effect 型和 Buff 型。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 只想移除自己的标记时，在标记持有者身上施加清理 Buff，用 clear_buffs_on_rule_active 按 ID 清除。严格受控且确认无同类干扰时，可保留按类型偷取；这不保证 has_buff 的刷新时点。
- 非指定来源的偷取可能移走不会再次发放的城镇建筑永久 Buff，造成存档长期损失。清除自己定义的 Buff 优先按 ID 处理。
- 跨侧转移后 Rule 若在新持有者身上无法正常判定，几十条就可能卡顿。整合版 D113 的压力 Rule 例约 70 条；能控制定义且允许立即移除时可用 `remove_if_not_active: true`。这是判定开销，不是偷取数量的崩溃阈值。
# 常见错误
- 以为按类型会只清理自己的 Buff，忽略建筑等永久来源。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:538`
```darkest
effect: .name test_steal_buff .target target .steal_buff_stat_type hp_dot_bleed .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\effects\flagellant.effects.darkest:95`
```darkest
effect: .name "Flag Steal Bleed" .target "target" .curio_result_type "positive" .chance 100% .steal_buff_stat_type hp_dot_bleed .on_hit true .on_miss false .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:26`
```darkest
effect: .name "CC Steal Blight" .target "target" .curio_result_type "positive" .chance 100% .steal_buff_stat_type hp_dot_poison .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A113:D114
- Oni 校对版 Effects!A94
- 整合版 D113 有跨侧转移后的卡顿条件。驱散溢出另见迂回表第 34 条及专题 15。静态候选按 Buff 主类型目录核对。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:26`。
- 相关专题：[15-Buff源与真驱散](../../Mechanics/15-Buff源与真驱散.md)、[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)、[25-瞬时效果、正负相抵与二段驱散](../../Mechanics/25-瞬时效果、正负相抵与二段驱散.md)
