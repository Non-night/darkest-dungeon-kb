# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.stress
# 分类
扩展/专项字段
# 参数类型
压力伤害数值
# 参数约束
- 参数为数值；本条已确认结论仅适用于施加正向压力伤害的 `.stress`。
- 每条 `.stress` 独立计算最终压力后四舍五入；无 Buff、无环境修正时，`.stress 0.5` 等效为 1 点压力。
# 固定值 / 参数候选
- 压力伤害数值
# 语义
- `.stress <amount>`：对最终受术者施加压力伤害。
- 压力施加量 `stress_dmg_percent` 与压力所受量 `stress_dmg_received_percent` 先加算为同一Buff乘区；原版最终系数限于全局规则的 20% 至 300%，再乘环境乘区（1＋亮度额外压力修正＋等级差额外压力修正），最后四舍五入。亮度与等级差先加算，不能分别乘算，详见机制52；第91/288条及全局规则第37行经知识库编写者2026-11-04确认，非新增实机测试。
# 作用范围
- `stress_dmg_percent` 仅在持有者为英雄时有效；不得推定怪物侧会按相同规则获得加压能力。
- 压力治疗、惊恐 DOT、心衰减压、负数 `.stress` 及 Fire's Edge DLC 新调用链不在本结论范围内。
# 引擎行为（重要）
- 要精准加 1，先算基础量乘以限幅后的 Buff 系数。专题 52 用亮度 50 分段，按四套规则逐一验算；不是将原始数值统一写成 1。
- 同一 queue false 层的压力 Popup 可以合并显示，但每条 `.stress` 仍独立结算与取整；不要用 Popup 总数替代逐段计算。
- 亮度系数以及压力 Buff 乘区的上下界来自全局规则；目标 Mod 修改过全局规则时必须读取实际值。
# 常见错误
- 把加压和 `.healstress` 减压当成同一个操作。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:554`
```darkest
effect: .name "beast_stress_1"	.target "performer" .chance 100% .stress 10 .on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:555`
```darkest
effect: .name "beast_stress_2"	.target "performer" .chance 100% .stress 9  .on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:556`
```darkest
effect: .name "beast_stress_3"	.target "performer" .chance 100% .stress 8  .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A52:D52
- Oni 校对版 Effects!A37
- 知识库编写者提供的压力计算与精准加压实测说明。
- Mechanics/52-压力伤害计算与精准加压.md。
- 配置定位：`effects/base.effects.darkest:87`。
- 相关专题：[52-压力伤害计算与精准加压](../../Mechanics/52-压力伤害计算与精准加压.md)
