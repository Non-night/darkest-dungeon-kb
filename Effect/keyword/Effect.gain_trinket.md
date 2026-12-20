# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.gain_trinket
# 分类
扩展/专项字段
# 参数类型
一个饰品 ID，可带引号
# 参数约束
- 参数为单个字符串，引用饰品 ID。
- 同一逻辑 Effect 的 `.target` 必须为 `this_trinket`。
# 固定值 / 参数候选
- 一个饰品 ID，可带引号
# 语义
- 在战斗结束时获得指定饰品。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版浪女的战斗结束 Effect 指定 `pile_of_ash`。随机抽饰品另用 `.gain_random_trinket`。
- 在饰品 Trigger 的原生描述中，格式化短语最多保留 63 字节，事件／目标前缀和尾空格另算。见专题 100 第 25.2 节 F113。
# 常见错误
- 随机获取要填 Loot 表 ID，固定获取要填饰品 ID，不能交换。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:125`
```darkest
effect: .name "On Combat End Gain a Pile of Ash"  .target "this_trinket" .curio_result_type "positive" .chance 100% .gain_trinket "pile_of_ash" .on_hit true .on_miss true .queue true .is_trigger_effect true
```

# 来源与可信度
- 整合版 Effects!A239:D239
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:125`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[47-饰品条目定义与装备Buff](../../Mechanics/47-饰品条目定义与装备Buff.md)
