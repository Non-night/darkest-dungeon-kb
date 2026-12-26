# 新版 Modding Update：Buff、技能、地牢、饰品与怪癖

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


来源：2026-11-05 新版功能文档。各节同时列出后续实测和更正；旧版行为另标。

## 新版 Buff 触发器、force_negative（2026-11-05）

Buff 的附魔字段以 `_additional_effect_ids` 结尾，值是 Effect ID 字符串数组，可附条件。饰品 Trigger 用 `_additional_effects`，不能混写。下表据新版功能文档 B052–B062 和下列专项记录整理。

| 字段 | 条件与边界 |
|---|---|
| `attack_additional_effect_ids` | 攻击时触发。反击中也能触发，可引出 AWR。 |
| `friendly_additional_effect_ids` | 友方技能触发。区分两个 queue，写 AWR 视同 `queue false`。反击是攻击技能，不触发本项。 |
| `move_skill_additional_effect_ids` | 战斗中使用移动技能时触发。 |
| `attack_crit_additional_effect_ids` | 攻击暴击时触发，包括反击暴击；可引出 AWR。 |
| `melee_attack_additional_effect_ids` | 近战攻击时触发，包括近战反击；可引出 AWR。 |
| `ranged_attack_additional_effect_ids` | 远程攻击时触发，包括远程反击；可引出 AWR。 |
| `riposte_additional_effect_ids` | 反击触发。写 AWR 实际按 `queue false`。 |
| `riposte_crit_additional_effect_ids` | 反击暴击触发。写 AWR 实际按 `queue false`。 |
| `on_dodge_additional_effect_ids` | 闪避时触发。与 `attacking_monster_type` 组合有未触发报告，见下文。 |
| `was_hit_additional_effect_ids` | 受击时触发。推断得出（Steam Win64 Build 28385）：`performer` 是受击英雄，默认目标 `target` 是攻击他的怪物。与 `attacking_monster_type` 组合有未触发报告，见下文。 |
| `was_hit_all_heroes_additional_effect_ids` | 受击类的 `heroes` 指友方，不固定指英雄。 |
| `was_hit_all_monsters_additional_effect_ids` | 受击类的 `monsters` 指敌方，不固定指怪物。 |
| `kill_performer_additional_effect_ids` | 击杀者触发。文和实测：搭配 `monsterType` Rule 时无法触发，见下文。 |
| `kill_all_heroes_additional_effect_ids` | 击杀类的 `heroes` 指英雄阵营。 |
| `kill_all_monsters_additional_effect_ids` | 击杀类的 `monsters` 指怪物阵营。 |
| `riposte_kill_additional_effect_ids` | 反击击杀触发。 |
| `was_killed_additional_effect_ids` | 死亡时触发，死亡单位既是 `performer` 也是 `target`。 |
| `was_killed_all_heroes_additional_effect_ids` | 死亡类的 `heroes` 指英雄阵营。 |
| `was_killed_all_monsters_additional_effect_ids` | 死亡类的 `monsters` 指怪物阵营。 |
| `quest_start_additional_effect_ids` | 任务开始时触发。重启游戏后读回进行中的任务会再触发一次，见下文。 |
| `combat_start_additional_effect_ids` | 正常开战时晚于模式开战效果。模式施加的附魔 A 本次能触发，A 新施加的附魔 B 本次不能连带触发。切模式另有前置要求。单机 Win64 Build 28385：普通地图英雄传送离战后，匹配中断记录恢复原战斗，若本战已处理开战附魔且标记随之恢复，双方都不重放，离场后新增的也不补。新遭遇另判，见专题 92。 |
| `turn_start_additional_effect_ids` | 个人回合开始时触发，早于愈合、流血、腐蚀；与 `act_out` 的先后待测。反击不触发。新引出的回合开始附魔下回合才有机会触发。 |
| `turn_end_additional_effect_ids` | 个人回合结束时触发，早于 `round`／`after_turn` 扣减。Win64 Build 28385，英雄按 End Turn 时，原生燃烧先结算，附魔中的 `.cure_burn 1` 只能清除余量。另测英雄在未击杀攻击中自施的单阶段 `after_turn_attack` 型 AD：原生燃烧早于 AD 完成效果，AD 又早于本附魔，两者内部 Effect 均为 `.queue false`。ET26 不结束回合的自身技能内扣光行动点时未触发；ET27 两个回合结束附魔各自配置治疗和倒扣，未见相互阻断。两组游戏 Build 未独立核实。ET28（Win64 Build 28385）友方自身技能正常结束，单阶段 `after_turn_friendly` 型 AD 完成效果内 `.initiative_change -9 .queue true`，不阻止本附魔结算。见专题 09、17。移动、跳过仍触发本附魔，撤退失败不触发。饰品同类 Trigger 在这三种情况下均不触发。 |
| `round_end_additional_effect_ids` | 整轮结束时触发，早于 `after_round` 扣减。 |
| `battle_finished_successfully_additional_effect_ids` | 战斗成功结束时触发。需要撤退时也清理的效果须另查撤退路径。 |

