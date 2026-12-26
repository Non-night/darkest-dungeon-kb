# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.guard
# 分类
Buff/战斗属性
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`。
- 只有参数为 `1` 时才建立守护；参数为 `0` 时等同于未填写该关键字。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.guard 1`：建立守护。
- `.guard 0`：不产生守护效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- Win64 Build 28385 实测（G1）：用 `.swap_source_and_target true .guard 1` 让队友守护老兵后，老兵自身的 `has_buff` 填 `"guarded"` 无法探测该被守护状态。未测 `"guarding"` 或手写 `guarded` Buff。
- 第 125 条：直接写 `.duration 0` 时不显示回合数，所有目标的守护在施术者本回合结束时消失。不是 `after_round` 的来源例外。
- 概率守护示例：个人回合开始先清残留，再以 65% 获得持续至本回合结束的隐藏 Buff。由 Buff 的 `skill` 条件和 `attack_additional_effect_ids` 在指定攻击时调用守护，不是让 `.guard 1` 自己掷骰或每次施放重掷。见[概率守护](../../Mechanics/03-chance与抗性.md#概率守护先掷骰再按标记调用)。
- 施加守护前先清理已有守护／被守护关系（知识库编写者 2026-11-18）。不是要求双方一律双清。群体清理方式和各入口未清理的统一后果未知。
- 未强制过抗时，`.guard 1` 不受 `.chance` 限制。
- `.guard 1` 配 `after_round` 时，默认 `bsrc_guard` 源的被守护 Buff 不按整轮扣减；不另行清除时等效持续整战。改成 `bsrc_vampire` 或 `bsrc_item` 源实测会逐轮扣减。其他非默认源都能扣减是推测。无论来源，守护在脱战时解除；官方描述固定写“回合”，不能据此判断计时类型。迂回表第 292 条 P5304–5310、专题 17。
- 若需要在技能命中/未命中语义有效的场合阻止守护，使用 `.on_hit false .on_miss false`；该写法可能产生红字报错，但通常不会造成实质性问题。
- 在 actout、道具 Effect、spawn Effect 等 `.on_hit` / `.on_miss` 无意义的场合，双 false 或省略二者都不能阻止该守护。
- 迂回表第 97、98 条：技能含 `.guard 1` 且施术者或受术者任一方守护他人或正被守护时，技能检查相应清除字段。施术者守护受术者看 `.clearguarded 1`，受术者守护施术者看 `.clearguarding 1`。缺相应字段时样本整技不执行但消耗回合，虚假守护也受查。
- 检查只看字段是否存在，不看清除目标、概率或是否执行。未强制过抗时 `.chance 0%` 不能阻止清除，双 false 仅在技能命中门有效时有用。非技能入口不做这项整技检查。见 Mechanics/03-chance与抗性.md。
- 知识库编写者2026-11-05补充：.guard 1、.clearguarded 1、.clearguarding 1通常不受自身.chance和effect_chance制约；但对该Effect声明.force_resist_type后，可由指定类型对应施加率及effect_chance制约是否生效，目标抗性按指定类型处理。既有概率豁免结论仅限未强制过抗时。
- 未强制过抗时，`.guard 1` 会无视 `.chance` 限制；在命中/未命中语义有效的场合可用双 false 抑制，但在 actout、道具 Effect、spawn Effect 等场合双 false 无法抑制。
# 常见错误
- 将 `.guard 0` 当作会建立守护。
- 认为 `.chance 0` 能阻止 `.guard 1`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:377`
```darkest
effect: .name "Guard 1"  .target "target" .curio_result_type "positive" .guard 1 .on_hit true .on_miss true .duration 2
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:140`
```darkest
effect: .name "Steward Human Guard" .target "target"  .guard 1 .on_hit true .on_miss true .duration 3 .queue true
```
- 官方 DLC `702540_shieldbreaker`：`DarkestDungeon\dlc\702540_shieldbreaker\effects\shieldbreaker.effects.darkest:87`
```darkest
effect: .name "Snake Guard 1"  .target "target" .curio_result_type "positive" .guard 1 .on_hit true .on_miss true .duration 3
```

# 来源与可信度
- 整合版 Effects!A96:D96
- Oni 校对版 Effects!A77
- 第 125 条原表对照；普通 Buff 更新见专题 17。 知识库编写者 2026-12-20 实机测试（Win64 Build 28385）（G1）。 NeMeSiS 的实现反馈与修订版配置对照见专题 03，游戏 Build 未核实。
- 知识库编写者补充的 `.guard` 与 `.chance` 时序/判定说明。
- 配置定位：`effects/base.effects.darkest:377`。
- 相关专题：[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[15-Buff源与真驱散](../../Mechanics/15-Buff源与真驱散.md)、[03-chance与抗性](../../Mechanics/03-chance与抗性.md)
