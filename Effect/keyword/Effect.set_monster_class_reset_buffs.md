# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_reset_buffs
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- `true` 重置，`false` 保留。不能用它清除 ActorDot。各类 DOT 的继承要与血量重置分开判断。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 控制 set 变身是否重置 Buff。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- size-0 spawn 内 set 的列表延续与生命/Buff 继承配置是不同问题；A→B 示例中腐蚀保留不证明任何配置都保留。省略默认值及 set 瞬间的 hp_reaction 触发细节未由本次补充确认。
# 常见错误
- 把清 Buff 当成同时清理 ActorDot。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:136`
```darkest
effect: .name "xform coccoon A" .target "target" .chance 100% .set_monster_class_id cocoon_A .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:127`
```darkest
effect: .name "Syco Swap A" .target "performer" .chance 100% .set_monster_class_id sycophant_A .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:137`
```darkest
effect: .name "xform coccoon B" .target "target" .chance 100% .set_monster_class_id cocoon_B .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .on_hit true .on_miss true .queue true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A190:D190
- Oni 校对版 Effects!A169
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。 ActorDot 保留见专题 06 的变身对照。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:127`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[06-ActorDot](../../Mechanics/06-ActorDot.md)
