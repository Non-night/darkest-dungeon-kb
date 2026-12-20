# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_clear_initative
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 沿用官方拼写 `initative`。`.set_monster_class_clear_initiative` 是旧表误拼。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 控制 set 变身时是否清除行动点。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 该字段针对行动点。若要控制变身时清除 AI 技能冷却，另用 `.set_monster_class_clear_monster_brain_cooldowns`。
# 常见错误
- 擅自将官方拼写 `initative` 改为 `initiative`。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:281`
```darkest
effect: .name "baron_change_to_curtain" .target "performer" .chance 100% .set_monster_class_id curtain_H .set_monster_class_reset_hp true .set_monster_class_clear_initative true .set_monster_class_reset_buffs true .set_monster_class_clear_monster_brain_cooldowns false .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:287`
```darkest
effect: .name "Cocoon Swap 2-3 baron" .target "performer" .chance 100% .set_monster_class_id curtain_I .set_monster_class_reset_hp true .set_monster_class_clear_initative true .set_monster_class_reset_buffs true .set_monster_class_clear_monster_brain_cooldowns false .set_monster_class_reset_scale true .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:288`
```darkest
effect: .name "Cocoon Swap 1-3 baron" .target "performer" .chance 100% .set_monster_class_id curtain_J .set_monster_class_reset_hp true .set_monster_class_clear_initative true .set_monster_class_reset_buffs true .set_monster_class_clear_monster_brain_cooldowns false .set_monster_class_reset_scale true .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A192:D192
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:281`。
- 原表写作 `.set_monster_class_clear_initiative`，请用原版拼写 `.set_monster_class_clear_initative`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[11-已知词表与实现冲突](../../Mechanics/11-已知词表与实现冲突.md)
