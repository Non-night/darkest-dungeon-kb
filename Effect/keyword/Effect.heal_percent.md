# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.heal_percent
# 分类
扩展/专项字段
# 参数类型
按最大生命计算的治疗比例
# 参数约束
- 参数为单个数值，表示最大生命值治疗比例；使用小数或百分号形式时保持单位一致。
# 固定值 / 参数候选
- 按最大生命计算的治疗比例
# 语义
- 按目标最大生命值的一定比例进行治疗。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 同一行 .heal 或 .heal_percent 与 .buff_ids 并存时，先治疗再施加 Buff，不看两者书写先后。要按提高后的上限回血须拆成不同 Effect 并先执行增益。见专题 27 第 238 条对照。
- 同一逻辑 Effect 的 `.can_crit_heal` 可以控制 `.heal_percent` 是否允许治疗暴击。
- 治疗分类和基础暴击率由 `.source_heal_type` 决定，另计施术者的 `heal_crit_chance_add` 和 `heal_crit_chance_multiply`。
# 常见错误
- 把百分比治疗误作固定值 `.heal`，照搬与 `.healstress` 同行的顺序限制。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\effects\flagellant.effects.darkest:108`
```darkest
effect: .name flagellant_death_door_enter .target performer_group_other .chance 100% .heal_percent 0.10 .on_hit true .on_miss true .queue true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:213`
```darkest
effect: .name "HealSelf COM" .target "performer" .curio_result_type "positive" .chance 100%  .heal_percent 1.0 .on_hit true .on_miss false .queue true .source_heal_type curio
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\effects\flagellant.effects.darkest:64`
```darkest
effect: .name "Flag Super Heal 1" .target "target" .curio_result_type "positive" .chance 100% .heal_percent 0.33	.on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A68:D68
- Oni 校对版 Effects!A53
- 配置定位：`dlc/580100_crimson_court/features/flagellant/effects/flagellant.effects.darkest:40`。
- 相关专题：[27-治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)
