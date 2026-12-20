# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.apply_with_result
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数使用 `true` 或 `false`。
- AWR 仅指 `.apply_with_result true .queue false`；由于 `.queue` 默认是 `false`，省略 `.queue` 也可处于 AWR。
- `.queue true` 时 `.apply_with_result` 没有时序意义。
- 友方技能、友方技能饰品 Trigger 及友方技能附魔（friendly_additional_effect_ids）均无独立 AWR 时序；写 .apply_with_result true .queue false 视同普通 queue false，不是 Effect 不执行。知识库编写者2026-11-06明确补充。
- 反击在伤害、暴击等常规数值结算上属于特殊攻击技能，但不属于本机制所称的普通攻击技能，不能据此套用普通攻击技能的 AWR 分层。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `.apply_with_result true`：在普通攻击技能的 `queue false` 层之前进入 AWR 时序，社区简称 AWR。
- AWR 也称直伤前时序，但它不等同于 `skill_instant`。
# 作用范围
- 普通攻击技能本体可形成独立 AWR；反击技能本体不能。反击中的其他入口分别看下文。
- 普通攻击技能引用、攻击类饰品 Trigger、攻击类附魔和 `crit: .effects` 引用的 Effect 可按各自 `.apply_with_result`/`.queue` 设置进入对应层。
# 引擎行为（重要）
- 传送命中生效即结束战斗。先执行的 Effect 写 `.apply_with_result true .queue false`，普通 queue 层来不及。
- 反击里，饰品反击 Trigger 的易伤和 Info 暴击特效可走 AWR。攻击、近战、远程、攻击暴击附魔在满足条件时也可走 AWR，反击、反击暴击附魔则按普通 `queue false`。
- 怪物反击可能复制进攻技能的 AWR，施受双方对调，按反击命中判定。专属模式差分可规避，行动点例外见专题 04。
- 饰品 was_hit 系列受击 Trigger 的直接 Effect 固定在攻击者技能 queue false 之后、queue true 之前；其 queue 无意义，AWR 不能让它提前到本次直伤之前。其他非技能类 Trigger／附魔按各自专项结论，不由此一概认定 queue 无效。
- AWR 层内部的来源顺序为：技能 AWR → 攻击类饰品 Trigger AWR → 暴击特效 AWR；不据此为其他 Trigger／附魔建立 AWR 层。
- 相同时序中的多个 Effect 通常按引用书写顺序生效。
- AOE 会先依次完成每个目标的全部 AWR，再进入所有目标的 queue false，随后才进入 queue true。
- spawn、hp_reaction 等后续机制不能仅凭自身填写 AWR 就无条件倒流到触发它们的 Effect 之前。
- 选定攻击目标时，精准/闪避、伤害/防御、暴击/被暴击等主要面板计算已经完成；AWR 中才施加普通攻击、伤害或暴击 Buff 通常无法修改本次预计算。
- 目标的 `damage_received_percent` 易伤/硬减伤乘区在 AWR 后参与直伤，因此 AWR 中给目标施加临时易伤可以修改本次直伤。详见 `Mechanics/32-伤害公式与AWR易伤.md`。
- 普通攻击技能用 `.apply_with_result true .queue false` 进入 AWR。`queue true`、友方技能和反击技能本体不提供该时序。
- AOE 会先对全部目标结算 AWR，再进入 queue false。
# 常见错误
- 在 `.queue true`、友方技能或反击技能本体中期待 `.apply_with_result true` 产生 AWR。
- 把 AWR 解释成任意调用环境都能使用的通用提前结算字段。
- 把 AWR 与 `skill_instant` 视为同一机制。
- 忽略 AOE 按时序层分批遍历目标。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:35`
```darkest
effect: .name "kill_target" .target "target" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue false .apply_with_result true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2084`
```darkest
effect: .name "Clear Enemy Rank Target With Result" .target "performer" .chance 100% .clear_rank_target 1234 .on_hit true .on_miss true .apply_with_result true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:31`
```darkest
effect: .name "kill_performer_group_other" .target "performer_group_other" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue false .apply_with_result true
```

# 来源与可信度
- 整合版 Effects!A170:D170
- Oni 校对版 Effects!A151
- 迂回表第 220、282、283、295、305、306 条及 2026-11-11 反击附魔更正。 第 137 条 P2093–2098。
- 原版 `DarkestDungeon\effects\base.effects.darkest:2084` 展示省略 `.queue` 的 `.apply_with_result true`，结合 `.queue` 默认值可判定其处于 AWR。
- 适用范围与完整来源次序属于专项时序结论。
- 配置定位：`effects/base.effects.darkest:31`。
- 相关专题：[04-queue与AWR](../../Mechanics/04-queue与AWR.md)、[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[92-附魔自附魔时序与 AWR 边界](../../Mechanics/92-附魔自附魔时序与%20AWR%20边界.md)、[82-单房间副本传送与原地重返战斗](../../Mechanics/82-单房间副本传送与原地重返战斗.md)、[32-伤害公式与AWR易伤](../../Mechanics/32-伤害公式与AWR易伤.md)
