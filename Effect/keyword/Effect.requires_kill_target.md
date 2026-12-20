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
- 参数类型为字符布尔；使用 `true` 或 `false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 参数为 `true` 时启用击杀目标条件；参数为 `false` 时不启用该条件。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 知识库编写者于2026-10-08确认：英雄攻击技能中，该 Effect 发生前技能目标因普通直伤或真伤被击杀，均满足这项条件；不要求该 Effect 亲自击杀。
- 知识库编写者另行确认：因真伤死亡的怪物不会触发英雄击杀 Trigger，也不参与流血/腐蚀 DOT 的最后成功施加者击杀 Trigger 归属；燃烧致死同样不会触发击杀 Trigger。
- 该结论只覆盖英雄攻击技能引用场景；怪物使用、友方技能使用和非技能位置调用尚未测试。
- 击杀普通尸体不满足这项条件；大型尸体和特殊 corpse 类型另待确认。饰品击杀 Trigger 的尸体观察配置未明，见专题 48。
# 常见错误
- 用配置不明的尸体击杀 Trigger 观察推断普通尸体也能满足本条件。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\duelist\effects\duelist.effects.darkest:65`
```darkest
effect: .name "Duelist Kill Bonus Action" 	.target "performer" .chance 100% .initiative_change 1 .bonus_action_next_turn true .on_hit true .on_miss false .queue true .requires_kill_target true
```

# 来源与可信度
- 整合版 Effects!A254:D254 D297
- Fire’s Edge Modding Features 无夜译注表。
- 知识库编写者2026-10-08补充的英雄攻击技能实测边界。
- 知识库编写者补充的尸体边界结论。
- 配置定位：`dlc/4964110_fires_edge/features/duelist/effects/duelist.effects.darkest:65`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
