# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.requires_kill_target
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 使用 `true` 或 `false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true` 要求原技能目标在这条 Effect 执行前已被击杀；`false` 不要求击杀。
# 作用范围
- 英雄攻击技能。`.target performer` 可把效果给施术者，但击杀条件检查的仍是原技能目标。
# 引擎行为（重要）
- 知识库编写者于 2026-10-08 确认：英雄攻击技能中，普通直伤或真伤击杀原目标均可，不要求这条 Effect 亲自击杀。其他生效条件仍须满足。
- 真伤致死不触发英雄的饰品击杀 Trigger，也不参与流血／腐蚀 DOT 最后成功施加者的击杀归属。燃烧致死同样不触发该 Trigger。
- 怪物施术、友方技能和非技能调用的通用判定尚未确认。
- 击杀原版小尸体（如 `corpse_A`）不满足此条件。这个特例不指整个 `corpse` 种族。大型尸体及其他同种族怪物是否满足条件尚未确认。
- 决斗家「赐死」五级均用 `Duelist Kill Bonus Action` 检查原技能目标，`.target performer` 把额外行动给决斗家。
- 饰品击杀 Trigger 的尸体观察配置未明，见专题 48。攻击附魔有 `.queue true` 刷新技能次数的成功案例，不能据此推定 Buff 击杀附魔也会触发。
# 常见错误
- 把原版小尸体的特例扩大到整个 `corpse` 种族，或仅凭同为一格就当作原版小尸体。
- 用配置不明的饰品击杀 Trigger 观察推断原版小尸体也能满足本条件。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\duelist\effects\duelist.effects.darkest:65`
```darkest
effect: .name "Duelist Kill Bonus Action" 	.target "performer" .chance 100% .initiative_change 1 .bonus_action_next_turn true .on_hit true .on_miss false .queue true .requires_kill_target true
```

# 来源与可信度
- Fire’s Edge Modding Features `Effects!B23`；无夜译注 `Effects!C23`、整合版 2026.12.14 `Effects!D254`。饰品入口另见专题 19（D297）。
- 知识库编写者 2026-10-08 补充英雄攻击技能实测边界；2026-12-21 澄清原版小尸体特例的范围。原版小尸体的原测试游戏 Build 未核实。
- 配置定位：`dlc/4964110_fires_edge/features/duelist/effects/duelist.effects.darkest:65`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)
