# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_chances
# 分类
召唤
# 参数类型
按候选排列的数值列表
# 参数约束
- 多个候选并且 `.summon_count 1` 时按相对权重抽一个。写数值，不加百分号。允许大于 1，合计也不必为 1。
# 固定值 / 参数候选
- 按候选排列的数值列表
# 语义
- 对应候选怪物的抽取权重。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版 `On Death Swap` 写 `1.0 2.0`。Effect 自身能否发生另看 `.chance`。
- 知识库编写者明确确认（2026-09-24）：同一条 Effect 有多个 `.summon_monsters` 候选且 `.summon_count 1` 时，`.summon_chances` 后按候选顺序对应的参数是随机抽取的相对权重；本结论不规定权重归一化公式或零/负权重行为。
# 常见错误
- 把抽取权重、每次请求数量和场上数量上限混用，或让各列表与候选错位。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1549`
```darkest
effect: .name "Summon Ecto 1" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot false .summon_monsters ectoplasm_A .summon_chances 1.0 .on_hit true .on_miss true .apply_once true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1550`
```darkest
effect: .name "Summon Ecto 2" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot false .summon_monsters ectoplasm_B .summon_chances 1.0 .on_hit true .on_miss true .apply_once true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1551`
```darkest
effect: .name "Summon Ecto 3" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot false .summon_monsters ectoplasm_C .summon_chances 1.0 .on_hit true .on_miss true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A147:D147
- Oni 校对版 Effects!A128
- 原版 effects/base.effects.darkest:1404,2108。知识库编写者 2026-09-24 确认单抽权重。
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
