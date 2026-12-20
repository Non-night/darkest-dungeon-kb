# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_rank_is_previous_monster_class
# 分类
召唤
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`；不得改用数字布尔。
- 绝大多数召唤应写 `false`；召唤 Size 0 时必须写 `false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 召唤配置中的布尔开关。原版旗手的 `unholy_rally` 通过 `On Death Swap` 写 `true`，恶女的 `from_death_comes_life` 通过 `Shroom Summon A/B/C` 写 `false`。两者均为技能调用，不是死亡反馈本身。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 疑为复活效果而设；召唤、死亡召唤与复活时究竟采用谁的站位，仍待测试。对照见专题 28。
- `Effects!C153` 说沿用召唤者的位置，旧字段记录倾向于复活流程。两套技能都可由尸体条件下的额外行动引出，候选也不同，不能隔离开关的作用。位置和复活两种解释都未坐实。指定优先站位用 `.summon_ranks`。
# 常见错误
- 把它当成任意召唤都能复用召唤者位置的定位开关。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2114`
```darkest
effect: .name "Shroom Summon A" .target "performer" .curio_result_type "positive" .chance 100% .on_hit true .on_miss true .summon_count 1 .summon_monsters virago_shroom_A .summon_chances 1.0 .summon_rank_is_previous_monster_class false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2115`
```darkest
effect: .name "Shroom Summon B" .target "performer" .curio_result_type "positive" .chance 100% .on_hit true .on_miss true .summon_count 1 .summon_monsters virago_shroom_B .summon_chances 1.0 .summon_rank_is_previous_monster_class false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2116`
```darkest
effect: .name "Shroom Summon C" .target "performer" .curio_result_type "positive" .chance 100% .on_hit true .on_miss true .summon_count 1 .summon_monsters virago_shroom_C .summon_chances 1.0 .summon_rank_is_previous_monster_class false
```

# 来源与可信度
- 整合版 Effects!A153:D153 E153
- Oni 校对版 Effects!A134
- 原版 effects/base.effects.darkest:2108,2114–2116，旗手与恶女 Info 第 6 行、raid/ai/base.monster_brains.json 9825–9989；整合版 Effects!C153 与旧字段记录有分歧。
- 配置定位：`effects/base.effects.darkest:2108`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
