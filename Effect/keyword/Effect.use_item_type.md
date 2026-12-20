# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.use_item_type
# 分类
扩展/专项字段
# 参数类型
一个道具类别 ID
# 参数约束
- 农庄调用柴火用 `.use_item_type supply .use_item_id firewood`。原表的 `suuply` 为拼写错误。
# 固定值 / 参数候选
- 一个道具类别 ID
# 语义
- 指定虚拟调用的道具类别。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 虚拟调用所需的类别与道具 ID 要配套，效果按道具调用语境处理。
# 常见错误
- 将物品类别与物品 ID 互换，例如柴火的类别是 `supply`，ID 是 `firewood`。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:224`
```darkest
effect: .name use_item_firewood .target "target" .use_item_type supply .use_item_id firewood .chance 100% .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A211:D211
- Oni 校对版 Effects!A190
- 农庄 color_of_madness.effects.darkest:224。
- 配置定位：`dlc/735730_color_of_madness/effects/color_of_madness.effects.darkest:224`。
- 相关专题：[62-item套娃与连续调用限制](../../Mechanics/62-item套娃与连续调用限制.md)、[89-道具Effect调用时序与位移扰乱边界](../../Mechanics/89-道具Effect调用时序与位移扰乱边界.md)
