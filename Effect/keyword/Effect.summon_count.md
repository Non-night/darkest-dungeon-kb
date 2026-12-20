# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_count
# 分类
召唤
# 参数类型
单个正整数
# 参数约束
- 只填一个数。场上没有该召唤物时，首次请求多个可能超过 `.summon_limits`。
# 固定值 / 参数候选
- 单个正整数
# 语义
- 一次调用请求召唤的怪物数量。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 知识库编写者明确确认（2026-09-24）：同一条 Effect 的 `.summon_monsters` 有多个候选且本字段为 `1` 时，引擎从召唤列表随机抽取一个候选；相对概率取决于 `.summon_chances` 后对应参数的权重。
- 其他 `.summon_count` 数值下，多候选列表的选择行为不由此结论确定。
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
- 整合版 Effects!A150:D150
- Oni 校对版 Effects!A131
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
