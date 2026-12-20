# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_can_spawn_loot
# 分类
召唤
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 按原版填 `true` 或 `false`。有掉落资格时，实际内容和概率仍由战利品配置决定。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 允许或禁止召唤物掉落战利品。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 这是召唤时给新单位的掉落许可；怪物连带死亡的 `.does_spawn_loot` 是另一个配置点。
# 常见错误
- 把允许掉落当成一定会掉落指定物品。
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
- 整合版 Effects!A152:D152
- Oni 校对版 Effects!A133
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
