# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.is_in_inventory
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 用于饰品 Trigger 所引用的 Effect；布尔值 `true` 或 `false`。默认值有争议：整合版写 `false`，无夜译注写 `true`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- **背包触发条件待测。** 轮次结束 `round_end_additional_effects` 的新旧结论冲突，尤其要重测显式 `false` 能否阻止背包触发。省略、显式 `false` 和显式 `true` 必须分开看。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 2026-12-11 轮末旧测：省略和显式 `false` 的背包组 30/30 出现标记，装备组自身 Buff 配对也生效；单条 `true` 仅背包组出现标记。此组需重做，不作现行定论。
- 复测范围仅为轮次结束及 2026-11-05 新增的移动技能、任务开始、战斗开始、个人回合开始。战斗胜利暂不排测。见[专题 48 的冲突与对照方案](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md#饰品轮次结束-trigger-的-is_in_inventory)。
- 如只需装备时的轮末效果，可用饰品静态 Buff 的 `round_end_additional_effect_ids`；这是独立的附魔入口。
# 常见错误
- 把显式 `false` 当成可靠的「仅装备触发」开关，或把旧测的「轮末背包必触发」推广到其他 Trigger。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:126`
```darkest
effect: .name "On Round End If in Inventory Random Monster Burn"  .target "target_enemy_random" .curio_result_type "positive" .chance 100% .dotBurn 2 .dot_irresistible true .is_in_inventory true .on_hit true .on_miss true .queue true .is_trigger_effect true .can_apply_on_death true
```

# 来源与可信度
- 整合版 2026.12.14 `Effects!A251:D251` 与 Fire’s Edge 无夜译注 `Effects!A18:B18`；旧 Trigger 见译注 `Trinkets!A18:B18、A21:B21`。
- 2026-12-11 知识库编写者轮末对照；2026-12-16 知识库编写者转述逍逍客实测并确认存在冲突。新增入口清单见新版文档 B117–B118。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:126`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)
