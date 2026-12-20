# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dot_irresistible
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数类型为字符布尔。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true` 只清除同一逻辑 Effect 的常规 DOT 判定中的目标抗性项。`false` 保留默认判定。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- .chance、匹配的 effect_chance、适用的施术者分类施加率及另设的 .force_resist_type 仍参与判定。
- 自动描述中只有燃烧读取这个字段。常规敌对语境下，无 .force_resist_type 和自定义描述时，写 true 会把低于 100% 的燃烧概率改为普通概率样式，达到 100% 则隐藏后缀。其余五类 DOT 保留默认样式。详见 Mechanics/19-Effect性质不够确定.md。
# 常见错误
- 误以为目标抗性不参与就等于必中，忽略 `.chance`、施加率和强制过抗。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:368`
```darkest
effect: .name "RW Sunstone Searing Self Burn" .target "performer" .chance 100% .dotBurn 2 .dot_irresistible true .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:5`
```darkest
effect: .name "RW Burn 2" .target "target" .curio_result_type "negative" .chance 100% .dotBurn 2 .dot_irresistible true .on_hit true .on_miss false .can_apply_on_death true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:566`
```darkest
effect: .name "When hit Self Burn"  .target "performer" .curio_result_type "negative" .chance 100% .dotBurn 1 .dot_irresistible true .on_hit true .on_miss false .apply_once true
```

# 来源与可信度
- 整合版 Effects!A50:D50
- Fire’s Edge Modding Features 无夜译注表。
- 适用版本：Win64 Build 28385，针对性实机复测待补。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:5`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
