# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.gain_random_trinket
# 分类
扩展/专项字段
# 参数类型
一个 Loot 表 ID，可带引号
# 参数约束
- 参数为单个字符串，引用 Loot 表 ID；Loot 表的 `type`、`data`、权重及筛选规则见 Loot 文档。
- 已确认的写法是 `.target this_trinket`；其他目标未确认。
# 固定值 / 参数候选
- 一个 Loot 表 ID，可带引号
# 语义
- 按指定 Loot 表进行一次随机饰品获取；本地案例中用于从 `T_LOADED_DICE` 表获取随机饰品。
- 具体产物、空结果和可生成池由被引用的 Loot 表及其相关规则决定，不应归因于该关键字本身。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版任务完成 Effect 引用 `TINKER_BOX_RANDOM_TRINKET`。池内产物由被引用的 Loot 表决定。
- 饰品 Trigger 的原生描述直接取词条，不套用 .gain_trinket 格式化短语的 63 字节上限。见专题 100 第 25.2 节 F113。
# 常见错误
- 随机获取要填 Loot 表 ID，固定获取要填饰品 ID，不能交换。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:5`
```darkest
effect: .name "On Quest Complete Gain a random Trinket"  .target "this_trinket" .curio_result_type "positive" .chance 100% .gain_random_trinket TINKER_BOX_RANDOM_TRINKET .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A238:D238
- Fire’s Edge Modding Features 无夜译注表。
- 知识库编写者提供的本地配置案例补充说明。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:5`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[47-饰品条目定义与装备Buff](../../Mechanics/47-饰品条目定义与装备Buff.md)
