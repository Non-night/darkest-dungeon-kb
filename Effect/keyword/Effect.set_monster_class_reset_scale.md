# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_reset_scale
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 原版男爵转幕可写 `true`。模型缩放与怪物实际占位分开。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 控制 set 变身是否重置模型缩放比例。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 模型比例与怪物的 size 是两个属性。变身可用体型另见 `.set_monster_class_id`。
# 常见错误
- 试图靠重置美术缩放改变实际占位。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:290`
```darkest
effect: .name "Cocoon Swap 2-3 group" .target "performer_group_other" .chance 100% .set_monster_class_id curtain_F .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .set_monster_class_reset_scale true .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:291`
```darkest
effect: .name "Cocoon Swap 1-3 group" .target "performer_group_other" .chance 100% .set_monster_class_id curtain_G .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .set_monster_class_reset_scale true .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:284`
```darkest
effect: .name "Baron Refill Cocoons 1-3" .target "performer" .chance 100% .summon_count 3 .summon_can_spawn_loot false .set_monster_class_reset_scale true .summon_monsters curtain_G curtain_G curtain_G .summon_chances 1.0 .summon_ranks 0 .on_hit true .on_miss true .apply_once true .queue true
```

# 来源与可信度
- 整合版 Effects!A194:D194
- Oni 校对版 Effects!A173
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:282`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
