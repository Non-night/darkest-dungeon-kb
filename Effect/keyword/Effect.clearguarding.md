# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.clearguarding
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`。
- 只有参数为 `1` 时才清除目标作为守护者提供的守护；参数为 `0` 时等同于未填写该关键字。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.clearguarding 1`：清除当前 Effect 目标作为守护者提供的守护。
- `.clearguarding 0`：不产生清除效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- Win64 Build 28385 实测（G3）：老兵守护队友，再给自己独立施加 `bsrc_guard` 来源的最大生命值 +9999 Buff。对自己用 `.clearguarding 1` 解除了自己提供的守护，但没有驱散这个 Buff。
- 施加守护前应清理已有关系。施、受任一方已守护他人或正被守护时，技能检查方向见下条；不是一律要求对双方双清。群体清理方式未明，见 Mechanics/03-chance与抗性.md。
- 未强制过抗时，`.clearguarding 1` 不受 `.chance` 限制。
- 对跨侧守护的守护者使用 `.clearguarding 1` 无效；跨侧守护指怪物守护英雄或英雄守护怪物。
- “跨侧守护时无法从守护者追溯被守护者的守护源”是当前推测的原因，不是已确认的引擎实现细节。
- 受术者守护施术者时，技能中有 `.clearguarding 1` 即可通过防多重守护检查，无此字段的样本整技不执行但消耗回合。通过检查不等于实际清除；检查不校验清除目标或是否执行（第 98 条）。
- 若需要在技能命中/未命中语义有效的场合阻止清除，使用 `.on_hit false .on_miss false`；该写法可能产生红字报错。
- 在 actout、道具 Effect、spawn Effect 等 `.on_hit` / `.on_miss` 无意义的场合，双 false 或省略二者都不能阻止该清除。
- 知识库编写者2026-11-05补充：.guard 1、.clearguarded 1、.clearguarding 1通常不受自身.chance和effect_chance制约；但对该Effect声明.force_resist_type后，可由指定类型对应施加率及effect_chance制约是否生效，目标抗性按指定类型处理。既有概率豁免结论仅限未强制过抗时。
- 未强制过抗时，`.clearguarding 1` 会无视 `.chance` 限制；对跨侧守护的守护者无效，该原因目前仅为推测。
# 常见错误
- 将 `.clearguarding 0` 当作会清除守护。
- 认为 `.chance 0` 能阻止 `.clearguarding 1`。
- 认为 `.clearguarding 1` 能清除跨侧守护的守护者。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1468`
```darkest
effect: .name "Clear Guard Target" .target "target" .chance 100% .clearguarding 1 .clearguarded 1 .on_hit true .on_miss true .has_description false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1470`
```darkest
effect: .name "Clear Guard Self" .target "performer" .chance 100% .clearguarding 1 .clearguarded 1 .on_hit true .on_miss true .has_description false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1469`
```darkest
effect: .name "Clear Guard Performer" .target "performer" .chance 100% .clearguarding 1 .clearguarded 1 .on_hit true .on_miss true .has_description false
```

# 来源与可信度
- 整合版 Effects!A97:D97
- Oni 校对版 Effects!A78
- 知识库编写者 2026-12-20 实机测试（Win64 Build 28385），见 `guard_tests_20261220` G3。
- 原版 Effect：`DarkestDungeon\effects\base.effects.darkest:1468-1470`。
- 知识库编写者补充的 `.clearguarding` 参数语义及跨侧守护边界说明。
- 配置定位：`effects/base.effects.darkest:622`。
- 相关专题：[15-Buff源与真驱散](../../Mechanics/15-Buff源与真驱散.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[03-chance与抗性](../../Mechanics/03-chance与抗性.md)
