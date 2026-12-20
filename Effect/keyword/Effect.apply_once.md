# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.apply_once
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数使用 `true` 或 `false`；省略时默认为 `false`。
- `true` 只抑制同一次技能或同一调用流程内的重复，不是跨技能、跨回合或全局锁。
- 去重疑似按 Effect 的 `.name` 判断；同名 Effect 在同一流程中通常最多实际生效一次，但该判定模型尚未完全确认。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `.apply_once true`：抑制同一次技能或调用流程中同名 Effect 的后续重复生效；作用不限于群攻按目标重复调用。
- `.apply_once false`：不启用该重复抑制。
# 作用范围
- 可影响群攻技能、单体技能内的同名 Effect 重复引用，以及饰品 Trigger 等非技能调用。
- 饰品普通进攻的四类入口已测共享；反击 AWR、受击等不套用此计数，普通 spawn 定向也不能靠它筛出一个单位。
# 引擎行为（重要）
- 普通 size-0 的 spawn 定向不是技能，匹配到同职业或同怪物大类的多个单位时分别调用，`.apply_once true` 不能只留一个。
- 连锁切模式中，从 A 切 B 和从 B 切 A 是不同 Effect。分别加 `.apply_once true` 不能阻止第二次切换（迂回表第 214 条）。
- 群攻逐目标调用时，`true` 会阻止同名 Effect 在同一技能内反复生效。
- AOE 重复风险不只发生在 `performer_group` 等群体目标。检查重点是各次调用的最终受术者集合是否重叠；只要同一单位在多个调用轮次中再次成为受术者，就可能按 AOE 目标数重复承受 Effect。
- 若 AOE 有 N 个调用目标，而该 Effect 的最终目标为 `performer_group` 等群体，`.apply_once false` 会使整组单位各承受 N 次该 Effect；例如 4 个 AOE 目标会对全队执行 4 次，3 个目标会执行 3 次。
- `.target performer`、重叠群体映射，以及用于修饰同一施术者或同一次技能结果的 `.skill_instant true`，也可能让同一最终单位被每个 AOE 目标重复施加；典型表现是未写 `.apply_once true` 时，技能目标越多，当前技能获得的修正越强。
- 当这种重复会明显叠加，而当前用户没有明确说明是否应随 AOE 目标数增加时，必须先确认设计要求是整次技能一次还是每个目标一次，不能自行添加或省略 `.apply_once true`。
- 即使是单体技能，同名 Effect 被重复调用时，`true` 也会限制其生效次数；已观察到只生效一个。
- 同一次普通进攻中，饰品攻击、近战、远程、攻击暴击共用同名 Effect 的一次限制。false 则分别算每个入口的引用次数乘实际触发次数，再求和（第 294 条，专题 48）。
- 对 `.on_hit true .on_miss false` 的群攻 Effect，若第一个目标未命中而第二个目标命中，观察上第二个目标仍可触发；这提示计数点可能是首次实际生效，而非首次调用尝试，但该结论尚未完全确认。
- 上述命中/未命中观察不能直接推广到 `.chance` 失败、抗性失败或其他未生效原因。
- 会抑制同一次技能或调用流程内同名 Effect 的重复生效，不限于群攻；单体技能重复引用和饰品 Trigger 也可能受影响。
- 第一目标未命中时第二目标仍可触发。整合版 Effects!D13 另记 `target_enemy_rank` 首次站位不符也用掉次数，不要将未命中推及所有失败条件。
# 常见错误
- 只把 `apply_once` 理解为群攻专用字段。
- 在单体技能或饰品 Trigger 中重复引用同名 Effect，却忽略 `true` 可能将其去重。
- 把尚未确认的“首次实际生效”模型推广到概率、抗性或所有调用系统。
- 把它当成从多个目标中随机选择一个目标的工具。
- 只在 AOE Effect 指向群体时检查重复，遗漏 `.target performer`、最终目标集合重叠或 `.skill_instant true` 重复修饰同一施术者／同一次技能结果等按目标数叠加的情况。
- 在当前用户未说明整次技能一次还是每个目标一次时，擅自决定是否写 `.apply_once true`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:29`
```darkest
effect: .name "kill_self" .target "performer" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:33`
```darkest
effect: .name "kill_self_queued" .target "performer" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:387`
```darkest
effect: .name "Shuffle Self" .target "performer" .shuffletarget .chance 100%	.on_hit true .on_miss true .apply_once true .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A165:D165
- Oni 校对版 Effects!A146
- 整合版 Effects!D13 的站位筛选与专题 02 的首目标未命中对照，分别说明不同失败条件。 第 81 条 P1348/X1604。
- 原版实例可确认字段存在及常见写法；重复去重范围与命中顺序属于专项机制结论。
- 未完全确认部分已分别标记，不得作为所有调用系统的确定规则。
- 配置定位：`effects/base.effects.darkest:29`。
- 相关专题：[91-target_enemy_rank站位检测语义](../../Mechanics/91-target_enemy_rank站位检测语义.md)、[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[07-spawn定向](../../Mechanics/07-spawn定向.md)、[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)
