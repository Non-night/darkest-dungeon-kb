# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.buff_is_clear_debuff_valid
# 分类
Buff/战斗属性
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数为布尔值，使用已收录的 `true` 或 `false`。
- 当前推测本字段会像 `.duration` 一样覆盖被引用 Buff 定义中的 `is_clear_debuff_valid`，但该覆盖关系尚未确认。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `.buff_is_clear_debuff_valid <bool>`：为本 Effect 产生或施加的 Buff 设置 `is_clear_debuff_valid`。
# 作用范围
- 可用于 `.buff_ids` 引用的 Buff，也存在与 Effect 简写 Buff 配套的原版实例。
# 引擎行为（重要）
- `.duration` 与 `.buff_duration_type` 覆盖 Buff 定义的行为已经确认；本字段是否以相同方式覆盖 `is_clear_debuff_valid` 目前仅为推测。
- 在覆盖关系确认前，不要让 Effect 与 Buff 对该属性填写互相冲突的值。
# 常见错误
- 把本字段覆盖 Buff 定义的行为写成已确认结论。
- 在 Effect 与 Buff 中填写互相冲突的值，并依赖尚未确认的覆盖顺序。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1052`
```darkest
effect: .name "Mortal Weakness Stress" .target "performer" .curio_result_type "negative" .chance 100% .buff_ids "mortal_weakness_stress" .buff_is_clear_debuff_valid false .on_hit true .on_miss true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1051`
```darkest
effect: .name "Mortal Weakness" .target "performer" .curio_result_type "negative" .combat_stat_buff 1 .defense_rating_add -25% .speed_rating_add -3 .duration 1 .buff_duration_type combat_end .buff_is_clear_debuff_valid false .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A219:D219
- Oni 校对版 Effects!A198
- 原版同时存在 `.buff_ids` 和 Effect 简写 Buff 的使用实例；覆盖 Buff 定义中同名属性的行为目前为类比持续时间字段所得的推测。
- 配置定位：`effects/base.effects.darkest:1051`。
- 相关专题：[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
