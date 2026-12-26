# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.buff_duration_type
# 分类
Buff/战斗属性
# 参数类型
枚举，候选见下表
# 参数约束
- 两处字段共用 12 个名称：`round`、`combat_end`、`quest_end`、`quest_complete`、`quest_not_complete`、`activity_end`、`idle_start_town_visit`、`till_removed`、`none`、`before_turn`、`after_turn`、`after_round`。
- `none` 在 Effect 上不能实现半永久，改用 `till_removed`。旧答疑中的 `status` 不在两版字段表中。
- 与 `.duration` 配套决定 Effect 所施加 Buff 的持续时间。
# 固定值 / 参数候选
- `round`
- `combat_end`
- `quest_end`
- `quest_complete`
- `quest_not_complete`
- `activity_end`
- `idle_start_town_visit`
- `till_removed`
- `none`
- `before_turn`
- `after_turn`
- `after_round`
# 语义
- `.buff_duration_type <type>`：指定持续时间按哪一种事件扣减或保持。
# 作用范围
- Effect 通过 `.buff_ids` 引用 Buff 时，本字段会覆盖 Buff 定义中的 `duration_type`。
- 省略时先查 Buff 定义。具名普通 Buff 仅在 JSON 写非正时长、Effect 不指定计时的样本，实际回退到 `after_turn / 3`。
# 引擎行为（重要）
- 第 293 条的 `.buff_duration_type none .duration 1` 仍施加 Buff，显示和实际都只有 1 小回合；JSON 中的 none 配 duration 1 可半永久。
- 持续类型决定正常扣减事件；还要检查 `remove_if_not_active`、`remove_on_battle_complete` 的适用条件和 Buff 源的清除时机。
- 第 293 条：Effect 明写 none 按小回合；半永久用 till_removed。
- Effect 中填写该字段时，会覆盖被引用 Buff 定义中的 `duration_type`。
- [高度可信] 单机 Win64 Build 28385：英雄脱战时，若 Buff 实例实际 `duration_type` 为 `combat_end`，就跳过 `remove_on_battle_complete` 强制清除，写 `true` 也不提前删，与剩余场次无关。
# 常见错误
- 使用 12 个合法值以外的参数。
- 只按持续类型推算真实存续时间，忽略 Buff 自身移除参数和 Buff 源。
- 同时在 Effect 与 Buff 中定义持续类型，却误以为 Buff 定义优先。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:771`
```darkest
effect: .name "Crusader Bulwark Mark" .target "performer" .curio_result_type "positive" .chance 100% .tag 1 .duration 1 .buff_duration_type combat_end	.on_hit true .on_miss true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:765`
```darkest
effect: .name "Crusader Bulwark 1" .target "performer" .curio_result_type "positive" .chance 100% .duration 1 .buff_duration_type combat_end .combat_stat_buff 1 .protection_rating_add 20%	.on_hit true .on_miss true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:766`
```darkest
effect: .name "Crusader Bulwark 2" .target "performer" .curio_result_type "positive" .chance 100% .duration 1 .buff_duration_type combat_end .combat_stat_buff 1 .protection_rating_add 22%	.on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A112:D112
- Oni 校对版 Effects!A93
- 持续时间表与第 293 条 P5323–5352；省略时长的样本见专题 100 第 20 节。实际按场次计时的英雄 Buff 见专题 17。
- 配置定位：`effects/base.effects.darkest:765`。
- 相关专题：[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
