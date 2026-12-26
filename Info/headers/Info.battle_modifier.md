# `battle_modifier:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物在战斗目标、拖延、突袭、召唤站位和常驻 Buff 等方面的规则。
- **官方实例分布**：怪物 2517 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.disable_stall_penalty` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物侧阻止增援开关。true：只要该怪物仍在场便阻止增援发生；false：该怪物不通过此字段阻止增援。现有认识倾向于认为它与原版 Size 2 及以上怪物、Boss 的阻止增援逻辑处于同一层，但这一对应关系尚未专项验证，特殊怪物仍须结合 Size、Boss 身份与完整 battle_modifier 配置判断。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.does_count_towards_stall_penalty` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否计入拖延增援判定。`false` 排除的是本怪物，不等于 `.disable_stall_penalty true` 阻止整场的常规增援。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B10:D10、游戏本体/官方 DLC 实例 |
| `.accelerate_stall_penalty` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物侧常规拖延增援加速标记。true 标记加速，false 不加速。清丽静《地牢大学习》系列的原版观察是混编取较慢一档，禁用优先；不能仅因场上存在一只加速怪就断定全场加速。技能次数及压力、召怪阈值还需查全局规则。见专题 38 与原版副本数据速查表。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.can_surprise` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物能否使英雄方惊慌（受惊）。true 仅允许。按经验，初始队伍任一怪物写 false 即禁止英雄方受惊。原版普通夜袭开场英雄方必定受惊，不含禁止配置和特殊遭遇。中途召唤不会重判。与 .always_surprise true 冲突时优先级未知。见专题 49。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.can_be_surprised` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物自身能否在开场惊慌（受惊）。true 仅允许。按经验，初始队伍任一怪物写 false 即禁止怪物一方受惊。原版常规遭遇未观察到双方同时受惊。与 .always_be_surprised true 冲突时优先级未知。见专题 49。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.always_surprise` | 布尔值：`true` 或 `false` | 怪物特有。 | true：怪物方在战斗开始时必定令英雄方惊慌，不依赖常规惊慌概率；false：不提供这种强制效果。若与同队怪物的 .can_surprise false 同时存在，二者优先级目前未知；不得猜测结果，创作时应避免冲突配置。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.always_be_surprised` | 布尔值：`true` 或 `false` | 怪物特有。 | true：怪物方在战斗开始时必定惊慌，不依赖常规惊慌概率；false：不提供这种强制效果。若与 .can_be_surprised false 同时存在，二者优先级目前未知；不得猜测结果，创作时应避免冲突配置。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.can_relieve_stress_from_crit` | 布尔值：`true` 或 `false` | 怪物特有。 | 攻击本怪物打出暴击时，伤害来源能否因此减压。普通尸体关闭；不是禁止暴击。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B4:D4、游戏本体/官方 DLC 实例 |
| `.can_relieve_stress_from_killing_blow` | 布尔值：`true` 或 `false` | 怪物特有。 | 击杀本怪物时，击杀者能否因此减压。与饰品的击杀 Trigger 分开判定。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B5:D5、游戏本体/官方 DLC 实例 |
| `.can_be_summon_rank` | 布尔值：`true` 或 `false` | 怪物特有。 | true：可被视为召唤可占据站位；false：不可。Size-0 必须显式写 false，否则存在 rank 溢出崩溃风险。迂回表第 3 条 P369/X392 经知识库编写者于 2026-11-02 确认该风险边界；不表示每次省略均必定立即崩溃。针对迂回表第 9 条 P444/X492，知识库编写者于 2026-11-02 进一步确认：尤其在连锁 spawn 与自灭流程中，未显式写 false 存在 rank 溢出崩溃并进一步导致存档循环卡死、无法正常继续的风险。不将其写成每次必现，也不推断存档永久损坏或具体恢复方法。详见 Mechanics/05-size0召唤物.md。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.does_count_as_monster_size_for_monster_brain` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物 AI 计算场上怪物 Size 之和时是否计入本单位。设为 `false` 不会把实际占位改成 Size 0。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B25:D25、游戏本体/官方 DLC 实例 |
| `.does_count_as_guardable_for_monster_brain` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物 AI 是否将本单位视为守护候选。与一般守护资格 `.can_be_guarded` 区分。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B24:D24、游戏本体/官方 DLC 实例 |
| `.can_be_missed` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否允许攻击本单位时发生未命中。按原表，`false` 使对它的攻击必中；与 `.can_be_hit false` 同时设置的优先级未核实。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B21:D21、游戏本体/官方 DLC 实例 |
| `.can_be_hit` | 布尔值：`true` 或 `false` | 怪物特有。 | 怪物 `.can_be_hit false` 禁止被命中，优先于技能 `.can_miss false` 和常规保底命中；`.on_miss true` 的 Effect 仍可按自身条件生效（迂回表第 140 条 P2113–2118、P2125）。这与禁止受伤是两个不同的预设；宿命转判另见专题 51。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.is_valid_friendly_target` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否为怪物 AI 可选的友方技能目标。关闭后 AI 不把它选为友方技能目标，不等于无法受到群体 Effect。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B23:D23、游戏本体/官方 DLC 实例 |
| `.can_be_damaged_directly` | 布尔值：`true` 或 `false` | 怪物特有。 | `.can_be_damaged_directly false` 阻止常规直伤和 DOT，不是全伤害免疫。`captor`、`death`、`heartattack` 类型真伤能绕过它；只有这三种中的 `captor` 还可穿护体格挡。直接 `.kill 1` 另走死亡路径。不同于 `.can_be_hit false` 或零血不死。[高度可信] 伤害类型结论据 2026-12-11 版本核验（Win64 Build 28385、旧 Win32 V0）；详见专题 69、83。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.can_be_random_target` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否允许成为随机目标攻击的目标。与模式中的 `.is_targetable`、能否被命中分开。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B19:D19、游戏本体/官方 DLC 实例 |
| `.can_be_guarded` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否允许被守护。怪物 AI 是否选择本单位还有 `.does_count_as_guardable_for_monster_brain`；模式定向守护另见专题 86。 尸体的 ^battle_modifier:^ 单行上限是 1023 个字符；原版 518 字符行末的 ^.can_be_guarded False^ 不会因技能行的 511 限制而被截断。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B16:D16、游戏本体/官方 DLC 实例 |
| `.remove_on_retreat` | 布尔值：`true` 或 `false` | 怪物特有。 | 英雄撤退时是否移除本怪物。原表以跛行者等替换战斗举例，当前原版样本中未找到显式值。 | 静态字段表、原表释义、整合表 Battle Modifiers!B17:D17 |
| `.living_other_enemy_buffs` | Buff ID；至多 8 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 发起怪物存活时，给其他怪物提供的真光环 Buff ID 列表。多个光环的图标共用，效果和描述并存（专题 15）。真光环机制随游戏 `Update` 刷新；迂回表第78条 P1329–P1330/X1580–X1581 记录任意敌我单位个人回合结束为其中一种 `Update` 时点。在下一次 `Update` 前瞬间生成并自灭的 Size-0 不会实际获得该机制施加的 Buff。此处不等同于单独声明 `bsrc_battle_modifier` 来源的 Buff，也不推定主动施加路径或所有版本。知识库编写者于2026-11-03确认并澄清刷新时点。Cathelia 的 Abigail Williams 案例确认同一怪物 Info 可用多条 `battle_modifier:` 分行追加 `.living_other_enemy_buffs`。 | 静态字段表、Cathelia 的 Abigail Williams 案例、截图与知识库编写者于 2026-11-25 的实测确认、游戏本体/官方 DLC 实例 |
| `.living_hero_buff_instance_ids` | Buff ID；至多 8 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 发起怪物存活时，给英雄提供的真光环 Buff ID 列表。多个光环的图标共用，效果和描述并存（专题 15）。真光环机制随游戏 `Update` 刷新；迂回表第78条 P1329–P1330/X1580–X1581 记录任意敌我单位个人回合结束为其中一种 `Update` 时点。在下一次 `Update` 前瞬间生成并自灭的 Size-0 不会实际获得该机制施加的 Buff。此处不等同于单独声明 `bsrc_battle_modifier` 来源的 Buff，也不推定主动施加路径或所有版本。知识库编写者于2026-11-03确认并澄清刷新时点。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.disabled_act_out_combat_start_turn_types` | 固定候选：`nothing`、`bark_stress`、`change_pos`、`ignore_command`、`random_command`、`retreat_from_combat`、`attack_friendly`、`attack_self`、`mark_self`、`stress_heal_self`、`stress_heal_party`、`buff_random_party_member`、`buff_party`、`heal_self`、`consume_item`；后跟最多4个CombatStartTurnType | 怪物特有。 | 本怪物在场时，禁止英雄触发指定类型的回合开始 Act-out。例如 `retreat_from_combat` 约束自主撤退，不是禁止游戏玩家手动撤退。 | 静态字段表、原表释义及原版对照、整合表 Battle Modifiers!B13:D13、游戏本体/官方 DLC 实例 |
| `.ignore_hp_scale` | 布尔值：true 或 false；文档未说明省略默认值 | 怪物特有。 | 写 true 后，怪物忽略狱火等高难度的最大生命加成，不排除其他最大生命 Buff。生命反馈 size0 都应写；可从 50/50 扩到 50/100，不必靠极端倍率稀释。仍保留向下 0.99、向上 0.01 的空效果保护行。生命计算见专题 53，实际流程见专题 28。 | 新版功能文档2026-11-05；新版增补 |

## 怪物侧真光环与负量 DOT

`.living_other_enemy_buffs` 给其他怪物，`.living_hero_buff_instance_ids` 给英雄。真光环图标放在怪物大类的 `ui/` 下。多个光环实际效果与描述并存，增减益图标各最多一个，原测取后排光环怪物的贴图。资源名和测试条件见[专题 15](../../Mechanics/15-Buff源与真驱散.md)。

知识库编写者确认（2026-09-21）：怪物侧 `battle_modifier` 内的真光环机制可以带出并维持 Buff 型负数 DOT；这类 Buff 型负数 DOT 可以存在且生效。真光环机制不能直接写 Effect 型 DOT，单独指定真光环源也不等于建立真光环。普通 Effect 型和 Buff 型 DOT 同样允许负量，真光环不是负量成立的必要条件。详见[负数 DOT 当前边界](../../Mechanics/66-负数DOT与不可治愈边界.md)。

迂回表第78条 P1329–P1330/X1580–X1581 的历史观察：这类真光环随游戏 `Update` 刷新；任意敌我单位的个人回合结束是原表记录的 `Update` 时点之一。因此，若 Size-0 在下一次 `Update` 前瞬间生成并自灭，它不会实际获得该真光环所施的 Buff。该边界只适用于这一路径，不外推到主动施加的 Buff、单独声明 `bsrc_battle_modifier` 的 Buff 或所有版本。知识库编写者于2026-11-03确认原表边界，并澄清刷新属于统一的 `Update` 机制。

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\modes\bloodmoon\monsters\brigand_sapper\brigand_sapper_D\brigand_sapper_D.info.darkest:14`

