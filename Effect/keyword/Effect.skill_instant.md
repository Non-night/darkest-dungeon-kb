# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.skill_instant
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`。
- `true` 时 `.target` 绝对不得为 `target` 或 `target_enemy_group`；该组合会使游戏立即崩溃。
- 既有资料还把 `target_group`、`target_group_other` 列为 `.skill_instant true` 的不安全目标；在其边界得到进一步确认前同样禁止使用。
- 常规用法可省略 `.chance` 或写 `100%`。低于 `100%` 会报红并按 `100%` 处理；高于 `100%` 可让治疗等效果也在点击时执行，注意按键记忆与重复。
- 默认 `bsrc_instantSkill` 来源的 Buff 会在 Update 时清除；若设计要求长效存在，可用 `.buff_source_type` 覆盖为非该来源，例如 `.skill_instant true .buff_source_type bsrc_skill`，但必须核对残留、重复施加和清理。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true`：常规用法提前施加 Buff，实际释放时到该 Effect 的执行位置再次施加；不等于同条 Effect 的其他内容也一律提前。第 301 条不写概率时点击有 BuffFX，治疗仍在施放时发生。
- `false`：不启用 skill_instant 的即时执行；该 Effect 仍可按普通引用时序执行。
- 知识库编写者补充：自定义文本有时使用 `skill_instant` 来避免自动渲染“增益自身”等通用目标描述，使界面主要显示自定义文本；这是文本演出技巧，不是通用条件开关。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 点击语音显式改源时，可按本技能设 `skill` 条件并在失活时移除，交替改选会清理旧 Buff。不是连续点击同一按钮的重播保证；与施法语音并用的版本限制见专题 76（第 43、299 条）。
- 常规 `.skill_instant true` 经 `.buff_ids` 施加的 Buff 是例外：即使 `.on_hit false .on_miss false` 仍施加。仅限该入口，见专题 35、第 309 条。
- 反击直伤可吃即时增益。第 280 条多次反击时存档可见两组，但每击只算一层。默认来源第二次施加可能随选中记忆残留很久，清除时点见专题 35。当前行动者自施时，显式 `.duration 1 .buff_duration_type after_turn` 或 `.duration 1 .buff_duration_type round`，未受时长修正时在本次个人回合结束清除。
- 让 AI 实际调用无动画翻页技能会卡死回合。带无动画切换的英雄技能必须排除 AI 选用（`combat_skill:` 写 `.ai_valid false`），用移动技能承载脱战返回也一样。此字段不阻止 `.battle_complete_combat_skill_id` 的脱战调用。
- 官方 AI 通常不选官方移动；当前站位没有其他可用技能或移动写了 `.is_continue_turn true` 时仍可能选用，已有被魅惑后无限移动的案例。知识库编写者 2026-11-28 更正了 11-03 的绝对说法。槽位与字段适用范围见专题 61。
- 旧版心控迂回：改为调用虚拟道具切换模式。原表观察到一次 item 越界黑屏，未观察到其他副作用；这个办法不解决自主行动卡死。见迂回表第 38 条 P944–946/X1102–1104、第 58 条 P1177/X1379，知识库编写者 2026-11-03 确认。
- 点击就切模式的翻页不算释放技能，不触发依赖释放的饰品、附魔、ActorDot 或 `.per_battle_limit`。保留按下状态且随后实际释放则另算。见专题 76 和第 38、42 条。
- 第 38 条 P937/X1095 的己方全体是 `.target performer_group`：原测报错但未崩溃。不能推广到其他群体目标。
- 第 301 条 P5903–5917 的友方治疗例：`.chance 101%` 时重启后首次点击治疗两次，之后改选再点一次。次回合按键记忆造成的额外执行可由施放后切模式避免。不要把它当作每次点击的固定次数。
- `.skill_instant true` 引出的 Buff 默认属于 `bsrc_instantSkill` 源；改选技能可清除前一项。
- 显式改源（例如 `.skill_instant true .buff_source_type bsrc_skill`）后，首次点击重复施加可能使 Buff 堆叠。首次点击阶段的重复，与选择、释放各一次是两件事。
- 默认来源适合覆盖当前技能处理期间的 Buff。若只想改变其中一步结算，应在那一步前施加、随后清除，不能只等 Update。
- `bsrc_instantSkill` 的 Update 清除优先于长期持续时间设计；若覆盖为非该来源则不适用这条默认清除，但仍需核对首次点击双重施加、长期残留和清理。
- 使用该字段隐藏自动目标描述时，仍须遵守目标崩溃、两次施加、AOE 重复和生命周期限制；仅需自定义文本可直接考虑 `.description_tooltip_id`。
- AOE 会按每个技能目标调用 Effect。若 `.skill_instant true` 用于修饰同一个施术者或同一次技能结果，而未写 `.apply_once true`，该 Effect 可能随每个 AOE 目标重复施加，使目标越多、当前技能获得的修正越强。
- 上述风险并不表示 AOE 中的 `.skill_instant` 一律必须写 `.apply_once true`：若设计明确要求随目标数叠加，可以保留重复；若要求整次技能只修饰一次，通常应考虑 `.apply_once true`；设计未说明且会明显改变强度时必须先询问当前用户。
- 进攻技能默认源 Buff 的第一次施加到攻击者首次直伤计算完成为止，早于 AWR。第二次到实际引用位置才施加，不固定为 AWR，要先于被修饰的 Effect 执行。见第 179、301 条。
- AOE 重复按目标去重与点击重复是两件事，见 Mechanics/02-target与群攻重复.md。
# 常见错误
- 将 `.skill_instant true` 与 `.target "target"` 或 `.target "target_enemy_group"` 写在同一条 Effect。
- 把第二次施加固定解释为 AWR，或用 `.skill_instant true` 实现只应影响某一步结算的瞬时效果。
- 给需要存在超过 1 回合的 Buff 使用默认 `bsrc_instantSkill` 来源的 `.skill_instant true`；若有明确设计需求，可用 `.buff_source_type` 覆盖为非 `bsrc_instantSkill` 来源，但必须单独核对残留、重复施加、首次点击双重施加风险和清理。
- 在 AOE 中用 `.skill_instant true` 修饰同一施术者或同一次技能结果，却未检查各目标调用是否会重复叠加，也未在设计不明确时询问是否需要 `.apply_once true`。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:56`
```darkest
effect: .name "RW Ransack ACC Stealthed" .target "performer" .skill_instant true .chance 100% .buff_ids rw_acc_stealthed .on_hit true .on_miss false
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:451`
```darkest
effect: .name "Stake Vampire Damage 1" .target "performer" .skill_instant true .buff_ids fanatic_crit_chance_buff .on_hit true .on_miss false .queue false
```
- 官方 DLC `702540_shieldbreaker`：`DarkestDungeon\dlc\702540_shieldbreaker\effects\shieldbreaker.effects.darkest:29`
```darkest
effect: .name "SB Crit Guarded 1" .target "performer" .skill_instant true .chance 100% .buff_ids "sb_kill_guarded_buff_crit_1" .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A175:D175 D309
- Oni 校对版 Effects!A155
- 官方移动与 AI：知识库编写者 2026-11-28 更正。脱战返回：岩姐核验，按来源对话时最新官方未修改 64 位在线版，未注明数值构建号。旧英雄的无限移动案例未注明版本。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:56`。
- 相关专题：[61-官方移动按钮与技能定义组合](../../Mechanics/61-官方移动按钮与技能定义组合.md)、[76-无动画友方技能与skill-instant限制](../../Mechanics/76-无动画友方技能与skill-instant限制.md)、[72-skill-rule时效与全场范围](../../Mechanics/72-skill-rule时效与全场范围.md)、[35-Effect条件简写与目标最小化](../../Mechanics/35-Effect条件简写与目标最小化.md)、[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)、[25-瞬时效果、正负相抵与二段驱散](../../Mechanics/25-瞬时效果、正负相抵与二段驱散.md)、[03-chance与抗性](../../Mechanics/03-chance与抗性.md)
