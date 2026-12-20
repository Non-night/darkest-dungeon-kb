# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.cure_burn
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 原表将参数标为整数；官方 Effect 使用 `.cure_burn 1`。
- 创作时使用 `1` 表示治愈燃烧；参数 `0` 的完整行为尚未确认，不要依赖。
# 固定值 / 参数候选
- 单个整数
# 语义
- `.cure_burn 1`：治愈目标身上的燃烧。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 治愈燃烧不判定任何抗性。施术者持有的 `cure_burn_chance` 与本 Effect 的 `.chance` 直接加算；`amount: 1` 对应 100 个百分点。
- 官方只直接使用 `.cure_burn 1`；参数 `0` 是否与未写完全等效尚未确认。
- VS 插件诊断确认同一行 `.cure` 与 `.cure_burn` 同时出现时后写者生效；不据此推断专用 `.cure_bleed`、`.cure_poison` 与 `.cure_burn` 的组合。
# 常见错误
- 把治愈燃烧和清除流血、腐蚀当成同一个字段。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:98`
```darkest
effect: .name "RW Backdraft Cure Burn" .target "target_enemy_rank" .clear_rank_target 1 .chance 100% .cure_burn 1 .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A73:D73
- Fire’s Edge Modding Features 无夜译注表。
- 官方 Runaway Effect：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:98`。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:98`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
