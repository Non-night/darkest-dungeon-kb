# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_id
# 分类
扩展/专项字段
# 参数类型
一个怪物小类 ID
# 参数约束
- 单一形态用本字段，多候选用 `.set_monster_class_ids`。整合版记录此路径只能同体型或变小。
# 固定值 / 参数候选
- 一个怪物小类 ID
# 语义
- 把怪物变成指定小类，俗称 set 变身。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- size0 在 spawn 中变身后继续初始列表，生命反馈改用当前形态。
- 术语边界：知识库中“set 变身”专指 `.set_monster_class_id` 或 `.set_monster_class_ids`；`.set_mode` 是模式切换，与 set 变身无关。
- 知识库编写者于2026-09-30补充：set 目标处于死而不僵状态时通常被阻断；但 set Effect 同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 可突破该限制，少任一项均不行。set 获准后，`.set_monster_class_reset_hp` 省略／false／0 会继承血量并继承死而不僵状态；显式 true/1 则重置为满血正常状态。知识库编写者随后确认，治疗不能解除继承的死而不僵。
- 知识库编写者2026-09-19补充：死亡且死而不僵的size-0对自身set会被阻断，类似此时不能有效召唤；此旧结论现限定为未同时显式写出两个放行字段的常规情况。普通spawn后续项继续不代表set可用。
- 连续set后的size-0绝大多数情况下无法被monster_type_count_min正常检测；黑圣物有生效个例但他人无法复刻，条件未知。不要升级为绝对失效或普遍可靠。
- 知识库编写者于2026-09-19补充：size-0 A 的 spawn 中 set 成 B 后，不启动 B 的 spawn，而继续 A 剩余的 spawn 列表；后续自身操作由 B 承接，生命反馈只使用 B 的 hp_reaction。
- spawn 列表延续和状态继承分开判断。reset_hp 默认 false；reset_buffs 控制 Buff 重置，不清 ActorDot。其他 DOT 不从一个腐蚀保留案例推定。
- 社区迂回资料记录：同一怪物连续 set，从第二次起 spawn 对英雄跨侧 Buff 异常按同侧处理；另有 spawn 定向失效问题，其精确起始次数未单独确认。参见专题28的精确证据定位。
# 常见错误
- 混淆 set 变身需要的小类 ID 与 spawn 定向需要的基础职业或大类 ID。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:335`
```darkest
effect: .name "To Seed Red" .target "target" .chance 100% .set_monster_class_id seed_red_D .set_monster_class_reset_hp true .set_monster_class_reset_buffs false .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:127`
```darkest
effect: .name "Syco Swap A" .target "performer" .chance 100% .set_monster_class_id sycophant_A .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:136`
```darkest
effect: .name "xform coccoon A" .target "target" .chance 100% .set_monster_class_id cocoon_A .set_monster_class_reset_hp true .set_monster_class_reset_buffs true .on_hit true .on_miss true .queue true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A186:D186
- Oni 校对版 Effects!A165
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:127`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
