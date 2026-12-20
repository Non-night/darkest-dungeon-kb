# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.individual_target_actor_rolls
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`。
- 仅当 Effect 的 `.target` 为群体目标时有意义。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- Win64 Build 28385：`true` 时，Effect 目标列表首项沿用调用方传入的骰点，后续每一项各取新骰。
- `false` 或省略：同一次 Effect 的各项目标沿用传入骰点，仍按各自的成功门槛比较。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 首项按内部目标列表顺序认定。不同 Effect 的后续项即使落在同一个单位上也不保证共享；分别取骰仍可能同成同败。
- Effect 指向单体目标时，即使调用方技能是 AOE，各技能目标本来就分别判断概率，本字段没有实际作用。
- 单体技能中 `target` 与 `performer` 的多个 Effect 仍是同一次目标概率的衍生产物，不能因最终 target 字段不同而断言独立。
- Fire's Edge DLC 新增调用链的概率行为未确认。
# 常见错误
- 把群攻技能逐目标调用与一次 Effect 的多项目标列表混为一谈。
# 代码案例
以下为 Mod 写法示例。行为依据见上文与来源。
- Mod「Werewolf - New Class」：`effects\werewolf.effects.darkest:112`
```darkest
effect: .name "WW_Roar_Stress" .target performer_group .chance 20% .stress 4 .on_hit true .on_miss true .queue true .individual_target_actor_rolls true
```
- Mod「浊心斯卡蒂--Skadi the corrupting heart」：`effects\seaborn_newborn.effects.darkest:10`
```darkest
effect: .name "group stress +5 0.5" .target "target_group" .chance 50% .stress 5 .on_hit true .on_miss true .individual_target_actor_rolls true .queue true
```
- Mod「The Blackguard Class Mod」：`effects\bg_revenant.effects.darkest:12`
```darkest
effect: .name "revenant_whispers_stress_1" .target "target"  .chance 66% .stress 10 .on_hit true .on_miss false	.queue true .individual_target_actor_rolls true
```

# 来源与可信度
- 整合版 Effects!A222:D222
- Oni 校对版 Effects!A201
- 专题 51 的 Win64 Build 28385 核验记录。
- 相关专题：[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)、[51-Effect概率骰子共享与隔离](../../Mechanics/51-Effect概率骰子共享与隔离.md)
