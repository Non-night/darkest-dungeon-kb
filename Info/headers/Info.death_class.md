# `death_class:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。
- **用途**：怪物死亡后原位切换形态（包括生成尸体），不执行新形态的 spawn 列表。检查致死条件与变大后的空位；英雄职业 Mod 中仅用于尸体等怪物实体。
- **官方实例分布**：怪物 598 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.monster_class_id` | 一个字符串，最多 64 字符 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡后原位替换成指定怪物小类（如 `corpse_A`），不执行新形态的 `spawn:`。与随机列表二选一；变大前仍须留足站位。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B3:D6、游戏本体/官方 DLC 实例 |
| `.random_monster_class_ids` | class ID；至多 4 个字符串，每个最多 64 字符 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡变身的候选小类 ID 列表。与 `.random_monster_class_chances` 按位置配对，不要再写单一 `.monster_class_id`。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B4:D6、游戏本体/官方 DLC 实例 |
| `.random_monster_class_chances` | 至多 4 个数值，支持小数；与对应列表逐项配对 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 各候选形态的抽取权重，按 ID 顺序逐个写。虫卵有两个候选配 `1.0 1.0` 的实例，不要求填满四项。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B5:D6、游戏本体/官方 DLC 实例 |
| `.use_previous_monster_hp` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | A 变成 B、B 死亡又变回 A 时，是否恢复先前 A 的生命值。配合 `.type` 识别先前形态，不是使用临死的 B 的剩余生命。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B11:D13、游戏本体/官方 DLC 实例 |
| `.is_valid_on_bleed_dot` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 流血致死时是否允许死亡变身，通用默认 `true`。常规尸体配置例外见专题 19。 | 静态字段表、专题 19；整合表 Death Class & Life Time!B8:C9、B21:C21、游戏本体/官方 DLC 实例 |
| `.is_valid_on_blight_dot` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 腐蚀致死时是否允许死亡变身，通用默认 `true`。常规尸体配置例外见专题 19。 | 静态字段表、专题 19；整合表 Death Class & Life Time!B8:C9、B21:C21、游戏本体/官方 DLC 实例 |
| `.is_valid_on_crit` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 是否允许暴击直接致死时触发这次死亡变身。表列默认 `true`；原版常规尸体变身显式为 `false`，因此暴击击杀不留尸体。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B7:D7、游戏本体/官方 DLC 实例 |
| `.reset_scale_anim` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡变身的缩放动画重置开关。原版虫卵有真、假两种配置，具体重置阶段与画面差异未确认。 | 静态字段表、据字段和实例推断、整合表 Death Class & Life Time!B19:D19、游戏本体/官方 DLC 实例 |
| `.on_change_sfx` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡变身时的音效开关。虫卵示例与 `.reset_scale_anim` 同行；具体使用哪个音效资源尚未确认。 | 静态字段表、据字段和实例推断、整合表 Death Class & Life Time!B20:D20、游戏本体/官方 DLC 实例 |
| `.type` | 一个字符串，最多 32 字符 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡变身所关联的大类标识，如 `corpse`。返回先前形态时结合 `.use_previous_monster_hp` 阅读；实际替换小类另由 `.monster_class_id` 或随机列表指定。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B11:D13、游戏本体/官方 DLC 实例 |
| `.can_die_from_damage` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 省略时常规怪物可因伤死亡；要做零血不死应显式写 `false`。旧校对表与整合表对默认值的文字不同，见来源。知识库编写者进一步确认：captor、death、heartattack 三种类型真伤均不能越过 death_class.can_die_from_damage=false（零血不死）。所以声明零血不死仍是相对安全的保护，不能由穿 can_be_damaged_directly=false 推出能穿零血不死。此确认与上述免疫例外分属不同开关；不把结论扩展为免疫 kill、外部处决／回收链或所有崩溃。该历史测试的精确构建号未记录。 | 静态字段表、Death Class & Life Time!C17：2025-08-17 校对表写默认 false，2026.12.12 整合表写 true；常规怪物的省略行为与后者相符、游戏本体/官方 DLC 实例 |
| `.carry_over_hp_min_percent` | 一个数字，支持小数及百分号 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 为死亡转阶段时新形态继承的生命值设下限，以新形态最大生命的比例表示。原版 ancestor_pod_D → ancestor_heart_D 写 0.75，黑暗之心转阶段进场时的血量下限为最大生命的 75%。换算出现小数时的取整规则未知。四舍五入是知识库编写者的推测，待实测。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.clear_monster_brain_cooldowns` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡变身时是否清除怪物 AI 技能冷却。`false` 用于需保留原冷却的往返变形。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B13:D13、游戏本体/官方 DLC 实例 |
| `.change_class_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 死亡变身时调用的 Effect 列表。它不是新形态的普通 `spawn:`；若从这里召唤 Size 0，注意专题 10 的 DOT 致死后自灭风险。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B14:D14、游戏本体/官方 DLC 实例 |
| `.is_valid_on_burn_dot` | 布尔值：`true` 或 `false` | 怪物/尸体定义专用（Fire's Edge 新增） | 怪物因燃烧伤害死亡时是否允许死亡变身，默认 `false`。 | 静态字段表、专题 19；整合表 Death Class & Life Time!B8:C9、B21:C21、Fire's Edge 无夜译注表、游戏本体/官方 DLC 实例 |

## Fire's Edge 补充

`.is_valid_on_burn_dot` 为新增字段，明确属于怪物 death class；不能遗漏。

```darkest
death_class: .monster_class_id corpse_A .is_valid_on_bleed_dot true .is_valid_on_blight_dot true .is_valid_on_burn_dot true .is_valid_on_crit true
```

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\castellan\castellan_A\castellan_A.info.darkest:11`

```darkest
death_class: .monster_class_id corpse_A .is_valid_on_crit False .type "corpse"
```

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\curtain\curtain_E\curtain_E.info.darkest:12`

```darkest
death_class: .random_monster_class_ids sycophant_B tick_zombie_B .random_monster_class_chances 1.0 1.0 .is_valid_on_crit True .is_valid_on_bleed_dot True .is_valid_on_blight_dot True .is_valid_on_burn_dot True .reset_scale_anim true .on_change_sfx true
```

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\curtain\curtain_H\curtain_H.info.darkest:16`

```darkest
death_class: .monster_class_id baron_B .use_previous_monster_hp true .is_valid_on_bleed_dot true .is_valid_on_blight_dot true .is_valid_on_burn_dot true .is_valid_on_crit true .type baron .clear_monster_brain_cooldowns false .reset_scale_anim false .on_change_sfx true
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