```darkest
battle_modifier: .accelerate_stall_penalty False .disable_stall_penalty True .can_surprise False .can_be_surprised False .always_surprise False .always_be_surprised False .disabled_act_out_combat_start_turn_types retreat_from_combat
```

`DarkestDungeon\dlc\735730_color_of_madness\monsters\corpse_crystal\corpse_crystal_A\corpse_crystal_A.info.darkest:10`

```darkest
battle_modifier: .disable_stall_penalty False .can_surprise True .can_be_surprised True .always_surprise False .always_be_surprised False .is_valid_friendly_target False .can_relieve_stress_from_killing_blow False .can_be_summon_rank False .does_count_as_monster_size_for_monster_brain True .does_count_towards_stall_penalty False .can_relieve_stress_from_crit False
```

`DarkestDungeon\monsters\corpse\corpse_A\corpse_A.info.darkest:8`

```darkest
battle_modifier: .accelerate_stall_penalty True .disable_stall_penalty False .can_surprise True .can_be_surprised True .always_surprise False .always_be_surprised False .can_be_random_target False .is_valid_friendly_target False .can_relieve_stress_from_killing_blow False .can_be_summon_rank True .does_count_as_monster_size_for_monster_brain False .does_count_as_guardable_for_monster_brain False .does_count_towards_stall_penalty False .can_relieve_stress_from_crit False  .can_be_missed False .can_be_guarded False
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
