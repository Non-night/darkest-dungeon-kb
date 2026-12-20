# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.can_crit_heal
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数必须为 `true` 或 `false`。
- 只影响同一逻辑 Effect 中的 `.heal` 和 `.heal_percent`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- `true`：允许同一逻辑 Effect 的 `.heal` 或 `.heal_percent` 治疗暴击。
- `false`：禁止这些治疗暴击。
# 作用范围
- 同一逻辑 Effect 包括同一 Header 内换行，以及不同 Header 的同名 `.name` 分行；跨 Mod 的同名 Effect 文件仍参与叠加。
# 引擎行为（重要）
- 本字段只控制是否允许暴击；治疗源提供基础概率。施术者的专用 Buff `heal_crit_chance_add` 按固定值加减治疗暴击率，`heal_crit_chance_multiply` 按倍率修正。AD 的英雄／怪物单体或群体技能源治疗暴击，若同时触发 AD 减压（可来自另一条 AD），会卡住当前行动英雄。可写 `.can_crit_heal false`，需要暴击时用 `effect` 或 `dot`；原测试见[专题 27](../../Mechanics/27-治疗源与真吸血.md#ad-治疗暴击与减压同时发生的回合卡死)。
- 同一逻辑 Effect 不包含 `.heal` 或 `.heal_percent` 时，本字段没有对应治疗可控制。
# 常见错误
- 把允许治疗暴击当成必定暴击，或忽略技能源 AD 治疗暴击与 AD 减压同时出现的卡死风险。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:502`
```darkest
effect: .name "CrocHeal 1" .target "performer" .curio_result_type "positive" .chance 100% .heal 12 .can_crit_heal false .on_hit true .on_miss true .queue true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\additional.color_of_madness.effects.darkest:26`
```darkest
effect: .name "COM CrocHeal 1" .target "performer" .curio_result_type "positive" .chance 100% .heal 12 .can_crit_heal false .on_hit true .on_miss true .queue true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:503`
```darkest
effect: .name "CrocHeal 2" .target "performer" .curio_result_type "positive" .chance 100% .heal 15 .can_crit_heal false .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A69:D69
- Oni 校对版 Effects!A54
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:338`。
- 相关专题：[18-Effect同名与分行](../../Mechanics/18-Effect同名与分行.md)、[27-治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)
