# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dotStress
# 分类
扩展/专项字段
# 参数类型
一个数值
# 参数约束
- 用 `.duration` 指定时长。恐惧可挂给怪物，怪物不受实际压力影响。纯恐惧没有默认目标抗性项，常规掷骰失败仍可跳抵抗。
# 固定值 / 参数候选
- 一个数值
# 语义
- 给最终目标施加 Effect 型恐惧（持续压力），数值为每次结算的量。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 同一逻辑行有多个 DOT 时至多生成一种。需要同时施加多种时，拆成不同 Effect。
- Win64 Build 28385 版本核对：单写此 DOT 时，常规判定无默认抗性项，仍受同名 effect_chance 修正。常规 DOT 掷骰失败会显示抵抗，支持 .suppress_resist_popup true。强制过抗失败的跳字单独处理。详见 Mechanics/19-Effect性质不够确定.md。
- 写有有效 DOT 的 Effect 通常同时写 `.can_apply_on_death true`；漏写会产生红字报错。
- Win64 Build 28385 核验：同一逻辑 Effect 行的多个 DOT 字段至多生成一种，优先级为腐蚀 > 流血 > 燃烧 > 恐惧 > 延迟扰乱 > 愈合，与书写顺序无关。常规抗性及分类施加率另按非零的 `.dotPoison > .dotBleed > .dotShuffle` 查找。迂回表第113条（P1745、P1754–P1755、P1764–P1765、P1770、P1783–P1792、P1794–P1798/X2211–X2291，知识库编写者 2026-11-04 确认）列出除燃烧外的五项，版本核对补足燃烧位置。Buff 型 DOT 按各自定义处理；`.buff_ids` 可按多参数分行。标记和潜行不受此互斥限制。详见 Mechanics/66-负数DOT与不可治愈边界.md。
# 常见错误
- 把多种原生 DOT 同写到一个逻辑 Effect，以为每种都会生成。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1772`
```darkest
effect: .name "Drum Stress DoT" .target "target" .curio_result_type "negative" .chance 70%  .dotStress 3 .duration 3	.on_hit true .on_miss false
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:306`
```darkest
effect: .name "galaxy horror" .target "target" .chance 100%  .dotStress 3 .duration 5	.on_hit true .on_miss false
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:376`
```darkest
effect: .name "Countess Terror" .target "target" .chance 100%  .dotStress 5 .duration 3	.on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A48:D48
- Oni 校对版 Effects!A34
- Win64 Build 28385 同行 DOT 的优先级见专题 66，整合版 Effects!A45:D49。
- 配置定位：`effects/base.effects.darkest:1602`。
- 相关专题：[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
