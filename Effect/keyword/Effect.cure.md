# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.cure
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`；只有 `.cure 1` 才产生治愈效果。
- `.cure 1` 同时处理流血和腐蚀，不能据此推定它与两个专用字段的同行顺序相同。
- 同一 Effect 行同时写 `.cure_disease 1` 与 `.cure 1` 时，先写 `.cure_disease 1`，再写 `.cure 1`。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.cure 1`：治愈目标的流血与腐蚀。
- `.cure 0`：不产生已确认的治愈效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 只有参数为 `1` 时有效；单独出现并写为 `0` 时无效。
- 第 115 条 P1812–1816：顺序写反会导致流血和腐蚀都未清除，与目标有没有疾病无关。分行行为未测，见专题 19。
- VS 插件的 Effect 诊断确认：同一行同时写 `.cure` 与 `.cure_burn` 时，后写关键字生效；该诊断不覆盖 `.cure_bleed`、`.cure_poison` 与 `.cure_burn` 的组合。来源：`For_the_Darkest_Dungeon/Error/EffectErrorTagger.cs`，2026-11-04核对。
- `.cure 1` 可处理流血与腐蚀；与 `.cure_disease 1` 同行时必须先写疾病治愈，再写 `.cure`。
- VS 插件诊断还确认同一行 `.cure` 与 `.cure_burn` 同时出现时后写者生效；该结论只覆盖泛用 `.cure`，不推广到 `.cure_bleed`、`.cure_poison`。
# 常见错误
- 同一行在 `.cure_disease 1` 之前写 `.cure 1`。
- 将 `.cure 0` 当作会治愈流血或腐蚀。
- 将 `.cure 1` 无条件当作可以替代 `.cure_disease 1`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:358`
```darkest
effect: .name "Cure" .target "target" .curio_result_type "positive" .chance 100% .cure 1	.on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:359`
```darkest
effect: .name "Cureself" .target "performer" .curio_result_type "positive" .chance 100% .cure 1	.on_hit true .on_miss false .queue true .apply_once true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:360`
```darkest
effect: .name "Cure Self" .target "performer" .curio_result_type "positive" .chance 100% .cure 1 .apply_once true  .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A70:D70
- Oni 校对版 Effects!A55
- 知识库编写者补充的 `.cure` 参数、生效条件及与 `.cure_disease` 的顺序说明。
- 配置定位：`effects/base.effects.darkest:358`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
