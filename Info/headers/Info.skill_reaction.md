# `skill_reaction:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物受击或被击杀的反馈。先按字段确定目标，再按 Effect 的 `.target` 核对最终目标。
- **官方实例分布**：怪物 6 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.was_hit_performer_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 怪物受击时，以攻击来源为预置目标；最终看 Effect 的 `.target`。原版 `ancestor_pod_D` 给攻击者治疗并施加腐蚀。攻击方技能和进攻饰品的 `queue false` → 本反馈 → 攻击方的 `queue true`；改反馈自身的 queue 不移动该窗口。 | 静态字段表、原表释义、社区时序对照及原版实例、整合表 Skill Reactions!B8:D8；迂回表第 219 条 P3289–3314（流血与自转移对照），专题 04、游戏本体/官方 DLC 实例 |
| `.was_hit_target_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 怪物受击时，以受击目标为反馈对象调用 Effect；与指向伤害来源的 `.was_hit_performer_effects` 区分。 | 静态字段表、原表释义、整合表 Skill Reactions!B9:D9 |
| `.was_killed_other_monsters_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 怪物被击杀时，向其他怪物提供反馈。映射后若最终又落到英雄侧，仍要检查 DOT 加饰品击杀 Trigger 的回合卡死条件。 | 静态字段表、原表释义与专项实测、整合表 Skill Reactions!B6:D6；迂回表第 229–232、297 条；专题 85、游戏本体/官方 DLC 实例 |
| `.was_killed_by_hero_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 怪物被英雄击杀时，向完成击杀的英雄提供反馈。水晶尸体用 `Crystal Heal Hero A` 治疗 2 点，另关闭饰品击杀 Trigger。详见专题 85。 | 静态字段表、原表释义与专项实测、整合表 Skill Reactions!B7:D7；迂回表第 229–232、297 条；专题 85、游戏本体/官方 DLC 实例 |
| `.was_killed_all_heroes_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 怪物被击杀时，向全体英雄提供反馈。若带饰品击杀 Trigger 的英雄所施加的 DOT 致死，可能卡住回合。 | 静态字段表、原表释义与专项实测、整合表 Skill Reactions!B4:D4；迂回表第 229–232、297 条；专题 85 |
| `.was_killed_effects` | Effect ID；至多 4 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 通用被击杀反馈。最终目标为 `target` 时，真伤或怪物 AD 的 DOT 致死可立即崩溃；指向击杀英雄优先用 `.was_killed_by_hero_effects`，仍需排查英雄侧反馈卡回合的组合。 | 静态字段表、原表释义与专项实测、整合表 Skill Reactions!B5:D5；迂回表第 229–232、297 条；专题 85 |

## 区分受击、击杀与反馈未执行

- 受击：先读 `.was_hit_performer_effects` 或 `.was_hit_target_effects` 提供的目标，再按 Effect 的 `.target` 确定实际对象。前者的时序对照见[专题 04](../../Mechanics/04-queue与AWR.md)。
- 被击杀：ID 太长可能根本不调用，先用短 ID 验证。流血／腐蚀配英雄饰品击杀 Trigger 的回合卡死，与 `.was_killed_effects` 直指 `target` 在真伤或怪物 AD-DOT 致死时的立即崩溃，是两类问题。见[专题 85](../../Mechanics/85-被击杀反馈与致死来源崩溃边界.md)。

## 官方实例

`DarkestDungeon\monsters\ancestor_pod\ancestor_pod_D\ancestor_pod_D.info.darkest:11`

```darkest
skill_reaction: .was_hit_performer_effects "Egg Heal Hero" "Egg Blight Hero"
```

`DarkestDungeon\monsters\brigand_barrel\brigand_barrel_D\brigand_barrel_D.info.darkest:10`

```darkest
skill_reaction: .was_killed_other_monsters_effects "Clear Target Enemy Rank Target"
```

`DarkestDungeon\dlc\735730_color_of_madness\monsters\corpse_crystal\corpse_crystal_A\corpse_crystal_A.info.darkest:11`

```darkest
skill_reaction: .was_killed_by_hero_effects "Crystal Heal Hero A"
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
