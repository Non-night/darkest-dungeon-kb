# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.duration
# 分类
扩展/专项字段
# 参数类型
持续单位数量
# 参数约束
- 数值表示持续多少个 `.buff_duration_type` 所指定的时间单位。
- 普通 Buff 实测 `-1` 表示无限计时，仍可能按来源等条件提前清除。其他负值没有同样保证；DOT 最终时长为负不能存在。
# 固定值 / 参数候选
- 持续单位数量
# 语义
- `.duration <value>`：指定 Effect 所施加效果或 Buff 的持续时间数值。
# 作用范围
- Effect 通过 `.buff_ids` 引用 Buff 时，本字段会覆盖 Buff 定义中的 `duration`。
- 省略时先查 Buff 定义，再看调用入口。具名普通 Buff 仅 JSON 写非正时长、Effect 不指定计时的样本回退为 `after_turn / 3`（专题 100 第 20 节）。
# 引擎行为（重要）
- 普通技能给普通 Buff 直接写 0 时基础时长取 3；修正后才变 0 的自施 after_turn Buff 在本回合结束时清除。标记、守护、反击、DOT 另看专题 17。
- 道具给普通 Buff 且未另给时长时显示 0，不在获得当下消失，用道具者本回合结束才移除；常规技能省略时按基础 3 回合。第 241 条、专题 17。
- Effect 中的持续时间字段优先于 Buff 定义中的对应字段。把持续时间写在 Effect 中而不写在 Buff 中是一种常见书写习惯，不是强制规范或特别推荐。
- 数值单位由持续时间类型决定；Effect 中填写该字段时，会覆盖被引用 Buff 定义中的 `duration`。
- [高度可信] 单机 Win64 Build 28385：英雄脱战时，若 Buff 实例实际 `duration_type` 为 `combat_end`，就跳过 `remove_on_battle_complete` 强制清除，写 `true` 也不提前删，与剩余场次无关。
# 常见错误
- 脱离持续时间类型解释 `.duration` 的单位。
- 认为负持续时间或尚未到期就能阻止来源清除、脱战清除等提前移除。
- 同时在 Effect 与 Buff 中定义持续时间，却误以为 Buff 定义优先。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:108`
```darkest
effect: .name "Blight 1" .target "target" .curio_result_type "negative" .chance 100%  .dotPoison 2 .duration 3	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:109`
```darkest
effect: .name "Blight 2" .target "target" .curio_result_type "negative" .chance 110%  .dotPoison 2 .duration 3	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:110`
```darkest
effect: .name "Blight 3" .target "target" .curio_result_type "negative" .chance 120%  .dotPoison 3 .duration 3	.on_hit true .on_miss false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A63:D63
- Oni 校对版 Effects!A48
- 第 125 条原表对照；普通 Buff 更新。
- 持续时间覆盖规则见社区测试及术语表。单机 Win64 Build 28385 的英雄脱战清除例外见专题 17。
- 配置定位：`effects/base.effects.darkest:16`。
- 相关专题：[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)、[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)
