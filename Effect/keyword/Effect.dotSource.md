# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dotSource
# 分类
扩展/专项字段
# 参数类型
一个 Buff 源 ID
# 参数约束
- 如破盾者的 `.dotStress 20 .dotSource bsrc_flashback_start`。经 `.buff_ids` 施加的 Buff 型 DOT 改用 `.buff_source_type`。
# 固定值 / 参数候选
- `bsrc_skill`
- `bsrc_notspecified`
- `bsrc_affliction`
- `bsrc_virtue`
- `bsrc_item`
- `bsrc_curio`
- `bsrc_disease`
- `bsrc_riposte`
- `bsrc_campingskill`
- `bsrc_quirk`
- `bsrc_trinket`
- `bsrc_trinket_set`
- `bsrc_instantSkill`
- `bsrc_guard`
- `bsrc_deathsdoor`
- `bsrc_deathsdoor_recovery`
- `bsrc_deathsdoor_recovery_heart_attack`
- `bsrc_quest_failure`
- `bsrc_companion`
- `bsrc_stun`
- `bsrc_town`
- `bsrc_district`
- `bsrc_torchsettings`
- `bsrc_crit`
- `bsrc_trinket_additional_effect`
- `bsrc_battle_modifier`
- `bsrc_never_again`
- `bsrc_vampire`
- `bsrc_town_event`
- `bsrc_flashback_start`
- `bsrc_flashback_result`
- `bsrc_completed_darkest_dungeon_quest_party_hero`
- `bsrc_quest_modifier`
- `bsrc_last_hero`
- `combat_end`
# 语义
- 为 Effect 型 DOT 指定 Buff 源。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 只控制原生 DOT 的来源；来源会影响图标与能否按源清理。
# 常见错误
- 混用 `.dotSource` 与给 `.buff_ids` 指定来源的 `.buff_source_type`。
# 代码案例
- 官方 DLC `702540_shieldbreaker`：`DarkestDungeon\dlc\702540_shieldbreaker\effects\shieldbreaker.effects.darkest:146`
```darkest
effect: .name "flashback_dot_stress" .target "target" .curio_result_type "negative" .chance 100% .dotStress 20 .dotSource bsrc_flashback_start .duration 6 .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A201:D201
- Oni 校对版 Effects!A180
- 破盾者 shieldbreaker.effects.darkest:146。
- 配置定位：`dlc/702540_shieldbreaker/effects/shieldbreaker.effects.darkest:146`。
- 相关专题：[15-Buff源与真驱散](../../Mechanics/15-Buff源与真驱散.md)、[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)
