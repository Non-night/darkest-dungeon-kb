# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.kill_enemy_types
# 分类
扩展/专项字段
# 参数类型
一个 enemy_type ID
# 参数约束
- 只处理最终目标中类型匹配的单位。清尸体可配 `.target target_group .kill_enemy_types corpse`。
# 固定值 / 参数候选
- 一个 enemy_type ID
# 语义
- `.kill_enemy_types <enemy_type>`：尝试处理该 Effect 的最终目标，但只对匹配指定 `enemy_type` 的目标生效。
- 该字段本身不提供群体目标，也不会自动扫描并处理目标群体；最终范围由同一 Effect 的 `.target` 和调用方目标决定。
- `.target target` 时只检查当前 Effect 目标；需要处理多个单位时，必须由 `.target target_group`、多次调用或其他已确认的目标映射提供多个最终目标。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 触发击杀型 AD 须在技能范围内。普通 `queue false` 或更早可触发，`queue true` 不触发。
- 第 237 条的零血不死样本即使播放了死亡演出也未真正死亡；不结束回合的英雄道具还会使目标在下一次 Update 前不能选中。28385 对无 death_class 的处理不能直接套到它。见专题 10、83。
- 报告所列 Win64 Build 28385 与旧 Win32 V0 在强杀标志及同步死亡处理上存在差异，不能与 kill 1 处处等同。[高度可信] Win64 Build 28385／旧 Win32 V0；详见 Mechanics/83-Captor容器捕获崩溃边界.md。
- 可用于 size-0 自灭；与最后一杀、击杀型 ActorDot 的时序需要一并考虑。
- 知识库编写者补充：在没有确认该 Effect 在当前调用环境失效或不适用时，size-0 善后默认优先使用匹配实际 enemy_type 的 `.kill_enemy_types`，不要默认改用 `.kill 1`。
- 迂回表第 237 条：.can_die_from_damage false 的零血不死怪物不能靠此字段真正消灭；零血不死的满容器还有崩溃风险。`kill_enemy_types` 不自带对群范围；它只作用于该 Effect 的最终目标，是否为群体由 `.target` 决定。
# 常见错误
- 未核对最终目标与零血不死特例就把处决和真伤等同。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1944`
```darkest
effect: .name "clear_corpses" .target "target_group" .chance 100% .kill_enemy_types corpse .on_hit true .on_miss false .queue false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A129:D129
- Oni 校对版 Effects!A110
- 原版 effects/base.effects.darkest:1944。迂回表第 275 条。
- 配置定位：`effects/base.effects.darkest:1944`。
- 相关专题：[10-最后一杀与非直伤击杀](../../Mechanics/10-最后一杀与非直伤击杀.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[83-Captor容器捕获崩溃边界](../../Mechanics/83-Captor容器捕获崩溃边界.md)
