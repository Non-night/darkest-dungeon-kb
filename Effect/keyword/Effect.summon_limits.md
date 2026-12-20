# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_limits
# 分类
召唤
# 参数类型
按候选排列的正整数列表
# 参数约束
- 可省略。已死但尚未完成死亡结算的召唤物仍占名额，完全消失后释放。
# 固定值 / 参数候选
- 按候选排列的正整数列表
# 语义
- 每种候选同时在场的数量上限。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 首次多召可能超过设置的数量。
# 常见错误
- 把抽取权重、每次请求数量和场上数量上限混用，或让各列表与候选错位。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1447`
```darkest
effect: .name "Summon Battle Head A" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot true .summon_monsters collector_battle_A .summon_chances 1.0 .summon_limits 1 .on_hit true .on_miss true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:109`
```darkest
effect: .name "Summon CC Party" .target "performer" .chance 100% .summon_count 3 .summon_can_spawn_loot true .summon_monsters sycophant_A sycophant_A sycophant_A .summon_chances 1.0 .summon_limits 3 .summon_ranks 432 .summon_does_roll_initiatives 1 .on_hit true .on_miss true .apply_once true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1448`
```darkest
effect: .name "Summon Battle Head B" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot true .summon_monsters collector_battle_B .summon_chances 1.0 .summon_limits 1 .on_hit true .on_miss true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A149:D149
- Oni 校对版 Effects!A130
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
