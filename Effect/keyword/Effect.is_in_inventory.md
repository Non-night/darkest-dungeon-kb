# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.is_in_inventory
# 分类
扩展/专项字段
# 参数类型
字符布尔（合法值：`true`、`false`）
# 参数约束
- 参数类型为字符布尔；使用 `true` 或 `false`；用于饰品 Trigger 引用的 Effect。默认值为 `false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 饰品轮次结束 Trigger（`round_end_additional_effects`）：`true` 只在副本背包中触发，装备时不触发。
- 同一入口写 `false` 或省略时，背包中和装备时均能触发；不能用 `false` 限定为仅装备触发。
# 作用范围
- Effect 定义行；实际作用对象由调用方目标与 `.target` 等字段共同决定。
- 可能被技能、饰品触发器、ActorDot、spawn、hp_reaction、奇物等系统引用。
# 引擎行为（重要）
- 原版确认：游戏本体或官方 DLC 的 effect 定义直接使用该字段。
- 2026-12-11 知识库编写者实测。要限制饰品轮次结束 Effect 仅在装备时触发，可用饰品静态 Buff 的 `round_end_additional_effect_ids`。详见[测试过程](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md#饰品轮次结束-trigger-的-is_in_inventory)。
# 常见错误
- 把字段已收录或格式看似正确误当成“引擎行为已验证”。
- 忽略调用方目标、queue、apply_once、死亡/回合外时序等上下文。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:126`
```darkest
effect: .name "On Round End If in Inventory Random Monster Burn"  .target "target_enemy_random" .curio_result_type "positive" .chance 100% .dotBurn 2 .dot_irresistible true .is_in_inventory true .on_hit true .on_miss true .queue true .is_trigger_effect true .can_apply_on_death true
```

# 来源与可信度
- 案例优先级：已找到游戏本体/官方 DLC 实例，因此未混入任何 Mod 案例。
- Fire’s Edge Modding Features 无夜译注表（原写法来源；行为以轮末对照实测为准）。
- 可信度原则：本词条已有原版配置直接实例，可确认字段存在及示例写法；已收录的明确行为结论可直接作为创作依据，不要求重复测试。未确认或未知边界仍应避免依赖，必要时再针对性验证。
