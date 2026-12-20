# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dotBurn
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 参数为单个整数，表示施加的燃烧 DOT 数量。
# 固定值 / 参数候选
- 单个整数
# 语义
- `.dotBurn <amount>`：给目标施加指定数量的 Effect 型燃烧。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 纯燃烧没有默认目标燃烧抗性。Win64 Build 28385 中，同名 effect_chance 仍修正其施加概率，常规掷骰失败无抵抗跳字。
- 成功施加正层数时在施加瞬间与首个已有正层燃烧合并。历史存档观察为 8 + 7 合并为 15。此结论限 Effect 施加路径。
- 新建 Effect 型燃烧的初始持续值为 9999，Effect 的 .duration 不参与。与历史 duration 10000 的关系待核。
- 暴击先将基础层数乘 1.5 向上取整，其后乘以 1 加两侧层数修正之和，最终层数再取整。
- 持有者行动结束后结算，默认剩余层数减半并向下取整。死亡时随机向一侧相邻目标蔓延一半层数并向下取整，是否受燃烧衰减速率 Buff 影响尚未确认。
- 概率后缀见 .dot_irresistible，时长、合并及偷取边界见 Mechanics/17-Buff持续时间类型与实际清除.md。
- 写有有效 DOT 的 Effect 通常同时写 `.can_apply_on_death true`；漏写会产生红字报错。
- Win64 Build 28385 核验：同一逻辑 Effect 行的多个 DOT 字段至多生成一种，优先级为腐蚀 > 流血 > 燃烧 > 恐惧 > 延迟扰乱 > 愈合，与书写顺序无关。常规抗性及分类施加率另按非零的 `.dotPoison > .dotBleed > .dotShuffle` 查找。迂回表第113条（P1745、P1754–P1755、P1764–P1765、P1770、P1783–P1792、P1794–P1798/X2211–X2291，知识库编写者 2026-11-04 确认）列出除燃烧外的五项，版本核对补足燃烧位置。Buff 型 DOT 按各自定义处理；`.buff_ids` 可按多参数分行。标记和潜行不受此互斥限制。详见 Mechanics/66-负数DOT与不可治愈边界.md。
# 常见错误
- 把多种原生 DOT 同写到一个逻辑 Effect，以为每种都会生成。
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
- 整合版 Effects!A47:D47
- Fire’s Edge Modding Features 无夜译注表。
- 知识库编写者历史实测。
- 适用版本：Win64 Build 28385，针对性实机复测待补。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:5`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
