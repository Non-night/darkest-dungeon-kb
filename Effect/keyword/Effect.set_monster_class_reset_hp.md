# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_reset_hp
# 分类
扩展/专项字段
# 参数类型
布尔值，`true`、`false` 或 `1`、`0`
# 参数约束
- 省略、`false` 或 `0` 继承原血量。`true` 或 `1` 回到满血。已通过死亡门的死而不僵目标若继承血量仍死而不僵，重置时恢复正常。
# 固定值 / 参数候选
- `0`
- `1`
- `true`
- `false`
- `True`
- `False`
- `TRUE`
- `FALSE`
# 语义
- 指定 set 变身是否重置生命。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 知识库编写者于 2026-09-30 确认该字段默认 `false`；省略／`false`／`0` 时继承前一怪物血量，显式 `true` 或 `1` 时重置为满血。
- 死而不僵目标上的 set 通常受死亡门阻断；set Effect 同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 时可突破。此时若 reset_hp 省略／false／0，继承血量也会继承死而不僵状态；写 true/1 后则成为满血正常状态并脱离死而不僵。知识库编写者于 2026-09-30 确认：治疗不能使继承的死而不僵状态解除。
- size-0 spawn 内 set 的列表延续与生命/Buff 继承配置是不同问题；A→B 示例中腐蚀保留不证明任何配置都保留。set 瞬间的 hp_reaction 触发细节仍未确认。
# 常见错误
- 期望在变身后靠治疗解除继承的死而不僵状态。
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
- 整合版 Effects!A189:D189
- Oni 校对版 Effects!A168
- 知识库编写者 2026-09-30 确认默认值和死而不僵的处理。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:127`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
