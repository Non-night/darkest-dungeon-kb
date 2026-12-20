# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_mode
# 分类
扩展/专项字段
# 参数类型
一个模式 ID
# 参数约束
- 目标须定义该模式。带无动画切换的技能应设 `.ai_valid false`。
# 固定值 / 参数候选
- 一个模式 ID
# 语义
- `.set_mode <mode_id>`：让 Effect 的最终受术者尝试进入指定模式。
- size-0 作为条件载体、且设计目标是对侧全体时，可用非指向性的 `.target target_enemy_group` 承载这次模式切换；这是一种目标映射选择，不是 spawn 定向。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 发生实际模式切换会打断施术者当前 `skill` 条件，重复设置当前模式不会。群攻会截断原模式在后续目标上的同层 Effect；新模式若有该技能则可按新模式继续，甚至连锁切回。战斗开始切模式另有流程要求。
- 原生切换说明使用 effect_tooltip_set_actor_mode_format 和目的模式 actor_mode_name_<mode_id>；技能面板分段名另取 str_skill_mode_info_<mode_id>。专题 100 第 7.1、27 节。
- 知识库编写者补充：对英雄或怪物使用 size-0 操作模式时，`.target target_enemy_group` 可以把 Effect 送到对侧全体；拥有该精确 mode ID 定义的单位才会受模式切换影响，没有对应模式定义的单位无事发生，怪物侧同理。
- 该写法通常不需要 `.spawn_target_actor_base_class_id`，但 `target_enemy_group` 会覆盖对侧全体；只有设计明确允许对侧所有同 ID 模式单位被处理时才可使用。
- 这条行为只说明“无对应模式定义的单位不受影响”，不保证模式 ID 在全局唯一，也不替代对目标侧、调用方和时序的核对。
- 知识库编写者2026-09-19补充：size-0 对英雄或怪物进行条件模式切换时，若设计目标是对侧全体，可用 `.target target_enemy_group` 非指向性处理；没有对应模式定义的单位无事发生。模式 ID 过于简单或常见时，其他同名模式单位也可能被干涉，必须使用唯一的 Mod 前缀 ID。
# 常见错误
- 把 `.target target_enemy_group` 当作按职业、base class 或站位的精确筛选。
- 使用过于简单或常见的模式 ID（例如原版已有的 `beast` 或其他普通单词），却没有评估其他单位的同名模式定义；这些单位可能一起被切换。
- 因为多数模式名不重复，就把对侧群体切换写成无条件安全；应使用带 Mod 前缀且唯一的模式 ID。
- 忽略普通 `.set_mode` 在 AOE 流程中可能截断其后目标处理的既有边界。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:462`
```darkest
effect: .name "switch_mode_beast_self" .target "performer" .set_mode beast .chance 100% .on_hit true .on_miss false .queue false
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:36`
```darkest
effect: .name "switch_mode_land_self" .target "performer" .set_mode land .chance 100% .on_hit true .on_miss true .queue false
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\additional.color_of_madness.effects.darkest:41`
```darkest
effect: .name "COM switch_mode_land_self" .target "performer" .set_mode land .chance 100% .on_hit true .on_miss true .queue false
```

# 来源与可信度
- 整合版 Effects!A158:D158
- Oni 校对版 Effects!A139
- 知识库编写者2026-09-19补充：size-0 对英雄/怪物进行条件模式切换时，可用 `target_enemy_group` 非指向性处理；无对应模式定义的单位无事发生。
- 模式 ID 过于常见时的同名定义干涉风险来自上述目标范围与模式匹配条件；不把“大多数模式名不重复”升级为全局唯一保证。
- 配置定位：`effects/base.effects.darkest:462`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[96-新版Modding更新Buff技能地牢饰品怪癖](../../Mechanics/96-新版Modding更新Buff技能地牢饰品怪癖.md)、[04-queue与AWR](../../Mechanics/04-queue与AWR.md)、[72-skill-rule时效与全场范围](../../Mechanics/72-skill-rule时效与全场范围.md)、[76-无动画友方技能与skill-instant限制](../../Mechanics/76-无动画友方技能与skill-instant限制.md)
