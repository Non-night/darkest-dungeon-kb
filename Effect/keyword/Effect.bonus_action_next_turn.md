# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.bonus_action_next_turn
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数类型为字符布尔；使用 `true` 或 `false`。
- 与同一逻辑 Effect 的 `.initiative_change` 正整数配合；自身加动已有明确结论。第59条第三台Size-0在spawn中给英雄加动另经知识库编写者2026-11-03确认：理论上必定连续、实际机制不明、大多数情况可用；不能外推所有跨对象调用或全链安全。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 给自己加动时，`.bonus_action_next_turn true` 配合正整数 `.initiative_change`，让新增行动紧接当前行动，不受速度影响。
- 该行为可能等价于临时极大加速、加动后再清除加速，但这只是实现层面的推测。
- 参数为 `false` 时，当前推测等同于省略该字段。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 连动与普通加动分开。Duelist 用 `.initiative_change 1 .bonus_action_next_turn true` 给自己加动。已知战斗开始切模式的流程不允许使用这个连动开关。
# 常见错误
- 把旧称 `.bonus true` 原样当作字段。完整写法是 `.bonus_action_next_turn true`。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\duelist\effects\duelist.effects.darkest:65`
```darkest
effect: .name "Duelist Kill Bonus Action" 	.target "performer" .chance 100% .initiative_change 1 .bonus_action_next_turn true .on_hit true .on_miss false .queue true .requires_kill_target true
```

# 来源与可信度
- 整合版 Effects!A173:D173
- Fire’s Edge Modding Features 无夜译注表。
- 官方 Duelist Effect 注释与实例。
- 知识库编写者提供的本地配置实测补充。
- 知识库编写者2026-11-03确认第59条Size-0 spawn跨对象加动用途，并限定理论连续、机制不明、多数情况可用。
- 配置定位：`dlc/4964110_fires_edge/features/duelist/effects/duelist.effects.darkest:65`。
- 相关专题：[09-initiative行动点](../../Mechanics/09-initiative行动点.md)
