# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.crit_doesnt_apply_to_roll
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`；只在攻击技能及其同步触发 Effect 的暴击概率修正中有意义。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true`：不对本次 Effect 的概率骰点应用暴击修正。
- `false` 或省略：暴击时将 `effect_crit_roll_mod` 加到骰点。默认 `-0.2`，通常等效于成功门槛提高 20 个百分点。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- Win64 Build 28385：此项修正骰点。燃烧暴击先将基础层数乘 1.5 并向上取整，再应用两侧层数修正。此开关是否还控制燃烧量，未见对应对照。
# 常见错误
- 用它禁止攻击暴击。它只明确控制暴击对 Effect 掷骰的修正。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:208`
```darkest
effect: .name "Disease" .target "target" .curio_result_type "negative" .chance 33% .disease any	.on_hit true .on_miss false .crit_doesnt_apply_to_roll true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:248`
```darkest
effect: .name "Keening Bolt Stress On Attack" .target "performer" .chance 25% .stress 3 .on_hit true .on_miss true .queue true .crit_doesnt_apply_to_roll true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:559`
```darkest
effect: .name "Crimson Curse Weak" .target "target" .curio_result_type "negative" .chance 31% .disease disease_vampire_passive	.on_hit true .on_miss false .crit_doesnt_apply_to_roll true
```

# 来源与可信度
- 整合版 Effects!A155:D155
- Oni 校对版 Effects!A136
- Win64 Build 28385 骰点与燃烧量核验，分别见专题 03、17。
- 配置定位：`effects/base.effects.darkest:208`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[51-Effect概率骰子共享与隔离](../../Mechanics/51-Effect概率骰子共享与隔离.md)
