# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.pull
# 分类
扩展/专项字段
# 参数类型
单个数值（整数、小数或带 `%` 的数值）
# 参数约束
- 参数为数值；可按已知实例使用整数、小数或带 `%` 的数值形式，但实际位移格数的非整数边界行为尚未确认。
- 有效拉前 Effect 通常同时写 `.can_apply_on_death true`，以避免相关红字报错。
# 固定值 / 参数候选
- 单个数值（整数、小数或带 `%` 的数值）
# 语义
- `.pull <number>`：对目标施加拉前，数值表示拉前格数。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 在 AWR 和 `queue false` 中，理论成功判定遵循严格书写顺序；实际位移暂存到 `queue false` 结束、`queue true` 开始前。
- 同一时序中多个理论成功的推拉只有严格书写顺序最后一个实际生效；被抵抗的推拉不占候选。
- `queue true` 中位于该层末尾，且写法会产生红字报错；不要作为安全常规实现。
- 与 `.immobilize` 同层时定身先于拉前；定身阻止拉前会错误拉前目标向前相邻的有效单位。
- 详见：[queue、AWR 与暴击特效时序](../../Mechanics/04-queue与AWR.md)。
- 拉前在 AWR 与 `queue false` 按严格书写顺序判定是否理论成功，但实际位移暂存；同层多个理论成功的推拉只有最后一个实际生效。
- `queue true` 的拉前位于该层末尾且会红字报错；不得作为安全常规写法。
- 同层定身总先于拉前；定身阻止拉前会错误拉前目标前方相邻单位。
# 常见错误
- 在同一层先写位移再写定身，期望先移动。定身优先，甚至可能误移相邻单位。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:69`
```darkest
effect: .name "Pull 2A" .target "target" .pull 2 	.chance 100%	.on_hit true .on_miss false .can_apply_on_death true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:52`
```darkest
effect: .name "RW Ransack Pull" .target "target" .pull 1 .chance 100% .on_hit true .on_miss false .can_apply_on_death true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:117`
```darkest
effect: .name "Castellan Pull 1" .target "target" .pull 2 	.chance 100%	.on_hit true .on_miss false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A105:D105
- Oni 校对版 Effects!A86
- 配置定位：`effects/base.effects.darkest:13`。
- 相关专题：[04-queue与AWR](../../Mechanics/04-queue与AWR.md)
