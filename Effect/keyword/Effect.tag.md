# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.tag
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 只写 `.name`、`.target`、`.on_hit`、`.on_miss` 而不写任何效果字段会发生什么，目前未知，不得据此断言 `.tag 0` 是构造占位 Effect 的必需字段。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.tag 1` 给目标施加 Effect 型标记。默认不过减益抗性，强制过减益抗性时会计算减益施加率和目标减益抗性。
- `.tag 0` 不施加标记。已知用例中也未观察到它让技能获得标记功能。
- 可将 `.tag 0` 用作一条不产生实际效果的占位字段，但这不是无报错的空操作。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 第 125 条：直接写 `.duration 0` 的标记显示 0 回合。自施到本回合结束，对他人到其回合开始；跨整轮未消失的也会移除。
- 当含 `.tag 0` 的占位 Effect 被实际引用时，会产生红字报错。调试时曾用这类红字检查重启后 size0 生命反馈是否被意外触发。
- 知识库编写者2026-11-06明确补充：对Effect型标记声明强制过减益抗性，可使其像Buff型标记一样经过减益施加率与减益抗性判定，同时仍受‘无法被标记’干涉；Buff型标记则不受‘无法被标记’干涉。
- `.tag 0` 可作为 size0Spawner 的无影响 sentinel 占位选择：它不施加标记，但实际引用时可能产生红字；不能把它描述成完全无诊断输出的空操作。
# 常见错误
- 用 `.tag 0` 清标记。清除目标标记用 `.untag 1`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:368`
```darkest
effect: .name "Mark performer" .target "performer" .chance 100%	.tag 1  .duration 4 .on_hit true .on_miss true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:366`
```darkest
effect: .name "Mark Target"	.target "target" .curio_result_type "positive" .chance 100%	.tag 1  .duration 3	.on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:728`
```darkest
effect: .name "BH Minor Mark"	.target "target" .curio_result_type "positive" .chance 100%	.tag 1  .duration 2	.on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A77:D77
- Oni 校对版 Effects!A59
- 第 125 条原表对照；普通 Buff 更新。
- 配置定位：`effects/base.effects.darkest:249`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
