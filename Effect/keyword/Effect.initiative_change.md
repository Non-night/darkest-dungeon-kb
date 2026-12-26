# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.initiative_change
# 分类
扩展/专项字段
# 参数类型
一个行动点增减值
# 参数约束
- 超出本轮余额的扣动不会预扣下一轮。自己的回合需要紧接行动时，同一 Effect 配正整数和 `.bonus_action_next_turn true`。
# 固定值 / 参数候选
- 一个行动点增减值
# 语义
- 改变本轮剩余行动点。正数加动，负数扣动。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 倒扣位置不同，结算不同。ET28（Win64 Build 28385）：友方自身技能正常结束，单阶段 `after_turn_friendly` 型 AD 的完成效果内倒扣，不阻止个人回合结束附魔结算。ET26、ET27（游戏 Build 未单独核实）：不结束回合的技能内扣光行动点，燃烧不结算、不衰减，回合结束附魔不触发；两个回合结束附魔各配置治疗和倒扣，未见相互阻断。三组倒扣均写 `.initiative_change -9 .queue true`，见[专题 09](../../Mechanics/09-initiative行动点.md#倒扣回合与个人回合结束附魔)。
- 不结束回合的技能若把行动点扣光，可强制转交行动权并跳过通常的 Buff 持续时间扣减。
- 第 170 条先给自灭 size0 加动、再让英雄自扣 1 动的对照有强制收尾和扣掉原有额外行动的副作用；不能用来保证后续行动不再错位。见专题 09。
- 第 203 条战斗外给英雄加动能显示，下一战开始即清空，再正常配发行动点。
- 正数增加行动、负数移除行动；未写 `.bonus_action_next_turn true` 的加动绝不重排行动序列；写了时重排是机制行为而非风险，单纯扣除行动在initiative层面不引起重排。
- 在反击、spawn等回合外流程中改动行动点须核对具体条件；第59条扣加回合链、bonus_action_next_turn连续行动与Buff/流血/腐蚀/act_out/燃烧边界见机制09。
# 常见错误
- 把旧称 `.bonus true` 原样当作字段。完整写法是 `.bonus_action_next_turn true`。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:548`
```darkest
effect: .name test_initiative_add 		.target target .chance 100% .initiative_change 1 .on_hit true .on_miss true .queue true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\duelist\effects\duelist.effects.darkest:65`
```darkest
effect: .name "Duelist Kill Bonus Action" 	.target "performer" .chance 100% .initiative_change 1 .bonus_action_next_turn true .on_hit true .on_miss false .queue true .requires_kill_target true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:549`
```darkest
effect: .name test_initiative_remove 	.target target .chance 100% .initiative_change -1 .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A171:D171
- Oni 校对版 Effects!A152
- 整合版 Effects!C171 与专题 09。 另见 ET26–ET28 三组实机观察。
- 配置定位：`dlc/4964110_fires_edge/features/duelist/effects/duelist.effects.darkest:65`。
- 相关专题：[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[09-initiative行动点](../../Mechanics/09-initiative行动点.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
