# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_clear_monster_brain_cooldowns
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 原版男爵转幕时显式写 `false`，行动点清理另有独立字段。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 控制 set 变身时是否重置怪物 AI 技能冷却。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 与行动点、生命和 Buff 重置分别配置。
# 常见错误
- 把清理 AI 技能冷却当成清空当前行动点。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:281`
```darkest
effect: .name "baron_change_to_curtain" .target "performer" .chance 100% .set_monster_class_id curtain_H .set_monster_class_reset_hp true .set_monster_class_clear_initative true .set_monster_class_reset_buffs true .set_monster_class_clear_monster_brain_cooldowns false .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:282`
```darkest
effect: .name "baron_curtain_to_baron" .target "performer" .chance 100% .set_monster_class_id baron_B .set_monster_class_reset_hp false .set_monster_class_reset_buffs true .on_hit true .on_miss true .set_monster_class_clear_monster_brain_cooldowns false .set_monster_class_reset_scale true .on_hit true .on_miss true .queue false
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:287`
```darkest
effect: .name "Cocoon Swap 2-3 baron" .target "performer" .chance 100% .set_monster_class_id curtain_I .set_monster_class_reset_hp true .set_monster_class_clear_initative true .set_monster_class_reset_buffs true .set_monster_class_clear_monster_brain_cooldowns false .set_monster_class_reset_scale true .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A193:D193
- Oni 校对版 Effects!A172
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:281`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
