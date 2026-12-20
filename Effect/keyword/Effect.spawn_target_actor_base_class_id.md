# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.spawn_target_actor_base_class_id
# 分类
扩展/专项字段
# 参数类型
一个英雄职业 ID 或怪物大类 ID
# 参数约束
- 参数为英雄职业 ID 或怪物 base class ID。
- 必须写在 `.target` 之前；只在 spawn 定向流程中使用。
# 固定值 / 参数候选
- 一个英雄职业 ID 或怪物大类 ID
# 语义
- 把 spawn Effect 的默认目标改为场上所有匹配指定 base class ID 的单位。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 知识库编写者确认（2026-09-20）：该字段只在 spawn 调用中生效；hp_reaction 等非 spawn 调用忽略它，但不阻断 Effect。生命反馈中 `.target target` 的默认目标为触发反馈的单位自身，即使反馈插入 spawn 也不继承定向。其他调用方的默认目标须分别核对。
- 普通 size-0 的 spawn 对同 ID 的各单位分别定向，`.apply_once true` 不会只留一个。连续 set 后例外，见专题 28。
- 定向后 `.target target_group` 会映射到被定向单位所在一侧的全体。
- 配合 `.swap_source_and_target true` 时，被定向单位成为施术者，原 spawn 怪物成为受术者。
- 定向替换的是默认目标。普通 size-0 的 spawn 对每个匹配单位分别调用，最终目标仍由 `.target` 决定。
- 同一怪物连续多次 set 的 spawn 定向存在失效例外；从第二次 set 起另有对英雄跨侧 Buff 被视为同侧的问题。不得按普通定向规则保证连续链可用，详见专题28。
# 常见错误
- 混淆 set 变身需要的小类 ID 与 spawn 定向需要的基础职业或大类 ID。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:43`
```darkest
effect: .name "farmer_spawn_speed_buff_A" .spawn_target_actor_base_class_id foreman  .target "target" .chance 100% .combat_stat_buff 1 .speed_rating_add 1	.duration 2 .on_hit true .on_miss false .queue true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:44`
```darkest
effect: .name "farmer_spawn_speed_buff_B" .spawn_target_actor_base_class_id foreman  .target "target" .chance 100% .combat_stat_buff 1 .speed_rating_add 2	.duration 2 .on_hit true .on_miss false .queue true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:45`
```darkest
effect: .name "farmer_spawn_speed_buff_C" .spawn_target_actor_base_class_id foreman  .target "target" .chance 100% .combat_stat_buff 1 .speed_rating_add 3	.duration 2 .on_hit true .on_miss false .queue true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A213:D213
- Oni 校对版 Effects!A192
- 配置定位：`dlc/735730_color_of_madness/effects/color_of_madness.effects.darkest:43`。
- 相关专题：[07-spawn定向](../../Mechanics/07-spawn定向.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
