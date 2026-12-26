# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.cure_burn
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 原表将参数标为整数；官方 Effect 使用 `.cure_burn 1`。
- 创作时使用 `1` 表示治愈燃烧；参数 `0` 的完整行为尚未确认，不要依赖。
# 固定值 / 参数候选
- 单个整数
# 语义
- `.cure_burn 1`：治愈目标身上的燃烧。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- Win64 Build 28385：英雄在未击杀攻击中给自己施加单阶段 `after_turn_attack` 型 AD（内部 `.queue false`），即使将 `.cure_burn 1` 列为首项完成效果，原生燃烧仍先结算。无硬减伤时，两次都扣 30 HP（13 点燃烧＋17 点 AD 真伤）。见[专题 17](../../Mechanics/17-Buff持续时间类型与实际清除.md#未击杀攻击中的燃烧actordot回合结束附魔与扣时)。
- 治愈燃烧不判定任何抗性。施术者持有的 `cure_burn_chance` 与本 Effect 的 `.chance` 直接加算；`amount: 1` 对应 100 个百分点。
- Win64 Build 28385，英雄按 End Turn：`turn_end_additional_effect_ids` 中的 `.cure_burn 1` 晚于原生燃烧，早于 `round` 或 `after_turn` 扣时。无硬减伤时先扣 13 HP，再清掉余下的 6 层。
- 官方只直接使用 `.cure_burn 1`；参数 `0` 是否与未写完全等效尚未确认。
- VS 插件诊断确认同一行 `.cure` 与 `.cure_burn` 同时出现时后写者生效；不据此推断专用 `.cure_bleed`、`.cure_poison` 与 `.cure_burn` 的组合。
# 常见错误
- 把治愈燃烧和清除流血、腐蚀当成同一个字段。
- 指望个人回合结束附魔中的治愈阻止这一跳已经结算的原生燃烧伤害。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:98`
```darkest
effect: .name "RW Backdraft Cure Burn" .target "target_enemy_rank" .clear_rank_target 1 .chance 100% .cure_burn 1 .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A73:D73
- 专题 17：Win64 Build 28385，分别核对英雄 End Turn 后的附魔治愈、同次未击杀攻击中的 AD 治愈。
- Fire’s Edge Modding Features 无夜译注表。
- 官方 Runaway Effect：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:98`。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:98`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[06-ActorDot](../../Mechanics/06-ActorDot.md)
