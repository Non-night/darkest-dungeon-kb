# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.damage_high_multiply
# 分类
Buff/战斗属性
# 参数类型
单个数值（整数、小数或带 `%` 的数值）
# 参数约束
- 接受一个数值参数，可写整数、小数或带 `%` 的数值；常见写法为小数或带 `%` 的数值。
- 属于 `.combat_stat_buff` 系战斗属性简写 Buff 的属性修正字段；应与用于建立简写 Buff 的配套声明一起使用。
# 固定值 / 参数候选
- 单个数值（整数、小数或带 `%` 的数值）
# 语义
- `.damage_high_multiply <number>`：为对应简写 Buff 提供最高伤害倍率修正。
# 作用范围
- 与 `.combat_stat_buff 1` 配套时，属于普通/通用战斗属性简写 Buff；“普通/通用”不是 Buff 源类型。
- 其他可用的简写 Buff 配套形式尚未穷举。
# 引擎行为（重要）
- 最终区间若下限高于上限，不要交换端点：普通直伤取下限，暴击仍取上限作基数。第 286 条对照见专题 32。
- 参数形式与 `.attack_rating_multiply`、`.crit_chance_multiply` 等已整理的数值型战斗属性字段相同。
- `_multiply` 表示倍率修正；`high` 指伤害区间的最高端。
- 参数可写整数、小数或带 `%` 的数值；属于 `.combat_stat_buff` 系战斗属性简写 Buff，提供最高伤害倍率修正。
# 常见错误
- 将 `.damage_high_multiply` 当作脱离简写 Buff 的独立伤害效果。
- 忽略其所在的 `.combat_stat_buff` 或其他简写 Buff 配套声明。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:267`
```darkest
effect: .name "Man Killer 1" .target "performer" .chance 100% .curio_result_type "positive" .monsterType "man" .combat_stat_buff 1 .damage_low_multiply 15%	.damage_high_multiply 15%	.on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:294`
```darkest
effect: .name "WebKiller"	.target "performer" .chance 100%	.curio_result_type "positive" .keyStatus "tagged"	.combat_stat_buff 1 .damage_low_multiply 50%	.damage_high_multiply 50%	.on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:268`
```darkest
effect: .name "Man Killer 2" .target "performer" .chance 100% .curio_result_type "positive" .monsterType "man" .combat_stat_buff 1 .damage_low_multiply 20%	.damage_high_multiply 20%	.on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A54:D61
- Oni 校对版 Effects!A40
- 原版 `DarkestDungeon\effects\base.effects.darkest:267` 展示 `.combat_stat_buff 1` 与 `.damage_high_multiply 15%` 的配套写法。
- 原版 `DarkestDungeon\effects\base.effects.darkest:294` 展示 `.combat_stat_buff 1` 与 `.damage_high_multiply 50%` 的配套写法。
- 知识库编写者补充：`.damage_high_multiply` 属于 `.combat_stat_buff` 系简写 Buff，参数性质同其他数值型战斗属性字段。
- 配置定位：`effects/base.effects.darkest:260`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
