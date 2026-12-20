# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.controlled_burn_amount
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 参数为单个整数，表示烈焰缠绕每次触发施加的燃烧数量。
# 固定值 / 参数候选
- 单个整数
# 语义
- 启用烈焰缠绕，并规定其每次触发施加多少燃烧。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版 `RW CB Rank Effect 1` 同时写 `.controlled_burn_amount 2 .controlled_burn_duration 3`，表示每次触发加 2 层，缠绕持续 3 轮。
# 常见错误
- 把每次触发的层数当成持续轮数，或把持续轮数直接当成总触发次数。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:85`
```darkest
effect: .name "RW CB Rank Effect 1" .target "target" .chance 100% .on_hit true .on_miss true .controlled_burn_amount 2 .controlled_burn_duration 3
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:86`
```darkest
effect: .name "RW CB Rank Effect 2" .target "target" .chance 100% .on_hit true .on_miss true .controlled_burn_amount 2 .controlled_burn_duration 3
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:87`
```darkest
effect: .name "RW CB Rank Effect 3" .target "target" .chance 100% .on_hit true .on_miss true .controlled_burn_amount 3 .controlled_burn_duration 3
```

# 来源与可信度
- 整合版 Effects!A252:D252
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:85`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
