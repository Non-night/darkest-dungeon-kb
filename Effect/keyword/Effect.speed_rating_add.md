# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.speed_rating_add
# 分类
Buff/战斗属性
# 参数类型
一个数值
# 参数约束
- 参数为单个数值；作为简写 Buff 使用时，应与 `.combat_stat_buff 1` 或其他已确认可建立 combat stat 简写 Buff 的字段配套。
# 固定值 / 参数候选
- 一个数值
# 语义
- `.speed_rating_add <number>`：生成主类型为 `combat_stat_add`、副类型为 `speed_rating`、`amount` 等于所填参数的简写 Buff。
- 文件值 `1` 对应游戏内固定增加 1 点速度。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 由该 Effect 简写形式生成的 Buff ID 为空字符串。
- 该 Buff 属于 `combat_stat_*` 系，参与先加后乘：先结算 `combat_stat_add` 固定值，再基于加算结果结算 `combat_stat_multiply`。
# 常见错误
- 把 `.speed_rating_add 1` 解释成速度提高 100%。
- 忽略 Effect 简写 Buff 的 ID 为空，进而在 ID 定向驱散中误用空字符串。
- 原样保留的旧字段 `.debuffenemy` 不在现行 Effect 字段表中。仅参照 `.speed_rating_add`，不要整行照用。
# 代码案例
- 原样保留的旧字段 `.debuffenemy` 不在现行 Effect 字段表中。仅参照 `.speed_rating_add`，不要整行照用。
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:224`
```darkest
effect: .name "Slow" .target "target" .curio_result_type "negative" .chance 100% .debuffenemy 1 .speed_rating_add -10	.on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:493`
```darkest
effect: .name "beast_debuff_1" .target "performer" .chance 100% .combat_stat_buff 1 .speed_rating_add -4 .on_hit true .on_miss false .queue false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:494`
```darkest
effect: .name "beast_debuff_2" .target "performer" .chance 100% .combat_stat_buff 1 .speed_rating_add -3 .on_hit true .on_miss false .queue false
```

# 来源与可信度
- 整合版 Effects!A54:D61
- Oni 校对版 Effects!A46
- 专题 14 战斗属性简写与加算、乘算顺序。
- 配置定位：`effects/base.effects.darkest:215`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
