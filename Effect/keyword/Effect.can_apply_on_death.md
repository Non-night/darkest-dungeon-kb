# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.can_apply_on_death
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`；用于攻击技能在技能结算窗口内击杀目标后的尸体延续。
- 写有有效 DOT，或写有击退/拉前效果的 Effect，通常会同时写 `.can_apply_on_death true`；漏写会产生红字报错。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true`：攻击技能击杀目标后，允许后续 Effect 继续作用于新生成的尸体。
- `false`：不允许上述尸体延续。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 死而不僵不是普通尸体。检查 `.target` 映射的单位是否死而不僵，需同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 才放行。
- 直伤和 AWR 真伤击杀均可进入该机制。
- DOT 不属于原技能内的即时击杀。
- 知识库编写者于 2026-10-01 扩展为通用 Effect 规则：若 `.target` 映射出的最终检查单位处于死而不僵，未同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 的任何 Effect 均不生效；若 `.swap_source_and_target true`，交换后的施术者即为该 `.target` 单位，死亡检查针对它。两个字段同时显式写 true 后，所有 Effect 均可正常生效于死而不僵单位。
- 群体目标（如 `performer_group`、`target_group`）必须按每个最终目标独立检查；一个目标死而不僵导致该目标 Effect 失效，不会连带使同群体其他目标失效。
- `queue true` 真伤击杀是否可延续尚未确认；当前不要依赖。
- 上述双字段放行同样适用于召唤和 set；但狗贼二段式二号机召唤依赖一号机死亡作为分支门，必须将两个字段都省略或都设 false。
- 防红字配套：有效 DOT，以及 `.push` / `.pull` 等击退或拉前 Effect，通常写 `.can_apply_on_death true`；这里既是尸体延续字段，也是这些效果的常规防红字配套项。
- 详见：[Effect 防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)。
# 常见错误
- 写有有效 DOT、击退或拉前效果，却漏写 `.can_apply_on_death true`，从而产生红字报错。
- 把 `.can_apply_on_death true` 误解为 DOT 击杀仍属于原技能内即时击杀。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:57`
```darkest
effect: .name "Push 3D" .target "target" .push 3	.chance 130%	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:59`
```darkest
effect: .name "Push 3F" .target "target" .push 3	.chance 150%	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:54`
```darkest
effect: .name "Push 3A" .target "target" .push 3 	.chance 100%	.on_hit true .on_miss false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A164:D164
- Oni 校对版 Effects!A145
- 配置定位：`effects/base.effects.darkest:13`。
- 相关专题：[10-最后一杀与非直伤击杀](../../Mechanics/10-最后一杀与非直伤击杀.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
