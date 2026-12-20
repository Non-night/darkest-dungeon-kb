# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.disease
# 分类
扩展/专项字段
# 参数类型
一个疾病 ID 或 `any`
# 参数约束
- 指定疾病在原版可见 `disease_vampire_passive`。疾病抗性再高也无法完全免疫常规疾病 Effect。
# 固定值 / 参数候选
- 一个疾病 ID 或 `any`
# 语义
- 用 `.disease any` 随机施加疾病，或填写具体疾病 ID。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 整合版 Effects!D141 另记可填怪癖 ID，正常赋予怪癖不计算疾病抗性。显式 `.force_resist_type disease` 下的怪癖概率另查专题 03。
- `.force_resist_type disease` 的前置门槛为基础 `.chance` 加同名有效 `effect_chance`，再减目标疾病抗性；没有额外的疾病施加率项。有效骰点不高于门槛即通过。这一步是强制过抗，不是常规疾病的乘算猜想。
- 已确认行为：知识库编写者于 2026-10-21 明确确认，单靠疾病抗性不能完全免疫常规疾病 Effect。10-28 确认英雄疾病抗性有效范围为 0～95%。两项均独立于下方公式。
- 知识库编写者 2026-10-21 转述未确认公式：P=(1-clamp(疾病抗性,0,95%))*clamp(.chance,0,100%)+暴击时20个百分点。公式精确性、暴击相加位置、暴击控制字段交互及最终值超过100%的处理均未确认。
- 仅按该公式推导：降低疾病抗性至≤0不足以单独保证染病；非暴击时还需有效.chance=100%及实际进入施加判定。具体概率下限仍未确认；100%基础概率下非暴击最低5%，暴击按该公式为25%。不得当作确定性实现依据。
# 常见错误
- 把“指定是哪种疾病”和“必定染病”混作一个条件。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:208`
```darkest
effect: .name "Disease" .target "target" .curio_result_type "negative" .chance 33% .disease any	.on_hit true .on_miss false .crit_doesnt_apply_to_roll true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:179`
```darkest
effect: .name "Thing Disease 1" .target target .chance 20% .disease sky_taint .on_hit true .on_miss false
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:479`
```darkest
effect: .name vampire .target target .chance 100% .disease disease_vampire_passive .on_hit true .on_miss true
```

# 来源与可信度
- 整合版 Effects!A140:D141
- Oni 校对版 Effects!A121
- 知识库编写者 2026-10-21 确认无法靠高抗性完全免疫，10-28 确认英雄疾病抗性的有效范围。
- 知识库编写者于2026-10-21转述，明确不确定公式精确性及超过100%的行为。
- 知识库编写者于2026-10-21独立确认：高疾病抗性无法完全免疫 Effect 疾病施加；未宣称本次提供新的实测过程。

- 配置定位：`effects/base.effects.darkest:208`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)
