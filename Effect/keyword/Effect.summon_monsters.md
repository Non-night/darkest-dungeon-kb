# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_monsters
# 分类
召唤
# 参数类型
1 至 4 个怪物小类 ID
# 参数约束
- 空格分隔。位置、权重、场上上限按候选顺序对应。`.summon_count` 只填一个数量。
# 固定值 / 参数候选
- 1 至 4 个怪物小类 ID
# 语义
- 列出召唤候选的怪物小类 ID。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 通常超出四格时召唤失败。死亡与召唤并发、饰品受击与攻击方同时召唤会有崩溃风险。
- 战斗外显式写 `.summon_does_roll_initiatives 0` 仍会导致下一场战斗黑屏。
- 知识库编写者明确确认（2026-09-24）：同一条 Effect 的 `.summon_monsters` 写有多个候选，且 `.summon_count 1` 时，实际是从召唤列表中随机抽取一个候选；各候选的相对抽取概率由 `.summon_chances` 后按顺序对应的参数权重决定。
- 本结论只覆盖 `.summon_count 1` 的多候选情形；不据此推断其他召唤数量、零/负权重或抽取公式的边界。
- 知识库编写者于2026-09-30补充：召唤目标处于死而不僵状态时，召唤通常被阻断；召唤 Effect 同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 可突破该限制，少任一项均不行。此为召唤目标死亡状态的专项条件，不按召唤发起者是否死亡判断。
- 知识库编写者2026-09-19补充的“hp_reaction带出召唤仍被死亡门阻断”现限定为没有同时显式使用上述两个放行字段的常规情况；生命反馈入口本身不自动绕过死亡门。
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
- 整合版 Effects!A143:D146
- Oni 校对版 Effects!A124
- 整合版 Effects!A143:D152，迂回表第 193、202 条。
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[05-size0召唤物](../../Mechanics/05-size0召唤物.md)、[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)
