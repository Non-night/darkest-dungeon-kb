# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.curio
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 奇物互动用 `1`。整合版将它与 `.buff_source_type bsrc_curio` 的来源效果记为近似等价。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.curio 1` 标记奇物互动 Effect，常用来指定奇物来源。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 互动演出由 `.curio_result_type` 单独指定。
# 常见错误
- 用奇物结果动画决定实际出的战利品或交互效果。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1903`
```darkest
effect: .name "Altar Heal"  .target "performer" .curio_result_type "positive" .heal 15 .curio 1	.on_hit true .on_miss false	.queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1840`
```darkest
effect: .name "ConfessionBoothHealStress"  .target "performer" .curio_result_type "positive" .chance 100% .healstress 20 .curio 1  .on_hit true .on_miss false	.queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1861`
```darkest
effect: .name "PristineFountainHealStress" .target "performer" .curio_result_type "positive" .chance 100% .healstress 20	.curio 1  .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A102:D102
- Oni 校对版 Effects!A83
- 配置定位：`effects/base.effects.darkest:1831`。
- 相关专题：[15-Buff源与真驱散](../../Mechanics/15-Buff源与真驱散.md)
