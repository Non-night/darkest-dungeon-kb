# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.defense_rating_add
# 分类
Buff/战斗属性
# 参数类型
一个数值，可写小数或百分数
# 参数约束
- 常规简写配 `.combat_stat_buff 1`。战斗属性先加后乘。
# 固定值 / 参数候选
- 一个数值，可写小数或百分数
# 语义
- 按固定量增减闪避。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 按内部比例换算，`0.01` 增加 1 点闪避，原版 `-20%` 减少 20 点闪避。
- 参数可写整数、小数或带 `%` 的数值；属于 `.combat_stat_buff` 系战斗属性简写 Buff。
- 闪避使用内部比例单位：文件值 `0.01` 对应游戏内固定增加 1 点闪避。
# 常见错误
- 混淆闪避固定值与倍率。`.defense_rating_add 0.01` 是固定加 1 点闪避。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:436`
```darkest
effect: .name "Dodge Curse 1" .target "target" .curio_result_type "negative" .chance 100% .combat_stat_buff 1 .defense_rating_add -20% .on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:437`
```darkest
effect: .name "Dodge Curse 2" .target "target" .curio_result_type "negative" .chance 110% .combat_stat_buff 1 .defense_rating_add -23% .on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:438`
```darkest
effect: .name "Dodge Curse 3" .target "target" .curio_result_type "negative" .chance 120% .combat_stat_buff 1 .defense_rating_add -25% .on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A54:D61
- Oni 校对版 Effects!A44
- 专题 14 战斗属性简写与加算、乘算顺序。
- 配置定位：`effects/base.effects.darkest:231`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
