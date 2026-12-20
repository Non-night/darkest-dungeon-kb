# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_does_roll_initiatives
# 分类
召唤
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数为数字布尔，只使用 `0` 或 `1`；不得改写为 `true` / `false`。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `1`：召唤物生成时获得 1 个行动点；其实际行动顺序仍按速度参与结算。
- `0`（默认值，可省略）：召唤过程本身不给召唤物生成本轮行动点。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 阿洛测试，战斗外显式写 `0` 当场不闪退，下一场仍黑屏。size0 立即自灭也一样。战斗开始切模式时不能用 `1` 替代专门加动。
- 第 168 条的单刷星空怪测试：水晶尸体的召唤去掉 1 或改 0 后没再遇到连续重返星空。该对照不能证明 spawn 定向加动也不再错位。见专题 09。
- 本字段控制的是召唤物在生成时是否获得行动点，不表示 `.summon_does_roll_initiatives 1` 会立刻无视速度插入行动。
- 获得行动点后的行动先后仍由速度结算。
- 省略该字段等同于 `0`。仅显式写 `1` 才会随召唤获得本轮行动点。召唤物可以通过自身 `spawn` 的 Effect 另行加动。
# 常见错误
- 把召唤时获得行动点理解为必定紧接当前行动。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1544`
```darkest
effect: .name "Summon Anchor 1" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot true .summon_monsters drowned_anchor_A .summon_chances 1.0 .summon_does_roll_initiatives 1 .on_hit true .on_miss true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:318`
```darkest
effect: .name "spawn sprout" .target performer .chance 100% .summon_count 1 .summon_can_spawn_loot false .summon_monsters sprout_D .summon_chances 1.0 .summon_ranks 1234 .summon_does_roll_initiatives 1 .on_hit true .on_miss true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:109`
```darkest
effect: .name "Summon CC Party" .target "performer" .chance 100% .summon_count 3 .summon_can_spawn_loot true .summon_monsters sycophant_A sycophant_A sycophant_A .summon_chances 1.0 .summon_limits 3 .summon_ranks 432 .summon_does_roll_initiatives 1 .on_hit true .on_miss true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A154:D154
- Oni 校对版 Effects!A135
- 迂回表第 202 条，知识库编写者 2026-11-29 确认默认值。
- 知识库编写者确认 `1` 和 `0` 的行动点行为，实际行动顺序仍按速度结算。
- 知识库编写者于 2026-11-29 确认已实测。原版 `effects/base.effects.darkest` 第 1666–1668 行的 `NecroSummon 1`、`NecroSummon 2`、`NecroSummon 3` 均省略该字段，召出的骷髅在生成时没有随召唤获得本轮行动点。
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[05-size0召唤物](../../Mechanics/05-size0召唤物.md)
