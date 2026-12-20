# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.stun
# 分类
扩展/专项字段
# 参数类型
眩晕的行动次数
# 参数约束
- 参数为单个持续时长数值；`.stun 1` 表示一次常规眩晕。
- `.stun` 参数不为 `0` 时，通常会将该 Effect 写为 `.queue true`；否则会产生红字报错。特殊设计若刻意需要 AWR/`queue false` 眩晕，可以接受该红字，但不得误称为无报错写法。
- 设计中写“眩晕概率 100%”默认指 `.chance 100%`，不是无视抗性。
# 固定值 / 参数候选
- 眩晕的行动次数
# 语义
- 对目标施加眩晕；参数表示持续的眩晕行动次数。
- 同一目标重复受到 `.stun 1` 不会简单叠加成多回合眩晕。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 眩晕仍按施术者眩晕概率与目标眩晕抗性计算。只有设计明确写“必定成功”或“无视抗性”时，才使用不可抵抗或极端概率方案。
- AWR 中先成功眩晕，再给目标施加 `is_actor_status stunned` 的临时易伤，可使该易伤参与本次直伤。
- 防红字配套：只要 `.stun` 的参数不为 `0`，通常给同一逻辑 Effect 写 `.queue true`；不要依赖 `.queue` 的默认值 `false`。刻意使用 AWR/`queue false` 眩晕时仍可能生效，但会产生红字报错。
- 详见：[Effect 防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)。
# 常见错误
- 在不需要特殊 AWR/`queue false` 时序时，非零 `.stun` 却漏写 `.queue true`，无意义地产生红字报错。
- 把“眩晕概率 100%”直接解释为无视抗性。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:175`
```darkest
effect: .name "Stun 1" .target "target" .curio_result_type "negative" .chance 100% .stun 1	.on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:176`
```darkest
effect: .name "Stun 2" .target "target" .curio_result_type "negative" .chance 110% .stun 1	.on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:177`
```darkest
effect: .name "Stun 3" .target "target" .curio_result_type "negative" .chance 120% .stun 1	.on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A79:D79
- Oni 校对版 Effects!A61
- 配置定位：`effects/base.effects.darkest:168`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[32-伤害公式与AWR易伤](../../Mechanics/32-伤害公式与AWR易伤.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
