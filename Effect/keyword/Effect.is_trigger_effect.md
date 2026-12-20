# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.is_trigger_effect
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数类型为字符布尔；使用 `true` 或 `false`。
- 只在需要消耗饰品 Trigger 可用次数的触发 Effect 中启用。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true`：每次触发消耗发起饰品的 1 次剩余触发次数，不改初始 `trigger_limit`。
- 参数为 `false` 时，不启用上述触发次数消耗。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 饰品登记的同名 Effect 可由技能调用并扣次。已测条件为佩戴饰品、`trigger_limit: 3`，`was_killed_additional_effects` 和自疗技能共用 `.target this_trinket .is_trigger_effect true` 的 Effect。其他登记数组和 `other_trinket` 另核。
# 常见错误
- 混淆当前剩余触发次数、初始 `trigger_limit` 和饰品全局持有数量 `limit`。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:113`
```darkest
effect: .name "On dodge attacker shuffle single trigger effect"  .target "target" .shuffletarget .chance 100% .on_hit false .on_miss true .apply_once true .can_apply_on_death true .is_trigger_effect true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:1`
```darkest
effect: .name "On turn end self heal trigger effect"  .target "performer" .curio_result_type "positive" .chance 100% .heal 6 .on_hit true .on_miss true .queue true .is_trigger_effect true .source_heal_type hero_skill .buff_duration_type combat_end
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:125`
```darkest
effect: .name "On Combat End Gain a Pile of Ash"  .target "this_trinket" .curio_result_type "positive" .chance 100% .gain_trinket "pile_of_ash" .on_hit true .on_miss true .queue true .is_trigger_effect true
```

# 来源与可信度
- 整合版 Effects!A230:D230
- 知识库编写者 2026-11-05 与 2026-11-28 的饰品计数说明与共用 Effect 实测。 整合版 C230 用“上限”描述，扣的是当前剩余次数。
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:1`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[47-饰品条目定义与装备Buff](../../Mechanics/47-饰品条目定义与装备Buff.md)
