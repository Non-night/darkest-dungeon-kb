# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.on_miss
# 分类
核心流程
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`；省略时默认 `false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true`：攻击未命中时允许该 Effect 触发。
- `false`：攻击未命中时不触发该 Effect。
# 作用范围
- 主要用于攻击技能，以及同次攻击带出的饰品 Trigger 和附魔 Buff Effect。
# 引擎行为（重要）
- 常规 `.skill_instant true` 经 `.buff_ids` 施加的 Buff 是例外：即使 `.on_hit false .on_miss false` 仍施加。仅限该入口，见专题 35、第 309 条。
- 友方技能不会被闪避，常规 Effect 通常把 `.on_hit` 与 `.on_miss` 都写为 `true`。
- 当前观察认为友方技能双 false 会使 Effect 不触发；不要依赖双 false 执行友方技能效果。
# 常见错误
- 把省略当成 `true`，或不检查调用方是否真的有命中和未命中之分。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:57`
```darkest
effect: .name "Push 3D" .target "target" .push 3	.chance 130%	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:54`
```darkest
effect: .name "Push 3A" .target "target" .push 3 	.chance 100%	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:55`
```darkest
effect: .name "Push 3B" .target "target" .push 3 	.chance 110%	.on_hit true .on_miss false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A39:D39
- Oni 校对版 Effects!A26
- 配置定位：`effects/base.effects.darkest:13`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)
