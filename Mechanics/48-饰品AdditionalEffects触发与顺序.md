# 饰品 Additional Effects 触发与顺序

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 2026-11-05 新版更新

新增四个饰品 Trigger：移动技能 `move_skill_additional_effects`、任务开始 `quest_start_additional_effects`、战斗开始 `combat_start_additional_effects`、个人回合开始 `turn_start_additional_effects`。所有饰品 Trigger 不再强制 Buff 来源。新增四项的相对排序未提供，不能从旧顺序表推定。四项的[背包触发条件均待测](#饰品轮次结束-trigger-的-is_in_inventory)。

详见[新版字段与修复](96-新版Modding更新Buff技能地牢饰品怪癖.md)。

## 当前剩余次数、初始上限与减少次数

`.set_trigger_limit N` 把目标饰品的**当前剩余次数设为 N**。饰品定义里的 `trigger_limit` 是初始上限，后续可获得超过初始值的次数。不要与技能次数、饰品持有数量 `limit` 混用。

- 目标是饰品，可按调用场景使用 `this_trinket` 或 `other_trinket`。
- `.trigger_limit_minimum_decrease` 和 `.trigger_limit_maximum_decrease` 分别是本次减少量的下界和上界，对应的 increase 字段规定增加量。两者都不是剩余次数的上下限。
- 知识库编写者推测最多减到 0。减少量如何抽取、只填一端、减量超过余量、负值和存档重置行为仍未确定。

来源：新版文档 B047–B050和知识库编写者 2026-11-05 补充。设置当前余量的功能在此次更新前就已存在。

## 饰品目标不等于饰品静态附魔上下文

知识库编写者 2026-11-11 的技能直接引用和饰品静态 Buff 附魔测试中，`this_trinket` 和 `other_trinket` 都没有生效。饰品提供静态 Buff 不等于由饰品 Trigger 发起调用。

在上述测试配置中，`this_trinket` 没有额外的目标标题，`other_trinket` 有。**饰品 Trigger 的描述不同**：Build 28385 简中 `this_trinket` 显示“此饰品： ”（含末尾空格，UTF-8 共 13 字节）。[描述专题第 25.2 节](100-技能描述容量拼接排版与面板战斗可见性.md#252-每组trigger的具体包装与空白)记录了包装规则。

饰品条目可以通过多种 `*_additional_effects` 数组，在相应行为发生时额外调用 Effect。

## 技能调用饰品登记的 Effect

知识库编写者于 2026-11-28 实测。饰品设 `trigger_limit: 3`，在 `was_killed_additional_effects` 数组中登记 `test_trinket_use`，佩戴者的自疗技能也在 `.effect` 列表中引用 `test_trinket_use`。两处引用共用这一条 Effect 定义。

```text
effect: .name "test_trinket_use" .target "this_trinket" .chance 100% .on_hit true .on_miss true .queue true .is_trigger_effect true
```

装备饰品后在战斗中使用该技能，实测饰品的剩余触发次数下降。`other_trinket`、经 Buff 附魔调用、其他登记数组、次数耗尽后的变换以及概率与抗性规则仍待分别验证。

## 英雄 effect_chance 对 this_trinket 概率的影响

**英雄身上的 `effect_chance` 不能修改饰品 Trigger 对 `this_trinket` 调用的 Effect 概率。** 失效的是这项修正，不是 Effect 自身的 `.chance`。`other_trinket` 和常规单位目标另看各自路径。

依据 YuriRoseHime 的反馈和知识库编写者的确认（2026-11-17 13:03–13:14，构建未记）。

### 静态 Buff 的补充测试反馈（暂行）

YuriRoseHime 于 2026-11-17 13:21:52 补测：静态 Buff 的 `effect_chance` 也没能修饰目标为 `this_trinket` 的 Effect。原话没说明静态 Buff 的载体与完整调用参数，暂按该例使用。

## 与技能 Effect 的关系

queue／AWR 的相对分层仅针对技能自身及技能类 Trigger、技能类附魔，即攻击类与友方技能类；其他 Trigger 和附魔均不在这套相对分层的适用范围内，须按各自调用节点和专项结论判断。不能因 Effect 定义写有 queue／AWR 就套用通用表，也不能反过来把所有其他调用一概说成完全没有时序。友方技能类可区分两个 queue，但没有独立 AWR。

以下仅以攻击技能 Trigger 为例：

```json
"attack_skill_additional_effects": [
  "example_effect_a",
  "example_effect_b"
]
```

可将其理解为：当上述技能类饰品 Trigger 成立时，数组中的 Effect 被拼接到本次技能自身的 Effect 之后执行。

- 数组元素填写 Effect 名称。
- 同一数组内的多个 Effect 按引用顺序参与执行，使用方式与技能 `.effect` 列表相近。
- 在相同大时序下，由攻击类／友方技能类饰品 Trigger **直接发起**的 Effect **永远晚于技能自身同一时序的 Effect**。
- 这条“晚于技能 Effect”的结论只用于同时序比较；仍需先检查 AWR、普通 `queue false`、`queue true` 等大时序，不能用 Trigger 分类顺序覆盖 Effect 自身的大时序。

## 饰品 Trigger 直发 Effect 与附魔/Size-0 链的时序边界

知识库编写者补充（2026-09-25；2026-12-12限定为攻击类／友方技能类）：上面的“饰品 Trigger 晚于同层技能时序”只适用于**严格由饰品 Trigger 直接发起的 Effect**，不能继续套用到下游调用链。以下几类都不属于饰品 Trigger 直发 Effect：

- 饰品 Trigger 直接带出的附魔，随后由附魔上的 `attack_additional_effect_ids` 等机制调用的 Effect；
- 饰品 Trigger 召唤的 size-0 的 `spawn` 或生命反馈（`hp_reaction`）中带出的 Effect；
- 饰品附魔召唤的 size-0 的 `spawn` 或生命反馈中带出的 Effect。

在 size-0 的 `spawn` 和生命反馈中继续带出的 Effect，其自身定义行所写的时序不能用来独立决定它处于哪一层；这些 Effect 应视为紧随真正触发它们的上游 Effect。对大多数情况而言，它们所处的时序层取决于召唤该 size-0 的召唤 Effect 所处的时序层，而不是下游 Effect 自己写出的时序字段。

若 size-0 会长期存在，则其生命反馈的时序取决于**真正引发生命变化并触发生命反馈的那个 Effect**；不能一律按最初的召唤 Effect 或饰品 Trigger 的时序固定处理。上述边界仍须结合实际调用方、是否发生附魔、size-0 是否已入场、生命变化来源以及死亡/清理时序逐项核对。

## AOE 与重复调用

先数技能命中目标，再数每个饰品 Trigger 的实际触发次数和同名 Effect 的引用次数，最后看每次效果落到谁身上。若每次都给施术者全队，四个目标各触发一次，就会给每位队友四次。当前用户未说明是否要按命中数叠加，且会影响设计时，先确认再选 `.apply_once`。

## 进攻向饰品 Trigger 共用 apply_once 次数

第 294 条 P5355–5368，YuriRoseHime 对照（构建未记）。下列四种饰品入口在**同一次普通进攻**中，共用同名 Effect 的 `.apply_once true` 限制：

- 攻击 `attack_skill_additional_effects`；
- 按技能类型匹配的近战 `melee_attack_skill_additional_effects` 或远程 `ranged_attack_skill_additional_effects`；
- 攻击暴击 `attack_crit_additional_effects`。

| 同名 Effect 写法 | `.apply_once true` | `.apply_once false` 或省略 |
|---|---|---|
| 单体，攻击 Trigger 内写了 k 次 | 至多一次 | 命中后 k 次 |
| 群攻，攻击 Trigger 内写了 k 次 | 整次进攻至多一次 | k × 命中目标数 |
| 多个上述入口同时成立 | 合计至多一次，不按入口重置 | 对每个入口分别算“引用次数 × 实际触发次数”再相加 |

**推算例**：近战群攻击中 3 人，其中 1 人被暴击。攻击入口写 A 两次，近战与暴击入口各写 A 一次，均可生效且没有别的筛选。不去重是 `2×3 + 1×3 + 1×1 = 10` 次；去重是 1 次。次数指 A 的执行，不是最终接受效果的单位数。

不要把此式套给饰品受击、击杀、Buff 附魔或反击。反击暴击时四入口同名 AWR 执行两次是第 295 条的独立特例。首目标未命中与站位过滤消费次数的区别见[专题 02](02-target与群攻重复.md#命中顺序未完全确认)。

## 多种饰品 Trigger 同时成立时的分类顺序

同一个英雄身上的饰品在同一技能或行为中同时触发多种 `additional_effects` 时，Trigger 分类按下列顺序从前到后执行：

| 顺序 | 字段 |
|---:|---|
| 1 | `friendly_skill_additional_effects` |
| 2 | `attack_skill_additional_effects` |
| 3 | `melee_attack_skill_additional_effects` |
| 4 | `ranged_attack_skill_additional_effects` |
| 5 | `attack_crit_additional_effects` |
| 6 | `riposte_skill_additional_effects` |
| 7 | `kill_performer_additional_effects` |
| 8 | `kill_all_heroes_additional_effects` |
| 9 | `kill_all_monsters_additional_effects` |
| 10 | `was_killed_all_heroes_additional_effects` |
| 11 | `was_killed_all_monsters_additional_effects` |
| 12 | `was_hit_additional_effects` |
| 13 | `was_hit_all_heroes_additional_effects` |
| 14 | `was_hit_all_monsters_additional_effects` |

该表确认的是 **Trigger 分类之间**的优先顺序，不是把表内所有类别都分成 AWR／queue false／queue true 三层；受击、击杀、阵亡等不纳入前述技能类相对分层。各 Trigger 的成立条件、击杀归属、尸体处理和目标集合按下文的具体测试区分。

**没有出现在上述表格中的其他 Trigger，其相对时序一律视为未知。** 不得根据字段名称、文件排列、饰品装备槽或原版常见写法将其擅自插入该顺序表。

`.battle_complete_combat_skill_id` 脱战自动调用官方移动时，会触发饰品的 `friendly_skill_additional_effects`。同一调用的友方技能附魔待测。见[脱战自动技能专题](72-skill-rule时效与全场范围.md)。

## `melee_attack_skill_additional_effects`：近战攻击技能 Trigger

```json
"melee_attack_skill_additional_effects": [
  "example_effect"
]
```

该字段在饰品佩戴者使用 `.type "melee"` 的**攻击技能**时进入触发链：

- 只有技能类型属于近战攻击时，才满足该 Trigger 的分类条件；
- 攻击未命中时仍会进入 Trigger 调用链，数组中各 Effect 最终是否执行由其自身的 `.on_hit`、`.on_miss` 等条件决定；
- 不能把 Trigger 名称理解为“只有命中后才开始调用”；
- AOE 技能按每个技能目标分别触发，因此仍然存在同一最终受术者被重复执行的风险；
- 若 Trigger Effect 指向佩戴者、施术者队伍或其他重叠目标，应检查 `.apply_once true`，并在当前用户未说明能否随目标数叠加时先确认设计意图。

正常反击不会正常触发该 Trigger；但反击可能错误触发其中处于 AWR 时序的 Effect，见后文异常边界。

## 饰品受击 Trigger 的固定时序

`was_hit_additional_effects` 及另外两种 `was_hit_*` 受击 Trigger 的直接 Effect：

**攻击者技能 queue false → 饰品受击 Trigger Effect（queue 无意义）→ 攻击者技能 queue true。**

将受击 Effect 写成 queue false 或 queue true 都不能改变这个插入点；写 AWR 也不能提前干预本次已经结算的直伤。先前把所有饰品 Trigger 都按各自 queue／AWR 放入通用表的说法已纠正。此结论不规定其他非技能类 Trigger／附魔的执行位置。

迂回表的饰品受击治疗测试采用“受击回复3点生命，但眩晕时不回复”的配置，使用二段式抑制而非治疗源类型抑制；骷髅兵普攻附带眩晕：

| 攻击者眩晕 Effect | 饰品受击治疗 Effect | 观察 |
|---|---|---|
| queue true | queue true | 治疗触发，受击治疗早于攻击者 queue true 的眩晕 |
| queue false | queue false | 治疗未触发，受击治疗晚于攻击者 queue false 的眩晕 |
| queue false | queue true | 治疗未触发，改写受击 Effect 的 queue 不改变上述关系 |

来源：《暗黑地牢迂回代码整理2026-08-04-1833》同名专节，Word XML 段落 3661 起；该文后文“怪物 info 受击反馈”备注亦明确排除受击 Trigger 的通用 queue／AWR 分层。2026-12-12 知识库编写者再次澄清技能类 Trigger／附魔的适用范围。历史测试的具体游戏 Build 未载明，本次只整理已有测试并修正范围，未新增实机测试。

饰品受击 Trigger 召唤与攻击方召唤重叠时会有崩溃风险；即使 size0 写了 `.can_be_summon_rank false`，也不能排除自灭或扣到零血死亡引发的崩溃。改写受击 Effect 的 `queue` 不能移动这个触发点。不自灭、反击 Trigger 和空位不足的对照见[专题 28](28-spawn、生命反馈与size0执行链.md#受击饰品与攻击方同时召唤)。

## `was_hit_additional_effects`：被命中 Trigger

```json
"was_hit_additional_effects": ["When hit Self heal trigger effect"]
```

- 该 Trigger 对应**饰品佩戴者被来袭攻击成功命中**，不是佩戴者攻击别人成功命中；佩戴者成功闪避该次攻击时不触发。此处只确定该攻击命中条件，不由字段名称推定 DOT、真伤或其他受击路径。迂回表第70条 P1245–P1248/X1462–X1465 及官方 Fire's Edge 实例支持该方向；知识库编写者于2026-11-03确认纠正旧反向表述。
- **受击 Trigger 的施术者与默认目标**：怪物 A 命中佩戴饰品的英雄 B 时，`.target performer` 选受击英雄 B，`.target target` 选攻击者 A。这里按饰品触发时的身份选人，不沿用原攻击技能的施受关系。依据：2025-08-17 校对版代码表 `Trinket Effects Triggers!C11、E11:F11`（`target: attacker | performer: hero`）。
- 将被调用 Effect 的 `.on_miss` 写为 `false` 或 `true`，都不能把 `was_hit_additional_effects` 改造成“佩戴者闪避时触发”；Trigger 的成立条件在调用 Effect 之前已经决定。
- 命中判定与 Effect 自身 `.chance`、抗性和 `.on_hit`／`.on_miss` 是不同门；Trigger 成立不代表数组中的每条 Effect 必定成功。

上面的引用来自官方 Fire's Edge 的 `rw_charcoal_effigy`，位于 `DarkestDungeon/dlc/4964110_fires_edge/features/runaway/trinkets/runaway.entries.trinkets.json:63-66`；其 Effect 位于同一 DLC 的 `effects/runaway.effects.darkest:110`，含 `.target "performer" .heal 3 .on_hit true .on_miss false`。它是受击后自疗的官方配置实例，不是此处新增的实机版本兼容性测试。

普通受击附魔 `was_hit_additional_effect_ids` 的目标按同样的关系选取（**推断得出，Steam Win64 Build 28385**）。这不表示附魔沿用饰品受击 Trigger 的固定时序。见[普通受击附魔的施术者与默认目标](96-新版Modding更新Buff技能地牢饰品怪癖.md#普通受击附魔的施术者与默认目标)。

## `on_dodge_additional_effects`：闪避时 Trigger

官方 Fire's Edge 的 `rw_warm_scarf` 在 `features/runaway/trinkets/runaway.entries.trinkets.json:21-24` 使用 `on_dodge_additional_effects`，引用 `On dodge attacker shuffle single trigger effect`；同一 DLC 的 `effects/runaway.effects.darkest:113` 为该 Effect 写有 `.on_hit false .on_miss true`。这是**佩戴者受到攻击且最终未命中时**的独立触发字段，不必借 `was_hit_additional_effects` 修改 Effect 命中门来模拟。其相对其他 Trigger 的分类顺序不在上表，当前不据此确定。

迂回表第70条 P1249/X1466 以“仅闪避时反击”引出特效，并指出会占用反击机制；保留为原表的历史替代方案，不能再称“仅闪避时触发一般只能借反击”。知识库编写者补充：这种迂回通常把反击做成**不实际造成伤害、只引出特效的虚假反击**，也可以设计成真正造成伤害的反击；两种设计都占用反击机制。知识库编写者于2026-11-03确认补入官方闪避 Trigger 实例；该实例证明该 DLC 中存在该写法，尚未逐版实测，不能对其他程序环境作跨版本保证。

受击和闪避 Trigger 已分别限定佩戴者被命中和攻击最终未命中。Win64 Build 28385 的 2026-12-05 版本核验指出，此处按最终打空派发，显示攻击失误（`MISS`）或目标闪避（`DODGE`）都可以触发。见[未命中飘字专题](51-Effect概率骰子共享与隔离.md#普通攻击保底命中missdodge-与宿命)。两者引用的 Effect 通常直接写 `.on_hit true .on_miss true`，让 Trigger 本身决定走哪条分支。Effect 的 `.chance`、抗性等条件仍照常判断。

## `attack_crit_additional_effects`：攻击暴击 Trigger

```json
"attack_crit_additional_effects": [
  "example_effect"
]
```

佩戴者**攻击暴击**时调用数组中的 Effect，不把治疗暴击等非攻击暴击算进去。

- 群攻逐目标判暴击。估算执行次数时，先按每个被暴击目标各触发一次；同时暴击多人时的实际次数和 `.target target` 是否逐一指回各自被暴击者，还缺单独对照。
- 只希望整次普通进攻执行一次时，核对最终受术者有无重叠，并用 `.apply_once true` 限制同名 Effect。第 294 条确认的是四类进攻入口共用这一次，不是暴击的默认目标。
- 反击暴击另算：非 AWR 不触发该 Trigger 的 Effect，AWR 却可能执行。见下节。
## 反击与攻击类 Trigger 的异常边界

英雄反击通常只命中当前进攻者。**保留 `riposte_skill: .launch` 和 `.target`**：原表第 147 条 P2301–2316（X2988–3010）中，`.launch 4` 并没有把反击者限于四号位；`.target 1`、`~1234`、`?1234`、`@1234` 都没有让反击分别变成限位、群攻、随机或友方攻击。两字段全省时反击本身照常，但**饰品 `riposte_skill_additional_effects` 不能正常生效**。原测未分别单删，不能断定只留某一项就够。另有原版配置对照，所核对的 4 条英雄、14 条怪物反击 Info 均写了两项。

反击定义完整时，英雄发动反击：

- 会进入 `riposte_skill_additional_effects`；
- 不会正常触发 `attack_skill_additional_effects`；
- 不会正常触发 `melee_attack_skill_additional_effects`；
- 不会正常触发 `ranged_attack_skill_additional_effects`；
- 不会正常触发 `attack_crit_additional_effects`。

但是存在一项引擎异常：反击会错误触发上述攻击、近战、远程、暴击四类 Trigger 中处于 **AWR 时序**的 Effect。因此不能仅凭“反击不会触发普通攻击 Trigger”就认定这四个数组中的 AWR Effect 在反击时绝对安全。

迂回表第 295 条 P5371–5397/X7028–7060，YuriRoseHime 的英雄反击测试：这些 AWR 项能通过易伤改变本次反击直伤。普通 `queue false`、`queue true` 不会因此触发，包括反击的近战、远程类别匹配或反击暴击的情况。

- 进攻向 Trigger 中的一项与饰品反击 Trigger 登记同名 AWR Effect，反击只执行一次。原测试不依赖 `.apply_once true`。
- **两次的特例**：攻击、匹配的近战或远程、攻击暴击、反击这四个 Trigger 都登记同名 AWR Effect，且这次反击暴击时，共执行两次。原测试缺其中一个条件就回到一次。不要把四个入口算成四次，也不要把这组结果套给 Buff 附魔或反击技能定义。

另外，怪物反击时还可能复制进攻英雄技能的 AWR，调用双方会改变。这是另一个问题，见[专题 04](04-queue与AWR.md#怪物反击复制进攻技能的-awr)。

## `on_quest_complete_additional_effects`：任务成功 Trigger

```json
"on_quest_complete_additional_effects": [
  "example_effect"
]
```

该字段在任务**成功完成**时触发饰品数组中的 Effect：

- 任务失败不触发；
- 主动撤退不触发；
- 饰品留在城镇饰品仓库中时不触发；
- 同一英雄装备多个带有该 Trigger 的饰品时，任务成功后这些饰品的对应效果都会触发，不能只执行其中一件；
- Effect 在这一 Trigger 中的默认 `target` 究竟指向佩戴者、任务队伍还是其他对象，尚未确认，不能凭字段名猜测；需要明确目标时应在 Effect 中使用已验证的显式目标，并进行实测。

饰品位于副本背包时能否触发尚未实测；当前倾向认为不能。即使 Effect 写有 `.is_in_inventory true`，也疑似仍不能使副本背包中的饰品获得任务成功 Trigger，但该组合尚未严格确认，因此只能作为警告，不能提升为完全确定的引擎规则。

## 饰品轮次结束 Trigger 的 .is_in_inventory

**轮末结论冲突，必须重测。** 默认值有争议。旧结论暂停采用。旧测中省略和显式 `false` 都能在背包触发；重点复核显式 `.is_in_inventory false` 能否阻止触发。

2026-12-16 知识库编写者转述逍逍客实测：战斗胜利、战斗开始、轮次结束未显式写 `false` 时背包可触发。构建号及显式 `false` 对照配置未提供。

**本批待测仅五项。** 每项对照「只放副本背包／已装备」×「省略／显式 `false`／显式 `true`」。

- 2026-11-05 新增四项：移动技能 `move_skill_additional_effects`、任务开始 `quest_start_additional_effects`、战斗开始 `combat_start_additional_effects`、个人回合开始 `turn_start_additional_effects`。
- 旧 Trigger 只重测轮次结束 `round_end_additional_effects`，重做 12 月 11 日的 15 对标记及单条 `true` 对照。战斗胜利 `battle_finished_successfully_additional_effects` 仅保留反馈，其他旧入口也暂不测。

### 轮末旧测与复测条件

**轮次结束旧测，因结论冲突待复测。** 2026-12-11 知识库编写者实测：先在同一饰品的轮次结束 Trigger 下对照显式 `false` 与省略，共 15 对带独立标记的 Effect。背包组 30 条均留下新标记，覆盖自身、队友、随机敌人、不同 `.queue` 及多类效果；装备组的自身 Buff 等配对也均触发。随后只保留一条显式 `true` 的自身标记 Effect，分别只放背包和装备给同一英雄，各跨过轮末；背包组获得新标记，装备组未获得。标记只证明 Effect 已被执行，不替代某个具体效果的独立确认。

三种写法分开测，固定目标等条件，记录构建号与新标记。整合版 2026.12.14 `Trinket Effects Triggers` 表 H24 提示首轮可能失效，首轮和后续轮次要分开记录。

**默认值待核。** 同版 `Effects!C251:D251` 称轮末背包必触发、默认 `false`；无夜译注 `Effects!B18` 称默认 `true` 并建议写 `false`。不能从表现相同反推默认值。

仅装备时触发轮末效果，可改用饰品静态 Buff 的 `round_end_additional_effect_ids` 引出原 Effect。旧测在装备时生效，属于附魔入口。

## `turn_end_additional_effects`：个人回合结束 Trigger

```json
"turn_end_additional_effects": [
  "example_effect"
]
```

该字段在轮到饰品佩戴者行动、并且该英雄的这次个人回合结束时调用数组中的 Effect：

- 它检测的是英雄的**个人回合结束**，不是整轮 `round` 结束；
- 与反击无关，反击不会被视为一次个人回合结束；
- 与 DOT 是否造成伤害本身无关，不能把 DOT 结算误当作独立的 `turn_end` 行为；
- 游戏没有一类在机制性质上独立于普通回合的“额外行动”。英雄再次获得行动机会时，那次行动仍按普通个人回合处理，其结束也属于个人回合结束；
- 眩晕导致英雄跳过行动时，当前判断是其回合仍会正常开始和结束，因而该 Trigger 应正常触发；但该点尚未做严格专项测试，应保留“应该”的不确定性；
- “错误结束回合”等异常结束方式能否触发，尚不明确。
- 知识库编写者于2026-11-11补充：回合结束 Trigger 在使用移动技能、跳过回合、撤退失败时均不触发。若先使用不结束回合的友方／进攻技能，再使用跳过回合或移动技能结算回合，回合结束 Trigger 也不会触发；该 Trigger 具有与 AD 类似的“前序操作由最终结算操作覆盖”边界。撤退失败不等于撤退成功，不能把本条推广到成功撤退。
- 知识库编写者补充（2026-09-30）：饰品 `turn_end_additional_effects` 的 Trigger 生效晚于该回合的燃烧伤害结算。因此，至少在该 Trigger 直接调用的 Effect 上，`queue` 与 `AWR` 对“赶在燃烧伤害前执行”没有帮助；可推测该 Trigger 直接引用的 Effect 在这个入口中的 `queue`/`AWR` 不具有可用于调整相对时序的意义。这里的“无时序意义”不是说 Trigger 完全没有时间概念，而是说它仍然固定晚于燃烧结算，不能用 Effect 的 `queue` 或 `AWR` 把它提前。
- 该结论只针对饰品个人回合结束 Trigger 的直接 Effect；饰品附魔、Trigger 召唤的 size-0、size-0 的 spawn/hp_reaction 下游 Effect 仍须按各自调用链与真正触发它们的上游 Effect 分析。

### DOT 的实际结算时间

不要把通常的 DOT 笼统称为“发生在英雄回合外”：

- 除燃烧外，DOT 在持有者的个人回合**开始时**结算；
- 燃烧在持有者的个人回合**结束时**结算。

这描述的是 DOT 结算时点，不等于 DOT 自身创建了一次新的行动或 Trigger 回合。

Effect 型燃烧不使用普通持续回合数；Buff 型燃烧保留自身持续时间。燃烧在持有者行动结束时结算后，默认减少燃烧前层数的 50%，剩余层数向下取整；这发生在 `round` / `after_turn` 类型 Buff 持续时间扣减之前。带燃烧单位因燃烧或其他原因死亡时，会触发野火蔓延，通常由左侧或右侧相邻目标随机一个获得死亡单位一半的燃烧层数并向下取整；`hp_dot_burn_decay_percent` 是否影响这次死亡蔓延，尚未确认。Effect 型与 Buff 型燃烧的合并、持续时间与低于 1 层行为见[燃烧生命周期](17-Buff持续时间类型与实际清除.md#effect-型燃烧的持续时间与两类燃烧的结算)。`wildfire_apply_adjacent_targets` 会把传播目标机制改为两个相邻目标。

## 怪物的 `additional_effect:` 并非免疫所有饰品 Trigger

怪物写 `.is_valid_trinket_target false`，会阻止佩戴者的**击杀** Trigger，不会一并阻止**攻击** Trigger。YuriRoseHime 的对照见迂回表第 297 条 P5412–5434（历史实测，构建号未注明）；第 230 条 P4128 已指明以这组测试修正 P4129 的旧概括。

| 英雄饰品 Trigger | 对该怪物关闭 target 后的结果 |
|---|---|
| `kill_performer_additional_effects`、`kill_all_monsters_additional_effects`、`kill_all_heroes_additional_effects` | 击杀该怪物时不执行。即使 Effect 原本给佩戴者自己，也会被阻止。 |
| `attack_skill_additional_effects`、`melee_attack_skill_additional_effects`、`ranged_attack_skill_additional_effects`、`attack_crit_additional_effects` | 仍可执行。原测试覆盖 AWR、queue false、queue true，`performer` / `target`，加动、增减益和 DOT。 |
| `was_killed_all_heroes_additional_effects`、`was_killed_all_monsters_additional_effects`、`riposte_skill_additional_effects` | 仍可执行。佩戴者被击杀和佩戴者击杀怪物是不同事件。 |

怪物攻击英雄时，`.is_valid_trinket_attacker false` 也不能用来禁用英雄饰品的受击 Trigger。P5426 报告三种受击仍可触发，但 P5427–5430 改写为 `target`，且列了两个全体受击和一个反击，没列普通 `was_hit_additional_effects`。因此不把这份名单当成三个逐项对照；`attacker` 实际阻止什么仍不明确。以上结论针对饰品 `*_additional_effects`，不是 Buff 的 `*_additional_effect_ids`。

**尸体的两个开关要看具体 Info。** 原版普通尸体 `corpse_A–D`、大尸体 `corpse_large_A–D`、疯狂色彩水晶尸体 `corpse_crystal_A–C` 均在 `additional_effect:` 中把 `.is_valid_trinket_target` 和 `.is_valid_trinket_attacker` 同时设为 `false`。`corpse_crystal_D` 则没有写这两个字段，不能把省略当作实测为真。两项同时关闭的配置不能单独证明任一开关的作用。水晶尸体给击杀者回血用的是怪物自己的[被击杀反馈](85-被击杀反馈与致死来源崩溃边界.md)，不是饰品 Trigger。

## `kill_performer_additional_effects`：施术者击杀 Trigger

从 2026-11-05 起，这个 Trigger 与其他饰品 Trigger 一样，可按 Effect 声明 Buff 源。第 101 条 P1589/X1977 只实测了这个击杀入口当时强制 `bsrc_trinket_additional_effect`，现在不必为了改源转接 size-0。若另有用途，仍要防止不结束回合时 size-0 挡住鼠标。旧受击样本与真驱散原因见[专题 15](15-Buff源与真驱散.md)。

饰品击杀 Trigger（`kill_performer_additional_effects`）引出的 `.refreshes_skill_uses true` 若刷新击杀者，可以刷新本次造成击杀的技能。例如小丑用终曲击杀并触发该饰品效果，终曲的战斗限用次数也会刷新。这是知识库编写者于 2026-12-06 补充的案例。

**刷新当前技能要区分调用方。** 整合版 2026.12.14 `Effects!D220` 补充：技能直接刷新自身时，普通 `queue false` 及更早时序不能刷到当前技能，`queue true` 可以；饰品击杀 Trigger 刷新击杀者时不受该限制。不要把这一例外移到 Buff 击杀附魔（`kill_performer_additional_effect_ids`）。攻击附魔另有 `.requires_kill_target true .queue true` 的成功案例。见 [刷新技能次数](../Effect/keyword/Effect.refreshes_skill_uses.md)。

```json
"kill_performer_additional_effects": [
  "example_effect"
]
```

当饰品佩戴者是对应行为的施术者，并由该施术者完成击杀时，会调用数组中的 Effect。这里的“击杀 Trigger”不是只在英雄自己的常规行动回合内检测：

- 反击造成的击杀可以触发；
- 流血或腐蚀致死可以触发，所以英雄即使不在自己的回合也能触发；
- **击杀尸体有触发饰品击杀 Trigger 的观察，原版普通尸体待复测。** 知识库编写者 2026-11-24 提供这条观察，2026-12-15 已无法确认当时的尸体配置和具体 Trigger。按第 297 条，原版普通尸体同样关了 `target`，预期不触发；需在未修改的普通尸体上单独检查 `kill_performer_additional_effects`。不要把水晶尸体当作唯一例外。Buff 击杀附魔（`kill_performer_additional_effect_ids`）另未测试。
- **燃烧造成目标死亡时，确定不会触发击杀 Trigger。**
- 知识库编写者于 2026-10-08 确认：因真伤死亡的怪物不会触发英雄击杀 Trigger。

### 真伤死亡与 DOT 击杀归属的排除

因真伤而死的怪物不进入“因 DOT 而死”的击杀归属判定，也不会触发英雄身上的击杀 Trigger。即使该目标此前曾被英雄成功施加流血或腐蚀，也不能因为最后施加者规则而触发该英雄的击杀 Trigger。

这里的 DOT 特指流血和腐蚀；燃烧致死同样不会触发击杀 Trigger。此处是饰品击杀 Trigger，不能套用[击杀型 ActorDot 可识别部分非直伤击杀](10-最后一杀与非直伤击杀.md)的结论。不要把“真伤具有声明的 DOT 类型性质”与“英雄击杀 Trigger 一定会触发”混为一谈。

### 非燃烧 DOT 击杀的归属

**只看流血、腐蚀致死。** 击杀归属于最后一个成功给死者施加这类 DOT 的英雄，只触发该英雄身上的饰品击杀 Trigger。迂回表第 229 条 P4108–4109 记作最后成功施加 DOT 者；燃烧和真伤见上节。

例如：英雄 A 先成功对怪物 C 施加流血，英雄 B 随后也成功对 C 施加流血；C 在自己的回合开始时因流血死亡，则只触发英雄 B 身上的击杀 Trigger。这里要求“成功施加”：被抵抗、未实际挂上的 DOT 不取得最后施加者归属。

下列边界仍未确认：

- AOE 或其他一次行为同时击杀多个目标时，是整次行为只触发一次，还是按被击杀目标数量触发多次；
- `.kill` 等尚未单独核实的非伤害击杀是否触发；不作“大概率可以”的实现保证。`.health_damage` 真伤击杀已在上文确认为不触发英雄击杀 Trigger，不再列为未知；
- 其他特殊死亡来源如何归属施术者。

因此，不能把 `kill_performer_additional_effects` 简化为“仅在佩戴者正常回合用直伤击杀敌人时触发”，也不能在未测试的情况下依赖 AOE 多杀的具体触发次数。

## `riposte_skill_additional_effects` 的 AWR 无效 Effect

在饰品的 `riposte_skill_additional_effects` 中，AWR 易伤能够改变本次反击直伤，写在反击技能定义里则只见目标获得减益，直伤不变。迂回表第 282–283 条 P5210–5223/X6808–6826 还列出此饰品 AWR 入口的例外。当前已确认的无效内容包括：

```darkest
.kill 1
.kill_enemy_types ...
.health_damage ...
```

具体表现：

- `.kill 1`：目标怪物不会死亡，无事发生，等效于该 Effect 没有生效；
- `.kill_enemy_types`：目标怪物不会死亡，无事发生；
- `.health_damage`：目标怪物不会承受该真伤，无事发生。

将 `.kill 1` 或 `.kill_enemy_types` 改为普通 `queue false` 时，可以正常生效。`.health_damage` 在其他时序中的完整对照结果，本条不额外推断。

只能将“反击饰品 Trigger 的 AWR 对上述三类效果无效”视为已确认结论，不能泛化为 `riposte_skill_additional_effects` 中所有 AWR Effect 都无效。


## 饰品随技能等级成长的书写标准

先区分本次使用的技能等级与开启反击的技能等级。代码 `.level 0–4` 对应游戏内 1–5 级。固定增量可按一级基础值加 `.level` 乘每级增量计算；非等差变化按实际档位配置。

### 随技能等级提升实际数值

由有级技能行选择对应载荷，或传递等级标志，由装备入口选择相应 Effect。仅在装备时获得的效果须保留装备条件。若最终载荷仍需判定概率或抗性，等级分支的选择与最终成功判定应分开处理。

### 随技能等级仅提升概率

可保持实际载荷不变，在实际施术者身上临时施加指向该 Effect 精确名称的 `effect_chance` 修饰。`amount: 0.1` 表示增加 10 个百分点。先确认该调用路径响应修饰，再按时序建立、读取和清除临时状态，其他施加率与抗性仍分别计算。

同层饰品 Trigger 直发 Effect 晚于技能自身的 Effect。装备已有的静态附魔、攻击中临时安装的附魔、反击原生 Effect 和饰品反击 Trigger 须分别判断。临时自附魔要参与当次攻击，须在 AWR 结束前获得且 Rule 生效。反击等级须从开启反击的对应技能取得。

### 随等级成长的描述

优先使用原版自动描述。确需自定义时，先写触发条件、目标及一级的实际效果。每条独立效果单列，相关的升级说明紧跟其后。

以上为已有配置与时序规则支持的实现思路，具体组合须按装备条件、命中分支、最终目标、重复次数及清理时机核对。参见[概率修饰](../Buff/stat_type/effect_chance.md)、[附魔时序](92-附魔自附魔时序与 AWR 边界.md)和[新版攻击／反击附魔](96-新版Modding更新Buff技能地牢饰品怪癖.md)。

## 尚未确认的边界

- 同一英雄装备多个饰品，且多个饰品使用同一种 Trigger 字段时，各饰品之间按装备槽、饰品条目顺序还是其他顺序执行，尚未在本页确认。
- 未列入顺序表的 Trigger 与已列 Trigger 之间的相对时序未知。
- Trigger 引出 Effect 时，仍须分别检查 `.on_hit`、`.on_miss`、概率、目标、`.apply_once` 与具体时序字段；数组存在不代表其中每条 Effect 必定实际生效。
- 不得把分类表误读成所有 Effect 无视 AWR/queue 的绝对总顺序。

## Agent 审查要求

1. 是否先执行技能自身的同时序 Effect，再执行饰品 Trigger 引出的同时序 Effect？
2. 同一行为触发多种 Trigger 时，是否按本页分类表从前到后分析？
3. AOE 中是否检查了每目标重复调用，以及最终受术者是否重叠？
4. 需要整次技能只生效一次时，是否评估 `.apply_once true`？
5. 当前用户未说明是否允许随目标数叠加时，是否先确认设计意图？
6. 是否避免用 Trigger 分类顺序覆盖 Effect 自身的 AWR、`queue false`、`queue true` 大时序？
7. 是否只对表内 Trigger 使用已知相对顺序，并将未列 Trigger 的相对时序保留为未知？
8. 反击时是否考虑攻击／近战／远程／暴击 Trigger 的 AWR Effect 可能被错误触发？
9. 分析 `melee_attack_skill_additional_effects` 时，是否要求佩戴者使用 `.type "melee"` 的攻击技能？未命中时是否仍进入触发链，并交由 Effect 自身 `.on_hit`／`.on_miss` 决定？AOE 是否按每目标触发并检查重叠目标与 `.apply_once`？
10. 分析 `attack_crit_additional_effects` 时，是否只按攻击暴击理解而没有纳入治疗暴击？AOE 多目标暴击时是否检查疑似逐暴击目标触发、最终目标重叠和 `.apply_once` 风险？是否避免猜测尚未确认的默认 `target`？
11. 分析 `on_quest_complete_additional_effects` 时，是否只在任务成功时触发，并排除失败、撤退和城镇仓库饰品？同一英雄装备多件此类饰品时是否全部触发？是否把副本背包与 `.is_in_inventory true` 的组合保留为疑似不触发，而没有当作定论？是否避免猜测尚未确认的默认 `target`？
12. 分析 `turn_end_additional_effects` 时，是否按英雄个人回合结束理解，而没有误写成整轮结束、反击结束或 DOT 的独立行动？是否把再次获得的行动按普通个人回合处理，并对眩晕跳过行动和错误结束回合保留已记录的不确定边界？是否记得该 Trigger 晚于燃烧伤害结算，且不能依靠直接引用 Effect 的 `queue`/`AWR` 提前到燃烧前？是否把“queue/AWR 对该相对时序无用”误写成“该 Trigger 没有时间概念”？
13. 分析 `kill_performer_additional_effects` 时，是否考虑反击、流血／腐蚀和英雄回合外的触发？是否核对尸体的两个开关、把原配置不明的触发观察与原版普通尸体分开？是否明确燃烧致死确定不触发？流血或腐蚀致死时是否只归属于最后成功施加相应 DOT 的英雄？是否避免擅自确定 AOE 多杀的触发次数，或把 `.kill` 致死当作已确认？`.health_damage` 真伤致死确定不触发饰品击杀 Trigger，不要与 `.requires_kill_target` 或击杀型 AD 混用。
14. 是否避免在 `riposte_skill_additional_effects` 的 AWR 时序依赖 `.kill 1`、`.kill_enemy_types` 或 `.health_damage`？