- 同次技能对同一技能目标，技能类附魔（攻击类、友方技能类）引出的 Effect 应与技能内 Effect [共享原始骰点](51-Effect概率骰子共享与隔离.md#技能类附魔与技能内-effect-的概率共享)（经验判断，尚未严谨测试，尚未发现反例，游戏 Build 未核实）。不据此推及整张触发器表。
- 反击中，攻击、攻击暴击、近战和远程附魔可引出真正的 AWR。若只允许反击，配合反击 Rule。反击附魔和反击暴击附魔自身写的 AWR 则落在 `queue false`。饰品对应的四类进攻 Trigger 也有反击时错误引出 AWR 的实测，但不引出它们的普通 queue，见[饰品专题](48-饰品AdditionalEffects触发与顺序.md#反击与攻击类-trigger-的异常边界)。
- 回合开始的先后由新版文档 B059–B060 和迂回表第 55 条分别给出，详见[持续时间与结算](17-Buff持续时间类型与实际清除.md)。旧“无限式”不能在同一回合连锁触发；可以跨回合递推，或用 `effect_chance` 控制预先写好的同回合分支。
- 自疗附魔与抑制 Buff 的同一时序施加先后及 `round`／`after_turn` 类型组合均有实测，分时序施加未测。[原生燃烧对照](17-Buff持续时间类型与实际清除.md#原生燃烧回合结束附魔与硬减伤的结算顺序)用 End Turn 验证了两种扣时都晚于附魔。[未击杀攻击对照](17-Buff持续时间类型与实际清除.md#未击杀攻击中的燃烧actordot回合结束附魔与扣时)只测了单阶段 AD 的完成分支，不类推其他类型、推进分支或内部 `.queue true`。两批均未比较两种扣时的先后。另见[友方 AD 实测](17-Buff持续时间类型与实际清除.md#友方-ad-完成效果倒扣行动点)（ET28）：完成效果内倒扣时，回合结束治疗仍能生效。轮次结束、模式先后、自驱散与触发边界见[附魔时序](92-附魔自附魔时序与 AWR 边界.md)。

### 死亡附魔与战后掉落

**逍逍客实测：英雄侧的三种死亡附魔直接调用 `.gain_loot`，均未见对应掉落。**

测试涉及 `was_killed_additional_effect_ids`、`was_killed_all_heroes_additional_effect_ids`、`was_killed_all_monsters_additional_effect_ids`，目标写法试过 `.target performer` 和 `.target target`。死亡后有明显卡顿。卡顿本身不能证明已经抽表。

这次测试只涉及死亡附魔，不代表击杀附魔或饰品 Trigger 的结果。水月测到能正常结算的是[战斗成功结束时的效果](19-Effect性质不够确定.md)，与死亡时直接调用不同。

来源：逍逍客 16:04:49–16:09:27 的聊天记录，游戏 Build 未核实。

### 任务开始附魔在重启读档时重触发

据知识库编写者转述，YuriRoseHime 于 2026-12-03 实测：重启游戏后读回进行中的任务，`quest_start_additional_effect_ids` 会再次触发。具体构建号、测试配置和其他读档方式的表现待核。

- 想在读档时补回会消失的 Buff，可让这个附魔的 Effect 在需要时重新施加。前提是承载附魔的 Buff 在读档时有效，并能避免给仍存在的目标 Buff 重复叠加。
- 想让某个 Effect 每次任务只生效一次，可考虑用 `effect_chance` 阻断重放。需验证抑制状态能跨重启保留、读档时早于附魔生效、能修饰对应 Effect，并在下次任务开始前清除。

两种写法均来自测试后的讨论，具体实现待专项实测。

### `monsterType` 与击杀附魔

文和实测，Buff 使用 `rule_type: "monsterType"` 时，击杀附魔 `kill_performer_additional_effect_ids` 无法触发。记录范围限于文和测试的击杀附魔组合。具体测试配置和失效原因尚未确认。知识库编写者于 2026-11-24 转述。

### 普通受击附魔的施术者与默认目标

**推断得出｜Steam Win64 Build 28385。** 怪物 A 攻击并命中英雄 B，B 身上的 `was_hit_additional_effect_ids` 引出 Effect 时，按受击英雄的视角选目标：

- `.target performer` 选受击英雄 B（附魔持有者），`.target performer_group` 选英雄全队。
- `.target target` 选发起攻击的怪物 A，`.target target_group` 选怪物全队。

“默认目标”指附魔传给 Effect 的 `target`，不是说可以省略 `.target`。如写 `.swap_source_and_target true`，先选定目标，再逐个交换施受。见 [Effect 目标映射](../Effect/keyword/Effect.target.md)。

[饰品受击 Trigger](48-饰品AdditionalEffects触发与顺序.md#was_hit_additional_effects被命中-trigger) 的施受关系有代码表明文依据。新版功能文档 B052–B053、B056 将普通受击列为对应的 Buff 触发器，未单列其施受关系；这里据此类推。上述两个 `_group` 是普通受击附魔内的 Effect 选人方式，不是另两种 `was_hit_all_*` 受击入口。是否满足 `attacking_monster_type` 是另一个问题，见下节。

### 被某类怪物攻击 Rule 与闪避、受击附魔（待复测）

VIN 于 2026 年 11 月 19 日报告，在“被某类怪物攻击”条件下测试闪避和受击触发器，两者均未观察到生效。按现有字段对照，疑似为 `attacking_monster_type` 分别搭配 `on_dodge_additional_effect_ids` 和 `was_hit_additional_effect_ids`。测试配置、版本、条件和 Effect 是否通过无条件对照均待核对，适用范围目前限于该次社区观察。


### 战斗开始切换英雄模式（2026-11-05）
Buff 的 `combat_start_additional_effect_ids` 若对英雄侧切模式，按知识库编写者2026-11-08修正：须先在模式战斗开始效果中召唤 size-0，由其在自身 Spawn 通过 Effect 自加行动点（不能用 `.bonus_action_next_turn true`、天然回合或召唤自带行动点代替），再由自身生命反馈实际引出任一 Effect，以打通临时通路。**反馈输出不必是切模式；通路已打通后，战斗开始附魔可直接切模式。** 没有打通时会在战斗开始崩溃。通路只保持到存档重启，各可能切模式的模式均须配置前置流程；因此推荐在模式战斗开始原流程里直接完成切模式。

饰品战斗开始效果的原有前置流程要求保留，不因 Buff 附魔这组实测而自动扩充其直接调用边界。完整加动条件、存档生命周期及来源见[战斗开始切模式流程](28-spawn、生命反馈与size0执行链.md)。

`force_negative: true` 强制按减益显示，不改变 `amount`。`force_positive` 则强制按增益显示。两者同时为真时的优先级未知。


## effect_chance

2026-11-05 更新（Build 28385）新增，见新版功能文档 B064–B065。它按 Effect 名修饰概率，与流血、腐蚀、眩晕等状态施加率不是同一项。涉及 `act_out` 时分开判断，见[专题 06](06-ActorDot.md)。

- `"stat_type": "effect_chance",`
  `"stat_sub_type": "example_effect_id",`

修改指定 Effect 的触发概率，可与其他状态施加率叠加。
例如，名为 `Bleed 5` 的 Effect 会同时受到 `effect_chance` 和 `bleed_chance` 的影响。

来源段落：B064, B065；社区资料。

## crit_dmg

暴击伤害 = [(基础最大伤害×技能伤害倍率＋固定值伤害增减)×(1＋百分比伤害增减)＋固定值暴击伤害增减]×(1＋百分比暴击伤害增减)×全局暴击伤害倍率×(1＋目标身上的易伤)。

这里乘的是**倍率**，不是直接乘 `.dmg` 的带符号百分数。没有站位差分时，`.dmg -60%` 表示乘 0.4，`.dmg 0%` 表示乘 1。

`crit_dmg_add` 在普通百分比增伤之后加入，不受 `damage_high` 的普通乘算区放大；它不能完全替代 `combat_stat_add` 的 `damage_high`。`crit_dmg_multiply` 再独立相乘，两项都早于全局暴击倍率。取整细节未给出。

例如全局倍率 1.5、没有额外百分比暴伤和易伤时，固定暴伤 +10 会多造成 15 点伤害，而不是增加 10 个百分点。把 150% 提高到 200%，需额外乘 4/3，即 `amount` 约为 0.3333，不是 1.3333。

证据：新版文档 B066–B067、知识库编写者 2026-11-05 转述的后续社区测试（测试者和构建号未注明）。

新版文档 B066–B067 给出通用顺序，以上社区测试补充两种暴伤在公式中的具体位置。

- `"stat_type": "crit_dmg_multiply"`／`"stat_type": "crit_dmg_add"`

提高暴击时的伤害。注意：这里不区分 `damage_low` 和 `damage_high`，并且在暴击伤害倍率之前应用。

来源段落：B066, B067；社区资料。

## heal_crit_chance

- `"stat_type": "heal_crit_chance_add"`／`"stat_type": "heal_crit_chance_multiply"`

修改施术者治疗发生暴击的概率。

来源段落：B068, B069；社区资料。

知识库编写者 2026-12-15 勘误：治疗源决定基础治疗暴击率，普通攻击暴击率不改变它。施术者的专用 Buff `heal_crit_chance_add` 按固定值加减治疗暴击率，`heal_crit_chance_multiply` 按倍率修正。基础值及暴击开关见[专题 27](27-治疗源与真吸血.md#治疗源与基础治疗暴击率对照)。

## hp_heal_amount_received

- `"stat_type": "hp_heal_amount_received"`

类似于 `hp_heal_amount`，但对受到的治疗增加固定数值。

来源段落：B070, B071；社区资料。

## disable_combat_skill

- `"stat_type": "disable_combat_skill",`
  `"stat_sub_type": "skill_id",`

**按技能 ID 禁用也能正负相抵。** `stat_sub_type` 填实际技能 ID。对持有者身上指向同一技能 ID 的 `disable_combat_skill`，将当前有效的 `amount` 相加：**合计大于 0 才禁用，小于或等于 0 不禁用**。例如 +2 与 −1 合计 +1，仍禁用；+1 与 −1 正好抵消为 0，或 +1 与 −2 合计 −1，都不禁用。

知识库编写者确认上述规则，并在 Steam Win64 Build 28385 的 Mod 中实际验证：两个不同 Buff 指向同一技能 ID，正负值抵消到 0 后，该项不再禁用技能。

按技能属性禁用的 `disable_combat_skill_attribute` 按同一效果类别求和，阈值相同。不能据此推断两种禁用可以交叉抵消。

知识库编写者建议：按技能 ID 做冷却或解锁，避免属性标志物不够用或与怪物的标志物冲突。新版功能文档 B072–B073 说明，新字段没有旧字段的定义模式问题，不代表旧字段本身已修复。

## hp_dot_burn_decay_percent

- **"hp_dot_burn_decay_percent"**

现在，当数值为正时，会提高燃烧层数的衰减速率。

来源段落：B074, B075；社区资料。2026.12.12 整合版 `Buff Types!D111` 补充：负值减慢衰减。没有给出新公式或上下限，不使用旧版公式；默认衰减和野火范围见[专题 17](17-Buff持续时间类型与实际清除.md#effect-型燃烧的持续时间与两类燃烧的结算)。

## ignore_stealth

- **"ignore_stealth"**

现在会遵循 Rule。但要注意，如果在点击技能之后、选定目标之前，Rule 条件发生了变化，绕过潜行的能力不会随之更新。
例如，“火把亮度高于 50 时无视潜行”：满光时选择技能，就能选取潜行怪物。此后若把火把熄灭至 0，这些潜行怪物仍可被选中，除非先改选其他技能。

知识库编写者补充：道具使用一定会打断技能选中状态；因此文档所述点击技能后条件变化但选择未刷新的窗口，不包括中途已使用道具的情况。

来源段落：B077, B078；社区资料。

## hp_dot_heal

- **"hp_dot_heal"**

即 Buff 写法的愈合：当其 Rule 涉及字符串时，不再崩溃。
例如“处于流血状态”。
施加它时，如果 Rule 未满足，也不再显示浮字。

文档明确修复Buff型愈合的字符串Rule崩溃与条件不成立时的施加pop；其他Buff型DOT同类问题可能也已修复，只是知识库编写者推测，未确认为全部修复。float Rule把持续回合数误作参数显示的旧问题也未由文档明确宣布修复。

来源段落：B079, B080；社区资料。

## force_negative

- **"force_negative": true**

类似于 `force_positive`，但将 Buff 显示为减益。

来源段落：B082, B083；社区资料。

## additive_props

- 地牢目录现在接受以下格式的 props 文件：

**example_id.cove.1.props**
这些文件会向奇物、陷阱等的生成池中追加内容，而不是替换基础文件。
注意：与 mash 文件类似，文件名中的数字代表其生效的难度。
现在可以很方便地向随机生成的任务中添加 Mod 奇物。

知识库编写者明确：这种加载方式允许同地区奇物Mod叠加兼容，而非相互覆盖；仅指按新格式追加池的路径，不推定任意同名文件均合并。

来源段落：B086, B087；社区资料。

## dungeon_bgm

- 地牢音频文件现在使用以下格式的 FMOD 事件：

**event:/music/mus_battle_example_dungeon_id_hallway**
这意味着 Mod 地牢不再都需要引用同一个事件。

来源段落：B088, B089；社区资料。

## ignore_hp_scale

- **battle_modifier: .ignore_hp_scale True**

使怪物忽略狱火及其他 NewGame+ 难度带来的最大生命值增加。

知识库编写者要求：所有使用生命反馈的size-0必须添加battle_modifier: .ignore_hp_scale true。不再要求小初始HP加极大最大HP稀释难度加血；可直接50血启动、最大HP扩展到100且不回血后继续。仍必须保留0.99向下及0.01向上空Effect防错，按所用方向配置。文档直接保证的是Stygian及其他NG+难度加血，不等于免疫任意最大HP Buff。

来源段落：B090, B091；社区资料。

## monster_damage_floor

- 怪物受到的伤害不再能变为负数；与英雄类似，最低只能降低至 0。

来源段落：B092；社区资料。

## specific_recruit

- 城镇事件：新增类型：

`"type": "specific_recruit",`
`"string_data": "example_hero_id",`
`"number_data": 4`
生成 1 名指定英雄职业、指定等级的新兵。可以写入多个条目，使同一事件支持提供不同英雄。

来源段落：B094, B095；社区资料。

## event_cost

- 城镇事件：**"event_cost"** 类型

现在支持 `embark_party_buff` 类型：相关费用支付之前，Buff 不会生效。实际机制和城镇事件界面显示均已支持此行为。

来源段落：B096, B097；社区资料。

## stagecoach_fix

- 马车：修复当所有可招募职业都限制为每队最多 1 名时发生的崩溃。

来源段落：B098；社区资料。

## ai_valid

- **.ai_valid False**

定义后，该技能不会在失控行为（Act-Out）或被魅惑／心控时被选用。

来源段落：B101, B102；社区资料。

知识库编写者补充创作要求。所有带无动画切换的英雄技能（含翻页）以及无限使用且不结束回合的英雄技能，都必须在 `combat_skill:` 写 `.ai_valid false`，防止 Act-Out 或魅惑／心控选用。

凡用英雄移动技能承载 `.battle_complete_combat_skill_id` 脱战返回，都必须设置 `.ai_valid false`，包括官方移动。见[官方移动专题](61-官方移动按钮与技能定义组合.md)。

岩姐核验（知识库编写者转述）：设置 `.ai_valid false` 的技能仍可由 `mode:` 的 `.battle_complete_combat_skill_id` 在脱战时自动调用，脱战返回正常。适用来源对话时最新的官方未修改 64 位在线版，未标数值构建号。

## counts_towards_skill_limit

- **.counts_towards_skill_limit False**

定义后，该技能不计入英雄可装备技能数量的上限。

来源段落：B103, B104；社区资料。

## skill_visible

- **.skill_visible False**

定义后，该技能不会出现在角色面板或升级菜单中，仅在战斗中可见。

知识库编写者建议：可用于只在特定状态出现、无需升级的技能；若要提供升级效果，需要单独迂回设计。

来源段落：B105, B106；社区资料。

## force_selection

- **.force_selection True**

定义后，该技能无法被取消选用。类似于 `.can_select_combat_skills false`，但只作用于这一个技能。

来源段落：B107, B108；社区资料。

## camping_effect

- `"selection": "individual",`

`"requirements": [],`
`"chance": {"code": "a", "amount": 1.0},`
`"type": "effect",`
`"sub_type": "example_effect_id",`
`"amount": 0`

使用时调用指定 ID 的 Effect。
应避免用它杀死英雄、移动英雄位置、召唤敌人、捕获英雄或魅惑／心控英雄。

知识库编写者2026-11-05补充：扎营Effect中“避免杀死英雄”的警告不只针对.kill／Kill效果，也包括伤害致死；真伤也有可能杀死处于死亡之门的英雄，不能因没有使用.kill就认为安全。这里保留“可能”，不表述为必定死亡。

来源段落：B110, B111, B112；社区资料。

## camping_has_description

- **"has_description": false**

作为某个扎营技能效果类型的字段定义时，隐藏该效果的提示文本。

来源段落：B113, B114；社区资料。

## trinket_triggers

饰品新增了以下触发器。

- `"move_skill_additional_effects"`
- `"quest_start_additional_effects"`
- `"combat_start_additional_effects"`
- `"turn_start_additional_effects"`

来源段落：B117, B118；社区资料。

## trinket_buff_source

另外，所有触发器不再强制为其引出的 Effect 指定 Buff 来源。

来源段落：B119；社区资料。

## quirk_icons

- 当英雄具有多个带状态栏图标的怪癖时，这些图标不再重复显示。

来源段落：B121；社区资料。

## quirk_portrait

- 所有怪癖现在都能像猩红诅咒一样修改英雄头像和角色面板，使用以下路径：
  `shared/character/“disease_overlay_quirk_tag_id.png”`

`shared/hero/“portrait_icon_quirk_tag_id.png”`
图中这个修改版的 Bad Humors（原病名保留）把疾病面板变成了蓝色。

来源段落：B122, B123；社区资料。

## evolution_duration_type

- `"evolution_duration_min": 10,`

`"evolution_duration_max": 10,`
**`"evolution_duration_type": "combat_end",`**
将怪癖／疾病的进化进度计时方式，从默认的回合改为其他方式。目前只支持：
**`"combat_end"`／`"quest_end"`**。

来源段落：B124, B125；社区资料。

## crit_dmg_post_crit_test_20261105

YuriRoseHime 的早期测试得到 150% × 1.10 = 165%。乘法交换顺序后结果相同，这个例子不能证明固定暴伤在全局暴击倍率之后加入，也不能确定两个乘数的执行顺序。知识库编写者于 2026-11-05 撤回这一解释，保留文档 B067 的倍率前应用规则。后续测试又明确了固定暴伤先于新增百分比暴伤，详见本页 `crit_dmg`。

## 清除指定怪癖替代进化到空

优先用 `.cure_quirk_tags <标签ID>` 代替旧的“进化到空”。按标签移除所有匹配的黄癖、红癖和疾病，不是按任意怪癖 ID 精准删除。只想移除一个时，应先核对还有哪些条目共用该标签。依据：知识库编写者明确确认及[字段说明](../Effect/keyword/Effect.cure_quirk_tags.md)。

## 尚未确认

新增7类Buff stat_type的存档数字ID与默认amount分类未提供

燃烧衰减正值加快、负值减慢，具体公式与上下限未提供

新trigger完整相互顺序与全部调用目标细节未提供
