# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.queue
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数使用 `true` 或 `false`；省略 `.queue` 时默认为 `false`。
- 下述相对分层仅用于技能自身及攻击类／友方技能类 Trigger 和附魔；其他 Trigger／附魔不在其列，须查各自专项时序。友方技能类没有独立 AWR。size-0 的 `spawn: .effects` 直接调用沿用召唤实际发生的时序，被引用 Effect 自身的 `.queue` 不参与分层。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `.queue false`：技能的靠前常规时序，可近似理解为与技能动画同时发生。
- `.queue true`：技能的靠后时序，可近似理解为等待技能动画结束后发生。
# 作用范围
- 可区分技能 Effect、攻击类／友方技能类饰品 Trigger Effect、对应技能类附魔及暴击特效的靠前/靠后结算层；不是所有 Trigger／附魔的通用层次。
- AWR 是攻击技能中位于普通 `queue false` 之前的独立子时序，详见 `.apply_with_result`。
# 引擎行为（重要）
- 反击技能本体的两个普通 queue 有先后。原表第 220 条同为 queue true 的观测与小结矛盾，不靠这两个来源的先后来保证清理。
- 饰品 was_hit 系列受击 Trigger 的直接 Effect 固定在攻击者技能 queue false 之后、queue true 之前；其 queue 无意义，AWR 不能让它提前到本次直伤之前。其他非技能类 Trigger／附魔按各自专项结论，不由此一概认定 queue 无效。
- 普通攻击技能的技能类主干顺序（此处饰品 Trigger 仅指攻击类，不含受击、击杀、阵亡等）为：技能 AWR → 饰品 Trigger AWR → 暴击特效 AWR → 技能 queue false → 饰品 Trigger queue false → 暴击特效 queue false → 技能 queue true → 饰品 Trigger queue true → 暴击特效 queue true → 对应 ActorDot。暴击特效层仅在发生暴击时存在，ActorDot 层仅在单位携带对应类型 AD 时存在。
- 相同时序、相同来源中的多个 Effect，通常按调用位置的引用书写顺序生效。
- 大时序优先于引用书写顺序：只有处于同一大时序、同一来源的 Effect 才能通常按从左到右的严格顺序推理；列表中写在前面的 `queue true` 仍晚于写在后面的普通 `queue false`。
- 知识库编写者于2026-11-07转述外部来源作者无夜的攻击技能实测：同一目标的两个 Effect 都为 `queue true` 时，先眩晕后迷乱正常，先迷乱后眩晕会回合卡死；将迷乱改为 `queue false`、眩晕保持 `queue true` 时，本次直接技能 Effect 测试正常。
- Win64 Build 28385 单机中，queue false 迷乱接 queue true 眩晕的不卡死对照限于普通怪物且迷乱飘字未被前序飘字阻塞。英雄目标及前序飘字占位均有卡死风险。AWR 攻击附魔若要求 dazed，目标必须在 AWR 检查时已迷乱，详见机制专题 19。
- 存在“前置 Effect 建立状态／Buff／标记，后续 Effect 读取、消费或清除”的依赖链时，必须先验证两者的大时序，再检查同层书写顺序。例如眩晕在 `queue true`、依赖新眩晕的减闪避在 `queue false` 时，减闪避会先检查，不能读取本技能稍后施加的眩晕。
- AOE 会先按目标站位从前到后结算整个 AWR 层，再按相同目标顺序结算 queue false 层，最后结算 queue true 层；不会先把某一目标的全部时序一次结完。
- 上述动画描述不是精确帧级时钟，实际表现可能随技能动画长度变化；部分非技能调用位置没有可用的 queue 时序意义。
- queue false 中的减压、加压或真伤跳字各自会显示为同类 Effect 最终数值的合计；这只合并视觉 Popup，不合并各 Effect 的独立结算。
- 过抗类 Effect 的 Pop 当前仅观察到相同概率可能共用、不同概率可能分开；未确认其是否适用于所有 Pop 类型或时序。
- `.queue` 默认值为 `false`；false 通常与技能动画同时表现，true 通常在技能动画结束后表现。
- 攻击技能按 AWR、queue false、queue true 分层，并在每层内依次处理技能、饰品 Trigger、暴击特效。
- 技能 Effect 的依赖链必须先检查大时序，再检查同层书写顺序；较晚层的 Effect 即使写在列表前面，也不会早于较早层执行。
# 常见错误
- 认为省略 `.queue` 会使用不确定时序；其默认值已确认为 `false`。
- 把 `queue false` 与 AWR 合并成同一个时序。
- 认为 AOE 会先完成第一个目标的 AWR、queue false、queue true，再处理第二个目标。
- 忽略技能、攻击类／友方技能类饰品 Trigger、暴击特效在适用时序层中的固定先后，或把此表推广到所有 Trigger／附魔。
- 只按 `.effect` 列表的书写顺序安排依赖链，忽略 AWR、普通 `queue false`、`queue true` 等大时序会先重排实际执行顺序。
- 把依赖新状态的 Effect 放在较早时序层、把建立状态的 Effect 放在较晚时序层，并误以为交换文本位置即可让后者先执行。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:29`
```darkest
effect: .name "kill_self" .target "performer" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:33`
```darkest
effect: .name "kill_self_queued" .target "performer" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:175`
```darkest
effect: .name "Stun 1" .target "target" .curio_result_type "negative" .chance 100% .stun 1	.on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A40:D40
- Oni 校对版 Effects!A27
- 原版 Effect 可确认 `.queue false`、`.queue true` 及省略 `.queue` 的实际写法。
- 技能、饰品 Trigger、暴击特效、AOE 与 ActorDot 的相对次序属于专项时序结论。
- 配置定位：`effects/base.effects.darkest:16`。
- 相关专题：[04-queue与AWR](../../Mechanics/04-queue与AWR.md)、[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[92-附魔自附魔时序与 AWR 边界](../../Mechanics/92-附魔自附魔时序与%20AWR%20边界.md)、[32-伤害公式与AWR易伤](../../Mechanics/32-伤害公式与AWR易伤.md)
