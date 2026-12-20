# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.source_heal_type
# 分类
扩展/专项字段
# 参数类型
枚举，候选见下表
# 参数约束
- 参数必须来自固定候选表；不得自造治疗源。
# 固定值 / 参数候选
- `hero_skill`
- `hero_skill_multi_target`
- `monster_skill`
- `monster_skill_multi_target`
- `camp_skill`
- `camp_skill_multi_target`
- `companion`
- `eat`
- `act_out`
- `damage_heal`
- `effect`
- `flashback`
- `dot`
- `curio`
# 语义
- `hero_skill` / `hero_skill_multi_target`：单体/群体英雄技能治疗。
- `monster_skill` / `monster_skill_multi_target`：单体/群体怪物技能治疗。
- `camp_skill` / `camp_skill_multi_target`：单体/群体扎营治疗。
- `companion`、`eat`、`act_out`、`damage_heal`、`effect`、`flashback`、`dot`、`curio`：分别为同伴、食物、act out、真吸血、常规 Effect、闪回、愈合 DOT、奇物治疗。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 治疗源参与 `stat_sub_type` 匹配并提供基础治疗暴击率；省略时默认为 `effect`。新版 `heal_crit_chance_add` 与 `heal_crit_chance_multiply` 可修改施术者的治疗暴击率。AD 的英雄／怪物单体或群体技能源治疗暴击，若同时触发 AD 减压（可来自另一条 AD），会卡住当前行动英雄。可写 `.can_crit_heal false`，需要暴击时用 `effect` 或 `dot`；原测试见[专题 27](../../Mechanics/27-治疗源与真吸血.md#ad-治疗暴击与减压同时发生的回合卡死)。
- 完整逐项表及真吸血见相关机制文档。
# 常见错误
- 把允许治疗暴击当成必定暴击，或忽略技能源 AD 治疗暴击与 AD 减压同时出现的卡死风险。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:334`
```darkest
effect: .name "HealSelf 1" .target "performer" .curio_result_type "positive" .chance 100% .heal 3	.on_hit true .on_miss false .queue true .source_heal_type hero_skill
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:335`
```darkest
effect: .name "HealSelf 2" .target "performer" .curio_result_type "positive" .chance 100% .heal 4	.on_hit true .on_miss false	.queue true .source_heal_type hero_skill
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:336`
```darkest
effect: .name "HealSelf 3" .target "performer" .curio_result_type "positive" .chance 100% .heal 5	.on_hit true .on_miss false	.queue true .source_heal_type hero_skill
```

# 来源与可信度
- 整合版 Effects!A174:D174
- Oni 校对版 Effects!A154
- 配置定位：`effects/base.effects.darkest:334`。
- 相关专题：[27-治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)
