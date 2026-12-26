# chance、抗性与攻击命中门

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 新版强制过抗：指定类型替代原判定

知识库编写者2026-11-05实测确认：无论Effect原本是否需要过抗，.force_resist_type均改用指定类型的抗性及对应施加率（`disease`、`trap` 无此项）；替代原判定，不是追加第二次过抗。指定poison时仅看腐蚀施加率与腐蚀抗性，减益施加率与减益抗性完全不参与。该明确结论也覆盖原本按同侧处理、不经过减益抗性的效果。

文档例子也允许自身力竭改为检查自身眩晕抗性。

### 社区实测原样记录

```darkest
effect: .name example_test_debuff .target target .chance -1 .force_resist_type poison .buff_type hp_heal_amount .buff_amount 1 .on_hit true .on_miss true
```

该示例只使用施术者腐蚀施加率和目标腐蚀抗性，与减益施加率、减益抗性无关。原样记录用于追溯此次测试，不是具有完整调用方和资源的独立Mod。

原样保留旧实测的 `.chance -1`。**[高度可信]** 以下值域、整条 Effect 的前置检定与失败跳字依据 2026-12-02 原版 Win64 Build 28385 核验。

### 合法抗性、施加率与失败跳字

可省略本字段以维持普通判定。该版本遇到无法识别的抗性名会记录警告并忽略本字段。

对进入强制过抗判定且有实际目标的 Effect，先计算 `基础 .chance + 施术者当前生效且同名的 effect_chance + 指定分类施加率 − 目标同类抗性`。有效骰点小于等于该值即通过。适用时计入暴击减骰。无施术者时分类施加率为零。失败会在任何子效果执行前终止本次对该目标的整条 Effect，即使同时写有多个子效果。通过后，常规数值范围内，子效果不会再因原骰点而失败，各自的其他生效条件照常适用。

| `.force_resist_type` 值 | 施术者分类施加率 | 前置失败本地化键 | 描边色 |
| --- | --- | --- | --- |
| `stun` | `stun_chance` | `str_ui_stun_resist` | 黄 `#f0cf5a` |
| `move` | `move_chance` | `str_ui_move_resist` | 青 `#79f8ff` |
| `poison` | `poison_chance` | `str_ui_poison_resist` | 绿 `#c6ff57` |
| `bleed` | `bleed_chance` | `str_ui_bleed_resist` | 红 `#e30900` |
| `disease` | 无 | `str_ui_disease_resist` | 黄绿 `rgb(173, 201, 98)` |
| `debuff` | `debuff_chance` | `str_ui_debuff_resist` | 橙 `#e26826` |
| `death_blow` | `deathblow_chance` | `str_ui_resist` | 暖灰 `#9a988f` |
| `trap` | 无 | `str_ui_resist` | 暖灰 `#9a988f` |

八种前置失败抵抗均可用 `.suppress_resist_popup true` 隐藏。通用抵抗只由 `death_blow` 和 `trap` 的强制过抗失败触发。知识库编写者在过死抗自加压时观察到的暖灰描边，符合前置检定失败的表现。普通 `.stress` 自身没有这条跳字路径。即使子效果是加压、燃烧、愈合或纯 Buff，前置失败仍按上表选跳字。

原版 `colours/base.colours.darkest` 中各项均为黑字 `#000000`。通用抵抗用 `pop_text_resist` 和 `pop_text_outline_resist`。恐惧抵抗独立使用 `pop_text_stress_dot_resist` 和 `pop_text_outline_stress_dot_resist`，描边为亮灰 `#c2c2c2`。原版 `localization/miscellaneous.string_table.xml` 中，通用的 `str_ui_resist` 与恐惧的 `str_ui_stress_dot_resist` 都显示「抵抗」／“Resist”，音效也相同（`/general/status/resist`）。仅凭文字或相近外观很难区分。

来源：新版文档B031–B032；知识库编写者2026-11-05明确报告实测。

## 强制过疾病抗性时的治疗、疾病与怪癖施加

**前置检定已明确。** `.force_resist_type disease` 的前置门槛为基础 `.chance` 加同名有效 `effect_chance`，再减目标疾病抗性；没有额外的疾病施加率项。有效骰点不高于门槛即通过。例如治疗的判定概率为 180%，目标疾病抗性为 80%，则门槛为 180% − 80% = 100%，该治疗必定通过这次检定。

强制过抗替代常规过抗，不是再过一次疾病抗性。这个门槛只回答整条 Effect 能否通过前置检查；疾病或怪癖能否实际获得，还受各自的候选、资格和已有状态等条件约束。现有资料没有给出这两种结果的完整概率公式。 不要把下文常规疾病的乘算猜想再乘到强制过抗门槛上。

依据：知识库编写者 2026-11-19 的治疗算例和上文 Win64 Build 28385 的前置检定。

## 新版 Effect 型扰乱的位移施加率（2026-11-05采纳）

`.dotShuffle 1` 是 Effect 型延迟扰乱（Stumble）。从 2026-11-05 更新起，判定计入施术者的位移施加率（Move Chance，`move_chance`），仍扣目标位移抗性。单写这一种 DOT 且不另设强制过抗时，按常规 DOT 比较：`有效骰点 ≤ 概率门槛 + 位移施加率 − 位移抗性`。`.dot_irresistible true` 去掉抗性项，保留施加率。多种原生 DOT 同行时，生成哪一种和按哪一类过抗分开判断，见[专题 66](66-负数DOT与不可治愈边界.md)。

Buff 型 `shuffle_dot` 不用上述位移判定。按施加 Buff 的规则检查最终目标；通常跨侧计算减益施加率与减益抗性，同侧和特殊目标另见对应规则。

依据：新版功能文档 B023–B024及 Win64 Build 28385 的常规概率与 DOT 核验，见下文“普通概率与过抗的比较边界”。迂回表第 80 条 P1342–P1344/X1596–X1599 的“不计算施术者位移施加率”适用于旧版。

## 四种扰乱的位移抗性、施加率与定身顺序

**不要把单体扰乱当成击退，也不要用群体扰乱验证单体的抗性。** 下表按英雄技能施放、没有额外强制过抗或取消抗性来读。两列讲的是位移属性，忽略它们不等于必定成功，仍要看 Effect 自身概率。

| 字段 | 计施术者位移施加率 | 扣目标位移抗性 | 同层的先后 |
|---|---|---|---|
| `.dotShuffle 1` 延迟扰乱 | 是，2026-11-05 起 | 是 | 判定施加 DOT 在 AWR、`queue false`、`queue true` 均按引用顺序；当时施加不等于当时换位。 |
| `.shuffletarget` 单体扰乱 | AWR 和 `queue false` 计，`queue true` 不计 | 三层都扣 | 前两层按顺序；`queue true` 早于同层 `.buff_ids`。同层定身先于单体扰乱。 |
| `.shuffleparty` 群体扰乱 | 否 | 否 | 同层先扰乱、后定身。字段本身带群体范围。 |
| `.instant_shuffle 1` 瞬间扰乱 | 否 | 否 | 同层先扰乱、后定身，换位没有通常的移动过程。 |

**如何用这个差异**：在 `queue true` 先用 `.buff_ids` 降低目标位移抗性，再写 `.shuffletarget`，单体扰乱仍然用减抗前的抗性。要让减抗赶上这次判定，提前一层，或在 AWR／`queue false` 同层先减抗。这里的“早于”比较的是这对字段，不代表单体扰乱早于这一层的所有效果。`.pull` 和 `.push` 恰好不同，见[专题 04](04-queue与AWR.md)。

**测试条件**：第 223 条 P3502–3613（未记构建）用基础 100% 对 300% 位移抗性、基础 1% 配 +10000% 位移施加率，以及交换 −10000% 减抗和扰乱的顺序作对照。AWR 下三种立即扰乱还记录过施术者本人也被扰乱，配定身时自身也受影响；这条异常不用于推定所有 AWR 都会多选施术者。第 222–224 条把推拉、定身和扰乱分开测试。

第 223 条 P3605 对延迟扰乱施加率的旧结论已被新版说明和 `Effects!D103` 取代。`Effects!C34` 把群体扰乱归为需要位移抗性的那一段已划删除线。第 223 条正文多次漏写 `.shuffletarget` 末尾的 `t`；按本体 `effects/base.effects.darkest:384` 拼写。真实与虚拟道具能触发哪些字段另看[专题 89](89-道具Effect调用时序与位移扰乱边界.md)。

## 英雄侧仅战斗内成立的 Rule 组合

英雄侧仅战斗内成立的条件组合：`rule_type: "monster_type_count_min"`，`rule_data.float: 1`，`rule_data.string: ""`，`is_false_rule: true`。在原表所述常规有怪物且空类型无匹配的战斗场景中成立；脱战后缺少检测对象，返回 `null`，取反也不激活。该结论不推广到怪物持有者，也不保证战斗中已无怪物等特殊窗口的表现。这里的空字符串用于怪物类型匹配，不是技能 ID、职业 ID 或怪物名称本地化。战斗外两 Buff 抵消方案和读档移除风险须按各自完整边界另核，不能由本项自动保证。证据：迂回表第33条 P888/X1038、P891/X1041–P893/X1043，知识库编写者于2026-11-03确认。

## 英雄侧仅战斗外净效果的两 Buff 组合

英雄侧仅战斗外净效果的两 Buff 组合：一条 `always` Buff 常驻提供数值，另一条采用已确认的仅战斗内条件（`monster_type_count_min`，数量1、空类型字符串、取反）提供等量反向数值。两条 Buff 均存在，且该属性与结算方式确能精确抵消时，战斗内净效果为0，战斗外保留常驻效果。这是两条 Buff 的净值组合，不是新增的战斗外 Rule，也不推广为任意属性均可相抵；战斗内条件的英雄侧、常规有怪物且空类型无匹配等边界仍适用。读档导致组合成员消失的风险须另按 P898 核对，不由净值关系保证生命周期稳定。证据：迂回表第33条 P895/X1046–P897/X1048，知识库编写者于2026-11-03确认。

## 战斗内外组合的读档边界

用 `monster_type_count_min` 条件项与 `always` 项相抵时，条件项若写 `remove_if_not_active: true`，会在读档时消失，导致本来应抵消的数值留下。`has_quirk`、`in_mode` 也有相同观察，详见[专题 17](17-Buff持续时间类型与实际清除.md)。

## 标志物用途与机制性质

“标志物”是用途而非性质：所有标志物都保留其原有机制性质，不能因称作标志物而获得额外的隔离、免疫、无副作用或专用判定规则。减益概率标志物本质上仍是减益概率，在相同条件下与常规用途的减益概率遵循完全一致的机制；其他标志物同理，须按实际字段、属性、来源、目标、时序与生命周期判断。例如，skill Rule 响应期间增伤、减伤等非概率属性是否也受影响，仍未知。依据：知识库编写者于2026-11-03主动补充的通用原则。

## 英雄Info抗性成长、死抗与疾病抗性上下界
英雄 Info 的 `resistances:` 填决心 0 级的基础值。以下为知识库编写者于 2026-10-28 确认的等级成长与有效范围。

| 英雄抗性 | 决心等级成长 | 有效范围 |
|---|---|---|
| 除死亡抗性、疾病抗性外的其他抗性，包括眩晕、位移、腐蚀、流血、减益、陷阱 | 每级增加10个百分点；6级比0级增加60个百分点 | 0%～500% |
| 死亡抗性 `.death_blow` | 不适用上述每级+10个百分点成长 | 0%～87% |
| 疾病抗性 `.disease` | 不适用上述每级+10个百分点成长 | 0%～95% |

每级 +10 个百分点，不是乘 1.1。表中范围是英雄抗性的生效范围，不是文件允许填写的范围；陷阱抗性在应用修正后再截断。

单靠堆高疾病抗性不能完全免疫 Effect 施加的疾病。疾病抗性上限 95% 不等于所有疾病 Effect 都至少有 5% 的成功率；具体公式和推算条件见下文“疾病 Effect：抗性上限、常规概率猜想与强制过抗”。

## `.chance` 的数值范围
- `.chance` 是当前 Effect 的基础生效概率，可写整数、小数或带 `%` 的数字。
- 未另行限制时，其数值边界按 float 可表示范围处理；不要擅自限制为 `0～100%` 或 `0～1`。
- 极端正值可用于保证成功，极端负值可用于保证失败；超出 float 范围仍可能出错。

负向基础概率不能直接等同于“必定失败”。对会叠加施术者施加率或其他外部正向修正的减益类 Effect，最终判定仍取决于基础 `.chance` 与这些修正的合计：只有外部正向修正不足以填平负基础值、使最终值仍低于 `0` 时，才表现为必定失败；若正向修正足以填平负值，Effect 仍可能成功。没有明确该 Effect 是否接受对应外部修正时，不得仅凭负数写法推断它是稳定条件门。

## Buff 的同侧、异侧与减益抗性
这里的“同侧/异侧”主要用于说明 **Buff 型效果** 是否进行目标减益抗性判定。统一规则及已确认的特殊目标清单见[Buff 同侧、异侧与减益概率判定](95-Buff同侧异侧与减益概率判定.md)；同侧不计算减益施加率和减益抗性。

- 英雄通过 `target` 等常规目标给怪物施加 Buff 时，默认计入英雄的减益施加率和怪物的减益抗性，不分增益或减益。指定 `.force_resist_type` 时改用指定类型。
- 例：`.chance 50%`，目标减益抗性为 `10%`，且没有其他概率修正时，最终成功率为 `40%`。
- `target_enemy_group`、`target_group_other`、`target_enemy_rank` 即使跨侧也按同侧算。前两种的选人例子与强制过抗写法见[专题 64](64-特殊群体目标与减益抗性.md)。
- 减益抗性的有效范围为 `0～500%`。

流血、腐蚀、眩晕、位移等具有自身施加率和抗性的 Effect，不因“同侧”而免除对应抗性判定，因此这类效果通常不使用同侧/异侧来解释。

## 施加率 Buff 与条件概率门
先分清两种修正：分类施加率只影响实际检查该分类的判定，例如 `bleed_chance` 影响过流血抗性的判定；`effect_chance` 按 Effect 名称匹配，不要求有对应分类施加率。构造条件门时，先查本次执行是否读取该修正，再用极低的 `.chance` 配合条件成立时的极高加成，或用极高基础值配合条件抑制。普通守护、清守护等默认不受这两种概率写法控制，可另用 `.force_resist_type` 做整条 Effect 的前置检定。

若只希望由条件 Buff 决定“必定成功/必定失败”，而不希望目标最高 `500%` 抗性干扰，条件计算后的概率通常应：

- 高于 `600%`：保证越过最高抗性后仍成功。
- 低于 `0%`：保证失败。

这里的数值指扣抗前的合计。判定时还要扣目标抗性，并检查暴击减骰等修正；通过概率门不代表能绕过命中、目标合法性或其他条件。下两节区分可能过抗的门控幅度、size-0 最终余量与不过抗的小门检查。

## size-0 概率门的过抗余量必查项

知识库编写者补充（2026-09-20）：只要 size-0 概率门使用的内容理论上会进入跨侧减益抗性／施加率计算，且该分支设计为必成或必不发生，就不能只看名义上的 `+N`／`-N`，必须核对**最终施加率**的余量：

- 普通 Buff：应该成功的分支，最终施加率不得低于 `+1000%`；应该失败的分支，最终施加率不得高于 `-1000%`。
- 流血、腐蚀、眩晕：这三类带自身施加率和抗性的内容也必须按同样的 `+1000%`／`-1000%` 余量检查；不能因为它们不是普通 Buff 就省略过抗核对。
- 如果用治愈流血、治愈腐蚀或治愈燃烧构建概率门，应该成功的分支最终成功率不得低于 `+100%`，应该失败的分支最终成功率不得高于 `0%`。这是原有的治愈门最终值条件；用小幅度模拟 if 时还须满足下节严格负余量。

这里的“最终”是把基础 `.chance`、对应施加率 Buff、目标抗性、同类修正和调用方目标语义全部合并后的结果，不是某一条 Buff 的单独 `amount`。按分支判断：正向要求正常过抗时，不给该支套用必成余量；禁止执行的关支仍按原规范验收。若专门观测抗性差异或让关支仍有可见概率，另行声明该支的意图并复核。

这条是 size-0 逻辑门的必查项，与 `+40000/-40000` 等极大门控数值不是同一个层次：极大数值只是输入，`+1000%/-1000%` 是最终合计结果的最低余量。若最终合计达不到边界，不能声称该门已经抗跨侧过抗。

## 概率门 Buff 数值的最低幅度

这是**用概率模拟 if 的制作规范**，不是引擎对所有概率的取值限制。知识库编写者于 2026-12-16 纠正了 2026-09-20 的范围：不再要求所有门控 Buff 都达 ±1000%。看的是被门控的 Effect，不是施加门控 Buff 的那条 Effect。普通概率增减、按 100 个百分点分段读取抗性等非开关用途另论。

**先明确正向启用的设计意图。** 开门说的是条件成立，不是门控 Buff 一定为正值；移除一条负向抑制也能开门。凡被门控 Effect 强制或可能过抗，项目必须先声明 `on_intent`：

- `guaranteed`（必定成功）：在所列环境、目标和可达分支内，计入对应施加率、目标抗性、同名有效修正及暴击影响后，仍须保证通过概率判定。适用 size-0 最终余量规范时另按上节检查。
- `normal_resist`（正常过抗）：开门后恢复项目独立指定的设计基础概率，保留原定过抗路径、正常施加率、抗性、暴击和其他适用修正。不要求最终必成，也不准用极大正向值抹掉过抗差异。例如设计基础 150%，成品基础 −1100%，开门加 1250% 恢复到 150%；施加率 +10%、抗性 80% 时，非暴击门槛 80% 符合正常过抗，但不满足必成。此为静态算例。不能只用净修正区间证明实际走了正确的抗性判定。

两种意图都查门控幅度及关支。要求禁止执行时，按最有利于成功的情况检查是否严格关闭。未声明正向意图、正常过抗基准不明或实际判定路径无法确认时，该项记为未决，不默认必成。

- **可能过抗**：正门 `amount > 10`，负门 `amount < -10`（±1000% 开外），不靠几个小门相加凑幅度。写了 `.force_resist_type` 一律按此档；原生流血、腐蚀、眩晕、位移等不能靠指向自己免检。对于被门控的 **Buff 施加**，未强制过抗时静态检查只给 `performer` 系目标免去减益过抗检查；`target`、`target_group` 等即使实际是友方，也保守按可能过抗，不展开阵营与特殊目标。这是节省分析成本的策略，不改写[专题 95](95-Buff同侧异侧与减益概率判定.md) 的运行机制。
- **完全不过抗**：例如只有治疗或仅按同侧处理的施术者系 Buff，且不含强制或其他过抗项。建议 `effect_chance` 正负幅度超过 500%，不是硬下限。`|amount| ≤ 5`（含边界）必须使用[成品检查脚本](../tools/mod_audit/README.md)核对实际环境。幅度更大也不代替分支、同名干扰和生命周期检查。混合载荷取严格档；不识别或根本不读概率的路径不能按纯概率放行。

小门静态核对要读原版（含难度、DLC）、目标 Mod 及当前用户指定的环境／适配 Mod。按最终 Effect 名合并分行，逐分支算 `P = .chance + 当前有效的同名 effect_chance 之和 + 其他适用净修正`。只在明确 `.crit_doesnt_apply_to_roll true` 时忽略暴击骰点修正；否则从各层 `shared/rules.json` 读取 `effect_crit_roll_mod`。设 `R` 包含非暴击的 0 和候选暴击骰点修正，要求关支 `max(P) - min(R) < 0`，要求必成的开支 `min(P) - max(R) ≥ 1`。这是制作安全检查，不把严格负余量说成所有引擎比较符都一样。

本体 `R={0,-0.2}` 时，关支必须**小于** −20%，恰好 −20% 不合格。若适配环境写 `+0.2`，要求必成的开支至少 120%，关支仍需防非暴击。没有写禁用暴击时不能默认它只会增加概率。缺失规则、未给出可同时生效的组合、同名覆盖不明等另报未决；小门即使满足上述条件也只返回 **指定环境和所列分支内通过**，不返回无条件安全。Rule 可达性、层数、清理与施受关系由项目回放验证。另核上一节 size-0 最终余量和下文同类修正互扰。

## `actor_base_class`：自用 Effect 与自晕对照

`actor_base_class` 查实际目标的职业或怪物大类，不是「排除自己」的开关。Win64 Build 28385 英雄自用治疗技能实测：施术者以本职业 ID 修饰 `effect_chance`，`.target target` 与 `.target performer` 指向本人时都成立，指向前方十字军时不成立。不能拿自己的职业 ID 当作必不生效的条件；同职业不等于同一单位。

**不要把 `effect_chance` 的目标 Rule 实测套到 `stun_chance` 上。** Win64 Build 28385 的 DR287：同为 `amount: -40`，无条件合计 **0/10** 自晕；以 `actor_base_class` 匹配自身职业、匹配后取反、改查其他职业，三组各 **10/10** 自晕。攻击 AWR、攻击 `queue false`／`queue true`、友方 `performer`／自选 `target` 五路一致。结果说明这几种职业条件写法没有压住自晕，不证明目标为本人就没有 Rule 判定，也不等于已测试 `effect_chance` 直接修饰这条眩晕。见[专题 78 两组实测及旧自晕记录](78-actor_base_class目标判定.md#自晕对照effect_chance-与-stun_chance)。群体 Effect、饰品 Trigger、spawn 和生命反馈仍需逐个核对最终受术者。

## 多个同类概率门 Buff 的相互干扰

同一持有者的同类 `stat_type` Buff 可能相加或相抵。比如两个门分别给 `+1000%` 和 `-1000%`，同时作用于同一探测 Effect 时，净修正是 0，并不能靠数值大来隔离。核对实际调用者、施受对象、两个 Rule 的生效条件、持续时间和清除顺序。

知识库编写者（2026-09-24）特别提醒：只要有一个门没用 `monsterType` 或 `actor_base_class`，就要重点排查。两个门都用这类 Rule 也要看匹配范围是否重叠。

## 编号化独立化：用 effect_chance 枚举分支

**先定哪些记录不能混，再定从谁身上读。** 以下按知识库编写者提出的思路组合推演，适用环境为单机 Win64 Build 28385，非整套实测。

在可能互相读写的范围内，为每份需要区分的记录预留一个编号。**按号枚举分支**：给各号分别定义不同名的 Effect 和可单独清除的具名 Buff。依次调用各分支，用实际施术者身上生效的 [`effect_chance`](../Buff/stat_type/effect_chance.md) 逐条决定是否放行。它只改概率，不负责发起调用。`stat_sub_type` 填对应 Effect 的**完整名称**，不要填技能 ID、Buff ID 或单独的编号。只改 Buff ID，不改指向的 Effect，同一施术者的有效修正仍会相加。编号要预先写好，数量有限，不是引擎动态分配的实例 ID。能分别控制各号，不代表各号[独立掷骰](51-Effect概率骰子共享与隔离.md)。

- **按持有者或来源分**：甲、乙都给同一个人挂标，各自只读写、清理自己的标。来源已能区分时，可预先指定编号，不必先找空号。多人各记上次目标见[专题 104](104-连续对同一目标使用技能、历史目标记忆与结算前置.md#多名持有者如何独立记账)。
- **按每次施加分**：同一个人给同一目标连挂三层，也可以逐层读取、单独消费。只按来源编号分不开这三层；两种区别都要保留时，可按“来源 × 层”展开。只问总层数是否达标，可让各层修正同一个门并按总和判定，不必逐层编号。

**读取范围跟着状态的位置选。** 本人、队友、敌人都可作为记录所在的单位。先按调用方和 [`.target`](../Effect/keyword/Effect.target.md) 选人，写了 [`.swap_source_and_target true`](../Effect/keyword/Effect.swap_source_and_target.md) 再逐一交换施受。例如 P 攻击敌人 T，正向 P → T 读 P 的 `effect_chance`；反向 T → P 读 T 的，结果也给了 P。若奖励要落回 T，可用回报在 P 身上打开本号的奖励门，再由 P 正向施加并清掉临时门。跨侧回传另查[过抗](95-Buff同侧异侧与减益概率判定.md)和目标合法性。多个单位都把同号结果回传给 P，若还要分辨是谁回的，回传也得分开。对群、反向和问队友哪个号空着，都不是编号的必要步骤。

**例：同一目标 U 最多三层，允许单独取走 2 号。** 每个 U 有自己的一组号。假设 U 有合适的常规技能入口，自行执行已列出的 Buff Effect；用 `.target performer` 和 `.crit_doesnt_apply_to_roll true`，不强制过抗，其他净修正为零。每次加层只执行一遍分配流程，串行走完[同一来源同一普通时序层](04-queue与AWR.md)的调用列表，前一条写入完整且赶在下一条判定前生效。若接群攻，先定每次施放加一层，还是每个合格对象各加一层。

以下是设计片段，`nb_*` 为自定义名，`j` 分别展开为 1、2、3。Buff 用具名完整定义、`always`，每条 `effect_chance` 只指向一条 Effect。清理 Effect 也按必成设计。清理器和下文的结果标记 `nb_out_j` 可用 `tag_blocked / "" / 0` 作载体；零值标记只供核对，不会自己触发奖励。

| Buff ID | 主类 / 副类 / amount | 用途 |
|---|---|---|
| `nb_used_j` | `effect_chance / nb_put_j / -40` | 占用期间不让本号再写入。 |
| `nb_mark_j` | `effect_chance / nb_read_j / 40` | 只让本号的读取分支通过；与本号占用同进同退。 |
| `nb_stop_j` | `effect_chance / nb_put_j / -40` | 本次加层已有一个号写入，阻止继续取号。 |

1. **加一层，至多写一个号。** 先清 U 的三个 `nb_stop_j`，依次调用 `nb_put_1`、`nb_put_2`、`nb_put_3`，各 `.chance 2000%`。成功的 `nb_put_j` 在 [`.buff_ids`](../Effect/keyword/Effect.buff_ids.md) 中依次列出本号 `nb_used_j`、`nb_mark_j` 和全部三个 `nb_stop_j`。本号已占或本次已有其他号写入时，至少减 4000 个百分点，该支关闭。未占且未上锁的首个号必成。本次尝试结束立即清三个临时锁，保留各层占用和标记，不等行动结束。全满就不加；各写 `.apply_once true` 不能让不同名的分支互斥。
2. **逐层读，可开多路。** 分别调用 `nb_read_1`、`nb_read_2`、`nb_read_3`，各 `.chance -2000%`。有本号标记就加 4000 个百分点，给 U 一份本号结果 `nb_out_j`。在整组读取前清旧结果，用完清掉。实际设计可由 `nb_read_j` 直接施加本号奖励。
3. **删指定层。** 要删 2 号，只给 U 施加一个清理 Buff，在 [`clear_buffs_on_rule_active`](../Buff/buff_schema.md#clear_buffs_on_rule_active) 中列 `nb_used_2`、`nb_mark_2`、`nb_out_2` 和清理器自身。若这层另带实际增益、监听等，也要按号分开并处理其去留。清锁和清临时结果时，用各自的清理器，只列相应 ID 和清理器自身。ID 清理只作用于清理器所在单位，不能从已有的同 ID 叠层中挑一份，简写 Buff 的空 ID 更不能区分各层。[`has_buff`](../Buff/rule_type/has_buff.md) 也不能按 ID 读标。

从空开始，三次写入后有 1、2、3；删 2 后只开 1、3，再加一层补到 2，不刷新 1、3。此时从旧到新是 1、3、2，**2 号已不是按时间排第二的那一层**。若要按先后或来源消费，得另存对应关系。占用、标记和实际载荷须同步；旧回传、监听或已入队的清理仍会影响新层时，暂不复用该号。

换成实际效果前，先查该入口是否读概率修正，再验开、关两支的余量。需要正常过抗的奖励，开门应恢复设计概率，不能照搬例中的必成极值。扩展号数时，单个 `.buff_ids` 最多 8 项，超出按[同名分行](18-Effect同名与分行.md)追加，不要把不同号的分支写成同名。

## 对群反向累计在场人数并按人数分支

对群、反向与概率门加和可以组合起来检测在场英雄或怪物的人数。先用对群 Effect 选出待计数的阵营，再用 `.swap_source_and_target true` 让每个通过筛选的单位各向原施术者施加一层可叠加的 `effect_chance` Buff，指向检测 Effect 的完整名称。等整组累计完成，再由 Buff 持有者执行检测 Effect。按实际调用链核对过抗与叠加，防止外层 AOE 为每个技能目标重复累计整组，并在检测前排除旧计数、检测后清理本轮计数。群攻重复调用见[专题 02](02-target与群攻重复.md)。

旧版尚无 `effect_chance` 时，也可逐单位叠加减益施加率（`debuff_chance`）、流血施加率（`bleed_chance`）等概率类 Buff，实现类似的人数检测。检测 Effect 必须实际读取对应分类的施加率，计算时也要计入适用的抗性和其他概率修正。当前推荐使用按检测 Effect 完整名称匹配的 `effect_chance`。

检测门槛等于基础 `.chance` 加上所有计入单位贡献的修正，并计入本次判定适用的其他修正。以四人门为例，每人提供 `+3000`，检测 Effect 写 `.chance -11000`，两者均按同一原始数值单位计算。三人时合计 `-2000`，四人时合计 `+1000`。这些数值可以替换，只要在各人数下给开关两侧留足余量。单个正向阈值会放行达到门槛及以上的人数。候选最多四个时可据此检测四人，候选可能更多时可用「达到四人且未达到五人」或互斥分支判定恰好四人。

怪物侧在逐单位累计的 Effect 上选用以下死亡门。反向时，死亡门逐个检查由 `.target` 选出的单位，也就是交换后的施术者。详见[专题 28](28-spawn、生命反馈与size0执行链.md)。

| 计数口径 | `.can_apply_on_death` | `.can_apply_on_corpse` |
| --- | --- | --- |
| 检测时仍存活的怪物 | 显式 `false` | 显式 `false` |
| 存活怪物与死而不僵的原单位 | 显式 `true` | 显式 `true` |
| 本次技能前存活的怪物，以本次击杀的新尸体延续计数 | 显式 `true` | 省略 |

第三种写法依赖检测仍在本次技能的尸体延续窗口内，且刚被击杀的怪物留下了可参与计数的尸体。若本次技能还召唤了新怪，计数时要另外筛掉不属于原阵容的单位。涉及普通旧尸体、中间 size0 或占位单位时，按所需口径核对候选范围。

依据为知识库编写者 2026-12-15 提供、2026-12-16 补充的写法，环境为 Mod Manager 更新后的 Build 28385。

## 直接条件无法执行时：size-0 + Rule + 极大概率 Buff 逻辑门

当一个判断不能由当前 Effect 的目标、当前技能的合法目标集合或单条 Rule 直接完成时，应主动检查是否适合使用 **size-0 载体 + Rule 条件 Buff + 极大正负概率修正** 构造逻辑门。这里的“逻辑门”是把条件真假转换成某个探测 Effect 的“必定进入／必定不进入”，再由 size-0 的生命反馈或其他 relay 把结果传回主流程；它不是把任意 Rule 变成通用的执行开关。

### 什么时候优先考虑这条路径

出现下列任一信号时，Agent 应先检索本节和 [Size-0 召唤物](05-size0召唤物.md)，不要直接堆叠更多未经核对的目标字段：

- 条件涉及另一个单位的体型、站位、模式、类型或跨侧队伍组成，而当前 Effect 只能拿到原始技能目标；
- `target_enemy_rank` 只能检测已选中的目标，不能读取所需的其他站位；
- Rule 能判定条件，但没有直接的“若 Rule 成立就执行后续 Effect”语法；
- 需要在后续推拉、召唤、set、模式切换或其他分支前先得到一个稳定的真假结果；
- 直接使用 `.target`、`target_group` 或跨侧筛选会扩大目标范围，无法满足目标最小化要求。

### 通用结构

```text
size0Spawner 生成中间载体
→ 在载体或正确的施术者侧安装始终存在的基准概率 Buff
→ 安装带 Rule 的极大正向或负向概率 Buff
→ 执行一个使用同一概率 stat_type 的探测 Effect
→ 探测成功/失败编码为 size-0 生命变化、relay Buff 或后续分支
→ 清除本阶段基准 Buff、Rule Buff、探测 Buff 和 relay 状态
```

最常见的布尔门是：

```text
基准：始终生效的 -N 概率修正
条件为真：Rule 成立时再加 +N 或更大的正向修正 → 打开探测 Effect
条件为假：Rule Buff 不生效，仍保留负基准 → 关闭探测 Effect
```

反向分支可以把正负基准互换，或使用 `is_false_rule`；不要把两个临时 Buff 的正负相抵误当成已经完成清理。每个阶段都应有明确的 ID、调用来源和二段驱散/清理顺序。`+40000`、`-40000` 是已收录推拉与跨侧筛选案例中的强门数值，不是所有概率系统的通用常量；实际数值必须按目标抗性、施术者施加率、其他同类 Buff 和最终概率上下限复核。

### 多条件不是同一 Buff 的多 Rule

Buff 每个定义只有一个 Rule；需要多个条件时，改用多个 Buff、ID 定向驱散、条件清理或其他已确认的组合机制，并分别核对时序和残留。不能把多个条件直接写成同一个 Buff 的两套 Rule。

### 必须先核对的概率类型与目标

- 只能修正与探测 Effect 匹配的概率 stat_type。例如 `debuff_chance` 只控制减益类 Effect，`move_chance` 只控制位移类 Effect；不能用任意 `chance` Buff 代替对应施加率。
- Rule Buff 的持有者、被检查目标和探测 Effect 的最终目标必须分开核对。进攻型/施术型 Rule 通常由施术者身上的 Buff 检查本次操作目标；跨侧筛选需要另查 `target_group`、反向 Effect 和实际目标映射。
- 目标抗性或施加率会参与最终概率时，正负极大值只是在当前已知范围内留下足够余量，不代表绝对数学无限大；遇到不同 stat_type、特殊 target、不同调用来源或未确认的抗性链，必须标记边界。
- 不能把 `.keyStatus`、`.skill_instant true` 或 `.monsterType` 与 `target`/`target_enemy_group` 组合来做这条逻辑门；它们有独立的崩溃和临时 Buff 限制。

### 与 size0Spawner 的衔接

如果逻辑门结果要由生命反馈回传，载体必须遵循 [size0Spawner 默认模板](05-size0召唤物.md)：小初始最大生命、百分比扩展、回满、第二次扩展不回血，以及方向 sentinel。死而不僵目标上的召唤或 set 通常会被阻断；只有对应 Effect 同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 才能突破。需要的中间对象和变身应优先在自灭前完成；若依赖双字段例外，须同时核对 set 的 HP 继承/重置结果。逻辑门只解决“条件真假如何传递”，不改变 size-0 的时序、死亡、碰撞箱或清理边界。

这是一种**条件性通用设计模式**，不是任何 Rule、任何 Effect 或任何调用来源都已经实测可复用的万能开关。先用直接 Rule 能完成的最小写法；只有直接路径缺少目标、时序或分支能力时，才引入 size-0 逻辑门。引入后先尝试让一个 size-0 同时承担探测、生命反馈和 relay；只有单个载体无法满足并发状态或时序隔离时，才增加第二个 size-0。

## `.on_hit` 与 `.on_miss`
- 两者主要在攻击技能中决定 Effect 是否进入结算；同次攻击带出的饰品 Trigger 和附魔 Buff Effect 也使用本次攻击的命中/未命中结果。
- `.on_hit true`：攻击命中时允许该 Effect 触发。
- `.on_miss true`：攻击未命中时允许该 Effect 触发。
- 友方技能不会被闪避，因此通常显式写为双 true，使 Effect 正常执行。
- 当前观察认为友方技能中的双 false 会使 Effect 不触发；不要把双 false 用作友方技能的常规 Effect。
- `.on_hit`、`.on_miss` 省略时默认均为 `false`。

在 actout、道具 Effect、spawn Effect 等没有攻击命中语义的调用位置，这两个字段可能没有普通攻击技能中的限制作用；必须结合调用方机制判断。

## `.keyStatus`、`.skill_instant` 与 `.monsterType` 的特殊概率
包含以下条件字段的 Effect 具有特殊 `.chance` 行为：

- `.keyStatus <status>`
- `.skill_instant true`
- `.monsterType <monster_type>`

已知规则：

- `.chance` 低于 `100%` 时会产生红字，同时概率会被强制视为 `100%`。
- `.chance` 高于 `100%` 时会进入无动画翻页迂回的特殊行为。
- 除非明确设计无动画翻页，不允许让包含上述有效字段的 Effect 使用高于 `100%` 的 `.chance`；常规写法使用 `100%`。

## `.keyStatus`、`.skill_instant`、`.monsterType` 的致命目标组合
同一条 Effect 只要满足以下任一条件：

- 存在有效 `.keyStatus <status>`；
- 写有 `.skill_instant true`；
- 存在有效 `.monsterType <monster_type>`；

则其 `.target` **绝对不得**写为以下任一值：

- `target`
- `target_enemy_group`

上述任一条件字段与任一致命目标值组合时，游戏必定立即崩溃。这不是红字、无效 Effect 或概率失败，不能作为可容忍写法。

既有资料还把 `target_group`、`target_group_other` 列为 `.skill_instant true` 的不安全目标；在其准确崩溃边界得到进一步确认前，同样禁止这样组合。

## 疾病 Effect：抗性上限、常规概率猜想与强制过抗
**常规疾病 Effect 不能只靠堆疾病抗性免疫。** 英雄疾病抗性有效范围为 0～95%。这两点分别由知识库编写者在 2026-10-21 和 10-28 确认，不依赖下方的公式。

显式写 `.force_resist_type disease` 时，先按上文已确认的减算门槛判断。下列乘算猜想针对**常规疾病施加**，不拿它代替强制过抗公式。

**未确认的乘算公式**（知识库编写者 2026-10-21 转述）：

该说法只涉及常规疾病 Effect：
`P = (1 - clamp(疾病抗性, 0, 95%)) × clamp(Effect .chance, 0, 100%) + C`，其中暴击时 `C = 20 个百分点`，非暴击时为 `0`。
- 这条猜想把 `.chance` 截到 0～100%，再乘剩余染病率；疾病路径是否实际这样截取、暴击修正是否按这个顺序参与、结果超过 100% 怎么处理，都未核实。`.chance` 字段本身允许负值和超过 100%。普通攻击暴击的骰点修正和 `.crit_doesnt_apply_to_roll` 见下节。
- **按猜想推算**：有效 `.chance` 为 100%、抗性为 95% 时，非暴击为 5%，若暴击另加 20 个百分点则为 25%。这是两种特定条件下的算例，不是所有疾病的概率下限。
- 若要让指定疾病必定生效，按该式需要先把抗性降至 0，再以有效概率 100% 进入实际施加判定。单独降抗不够，也不宜把这套猜想当作确定性开关。奇物、扎营和事件另查各自的施加路径。

## 暴击对 Effect 概率的影响
攻击技能暴击时：

- `.crit_doesnt_apply_to_roll true`：当前 Effect 的 `.chance` 不获得暴击概率加成。
- 省略该字段或写 `false` 时，比较使用的骰点加上全局规则 `effect_crit_roll_mod`。本体、明耀、狱火与血月的 `shared/rules.json` 均为 `-0.2`，即比较门槛等效提高 20 个百分点。Win64 Build 28385 中该修正作用于骰点一侧。
- 不要把概率修正与燃烧量混在一起。原生 Effect 燃烧暴击先取 `ceil(基础层数 × 1.5)`，再乘两侧层数修正并取整，见[专题 17](17-Buff持续时间类型与实际清除.md)。`.crit_doesnt_apply_to_roll` 是否也会关闭这一步，不能从骰点规则推出。

## 普通概率与过抗的比较边界

Win64 Build 28385 的常规路径中，基础 `.chance` 加上施术者生效且与该 Effect 名称匹配的 `effect_chance`。常规非 DOT 纯概率子效果使用 `有效骰点 < 概率门槛`。DOT 与常规过抗子效果使用 `有效骰点 ≤ 概率门槛 + 对应施加率 − 对应抗性`。单写燃烧、恐惧或愈合时，常规 DOT 判定的施加率和抗性两项均为零，仍使用包含等号的比较。详见 [DOT 概率与跳字](19-Effect性质不够确定.md#dotburn-与燃烧)。

`.force_resist_type` 先以指定抗性类型做一次总检，使用后一种比较。通过后，后续子效果在常规数值范围内不会因为再次比较骰点而失败。上述常规比较没有隐式钳位、重映射或随失败次数增加的保底。特殊字段的概率豁免见本页各节。

## Effect 概率骰子共享与隔离
同一技能针对同一技能目标的 Effect 共享原始骰点；已测的进攻向饰品 Trigger 也可与该次技能共享。只有在判定条件、骰点修正和比较符号一致时，才有“较低门槛成功，则较高门槛也成功；门槛相等则同成同败”。例如骰点恰好等于门槛时，普通纯概率子效果不通过，强制过抗的前置检定通过。群攻的不同技能目标各自判定 Effect 概率；攻击命中另用骰点。

同次技能对同一技能目标，技能类附魔引出的 Effect 也应与技能内 Effect 共享原始骰点（[经验判断](51-Effect概率骰子共享与隔离.md#技能类附魔与技能内-effect-的概率共享)，尚未严谨测试，尚未发现反例，游戏 Build 未核实）。

这不是“任何同一时序必定共享”的规则：`.individual_target_actor_rolls true`、不同单位、不同 ActorDot、受击 Trigger 等均会改变边界。完整的已测范围、推测和 Fire's Edge DLC 新内容的未确认边界见 [Effect 概率骰子共享与隔离](51-Effect概率骰子共享与隔离.md)。

## Effect 型标记强制过减益抗性

知识库编写者2026-11-06明确补充：对 Effect 型标记声明强制过减益抗性，可以使其像 Buff 型标记一样经过减益施加率与减益抗性判定，同时仍受“无法被标记”干涉。Buff 型标记不受“无法被标记”干涉；需要同时满足过减益抗性和可被阻止标记两项设计要求时，可以采用该 Effect 型写法。

## 守护与清除守护的通常概率豁免及强制过抗例外
未声明 `.force_resist_type` 时，以下字段在参数为 `1` 时会无视 `.chance`，也不受指定 Effect 的 `effect_chance` 制约：

- `.guard 1`：建立守护。
- `.clearguarded 1`：清除目标的被守护状态。
- `.clearguarding 1`：清除目标作为守护者提供的守护。

知识库编写者于2026-11-05补充：若对该 Effect 声明 `.force_resist_type`，守护及清除守护即可受强制类型对应的施加率以及 `effect_chance` 制约；指定类型的目标抗性按本页强制过抗规则处理。不能将通常情况下的概率豁免推广到强制过抗情形。

如果需要在技能命中/未命中语义有效的场合阻止它们，使用双 false：

```darkest
.on_hit false .on_miss false
```

双 false 可能产生红字报错。在 actout、道具 Effect、spawn Effect 等命中门无意义的场合，双 false 不能阻止上述三个字段执行。

### 概率守护：先掷骰再按标记调用

一件饰品原写 `.chance 65% .guard 1`，未强制过抗。命中、未命中均允许触发，只要目标合格就会守护。NeMeSiS 将 65% 移到了**修女个人回合开始**：

1. 饰品常驻 Buff 的 `turn_start_additional_effect_ids` 依次调用两个 Effect。先用 `clear_buffs_on_rule_active` 清掉残留标记和清理 Buff 自身，再以 65% 给修女施加隐藏标记。
2. 标记用 `skill` 条件限定 `gods_hand`（Hand of Light）。其 `attack_additional_effect_ids` 调用守护 Effect，守护正后方合格友军，无须 `has_buff` 查标记。
3. 标记只持续本回合（`1 after_turn`），守护仍是 `.guard 1 .duration 2`。标记到期不提前解除守护。

**每个个人回合判一次**，不是每轮、每次施放或每个目标各掷一次。同回合标记不变时，重复调用沿用同一结果。作者反馈与修订版配置吻合；65% 不是实测频率，作者的游戏 Build 未核实。

## 施加守护的前置清理要求与群体守护边界

真正施加守护之前，先处理已有的守护／被守护关系（知识库编写者 2026-11-18 确认）。用 `.clearguarded 1` 清掉目标身上受到的守护，用 `.clearguarding 1` 清掉目标作为守护者提供的守护。按要解除的关系选择清理对象和字段，**不等于双方都必须做两次清理**。跨侧守护中，对守护者使用 `.clearguarding 1` 无效（第 48 条 P1101/X1280）。实际解除关系也不等于按来源驱散，见[解除守护与守护源 Buff](15-Buff源与真驱散.md#解除守护与守护源-buff-bsrc_guard)。

若施术者或受术者已有守护关系，带 `.guard 1` 的技能缺少对应方向的清除字段，可能整条不执行却仍消耗回合。下节说明检查条件。怪癖 act-out、饰品等不做这项整技检查；群体守护是否要逐目标清理、如何处理多条旧关系，还没有统一做法。

## 技能虚假守护标志与防多重守护检查

**技能能否执行**与**旧守护是否实际解除**是两个问题。第 97 条 P1521–1524/X1871–1877 及第 98 条默语的补测（P1541–1558/X1904–1933）给出了以下技能检查：

- 技能带 `.guard 1`，且施术者或受术者任一方正在守护他人或正被守护时，检查技能内有没有对应方向的清除字段。正在守护他人的一方可能没有盾牌图标。
- 施术者守护受术者：有 `.clearguarded 1` 即可通过这项检查。受术者守护施术者：有 `.clearguarding 1` 即可。缺对应字段的样本中，整条技能不执行：不播动画、不跑技能 Effect，**仍消耗回合**，并有类似守护失败的提示。
- 检查只看字段是否存在，不检查清除对象、概率或是否执行。即便写给 `global` 或敌方全体，或者清除 Effect 使用双 false，检查也能通过。这不证明旧守护已清。怪癖 act-out、饰品等非技能入口不做这项整技检查。
- 真正执行清除时仍看目标和命中条件。未强制过抗时 `.chance 0%` 无法阻止清除；`.on_hit false .on_miss false` 仅在有命中／未命中语义时才有用（P1561–1564）。`.force_resist_type` 能改变实际过抗，未见它改变字段存在检查的对照。

多守护一仍可能成立。原表第97条 P1523/X1875 记录：多个守护者可指向同一目标，按 rank 顺序决定当前守护者；当前守护者因故无法守护（原表例为处于 AOE 范围等情况）时会顺延至下一位。该观察未确定同 rank 的优先级、失效原因或其他守护入口的排序规则。

双 false 的虚假 `.guard` 标志物另有特殊交互。原表第97条 P1527/X1882 观察到：目标已被守护时，即使技能用 `.guard 1` 配合 `.chance 0%` 和双 false 使虚假守护不会实际施加，防多重守护检查仍会阻止整条技能。因此，用于技能禁用式 Buff 冷却的虚假守护标志只需 `.guard 1 .on_hit false .on_miss false`；这里双 false 仍仅在命中／未命中语义有效的技能调用中能抑制实际守护，不能推广到 act-out、道具、spawn 等调用。

若施术者或受术者可能已有任一守护关系，原表第97条 P1530–P1535/X1887–X1895 给出的绕过办法是在虚假守护标志前放置虚假移除守护：`.chance 0% .clearguarded 1 .clearguarding 1 .on_hit false .on_miss false`。这组代码依靠清守护字段与双 false 在技能调用中的特殊组合，目的是让内建检查看到前置清除标记，同时不实际改变守护状态；不能将它当作非技能调用中的通用零效果写法。知识库编写者于2026-11-04澄清，虚假守护标志自身无须 `.chance 0%`，是否能靠双 false 抑制仍取决于命中门是否对此调用有效。虚假标志不实际建立守护，不能拿这个办法代替真正施加守护前的清理。


## 强制过抗读取抗性：原值概率利用、加减平移与量程分段

**利用读取失败时放行、读取成功时抑制的补集关系，可以把目标抗性减去读取者施加率的差值，用作另一条 Effect 的等效概率。** 施加率为零时，直接利用的是抗性原值。前置改变抗性或施加率会相应平移读值。分段只为扩大量程，并非把具体数值丢掉、只留下区间标签。依据：知识库编写者 2026-11-06 澄清。

### 基础流程与抑制方向

以自身死抗作为实际 Effect 成功概率为例：先以100%基础概率向自身尝试施加一个抑制 Buff，声明强制过死抗；该 Buff 用 `effect_chance` 抑制实际 Effect。再尝试执行实际 Effect，其基础概率至少100%，不自带过抗，且须保证未受抑制时必定成功、被抑制时不成功。

- 读取 Effect 成功：获得抑制 Buff，实际 Effect 不生效。
- 读取 Effect 失败：未获得抑制 Buff，实际 Effect 生效。

因此，实际 Effect 利用的是读取检查的失败概率，而不是成功概率。原记录把抑制分支写反，也错误概括为“只支持离散区间判断”，这些说法均撤回。

### 原值、加减与转化用途

例如英雄死抗 67%，读取者没有对应修正，补集放行率就是 67%。读取前把有效死抗降 10 个百分点，得到 57%，不是把 67% 乘以 90%。若“死抗穿透”指读取者的 `deathblow_chance`，按 Win64 Build 28385 的 `death_blow` 前置检定，改为使这一项从 0 增至 10%，同样得到 57%（`R − S`）。这是从已核验的施加率项推得的等价替换，限于读值仍在量程内且其他项不变；不是把常规死门致死率或全局基础值当成这里的施加率。

知识库编写者举例：“每有 100% 流血概率，+10% 腐蚀概率”。这里指 `bleed_chance` 每增加 100 个百分点，`poison_chance` 增加 10 个百分点，不是将原有腐蚀施加率乘以 1.1。例子未约定不足 100 个百分点的余量怎样处理，也不限制其他方案的换算粒度。

### 共享骰点定位与补偿读取：仅记推理思路，不提供代码

以下是知识库编写者 2026-11-06 提出的**推导**。比较符号按上文 Win64 Build 28385 的核验结果校正；整个探针流程的实测精度未定。

1. 在同一共享范围内，用一组门槛不同、没有额外修正的纯概率非 DOT 探针定位骰点 `r`。例如 30% 失败、31% 成功，按 `r < 门槛` 可知 `30% ≤ r < 31%`。定位的是骰点区间，不是某条 Effect 的成功率，也不限制抗性只能在 0%～100%。
2. 以 `C` 表示读取 Effect 的基础概率，`S` 表示实际施术者的分类施加率，`R` 表示实际目标的对应抗性。排除其他概率及骰点修正时，`.force_resist_type` 前置判断为 `r ≤ C + S − R`，等号通过。
3. 把同一个 `r` 加到读取概率中，`r ≤ C + S − R + r` 化为 `R − S ≤ C`。改变 `C`，即可用成败分界检测 `R − S`。
4. 用估计值 `r̂` 补偿时，实际分界是 `R − S ≤ C + (r̂ − r)`。精度取决于探针和阈值两次扫描的步长。只有 `S` 为零、已知或已抵消，才能从差值恢复 `R`。

不要把“给读取概率加骰点”改为“从普通最终概率减骰点”。后者对非 DOT 纯概率子效果给出 `r < P − r`，即 `P > 2r`；对采用包含等号比较的判定则是 `P ≥ 2r`。两种写法都没有消掉随机项。若走补集流程，还要分别写出抑制与放行条件。

探针与读取必须使用同一有效骰点。已确认技能 Effect 与它召唤出的 size0 的 spawn Effect **相互独立**，不能跨这两处传递同一骰点。严格同一个 size0 实例内各条 spawn 大概率共享；附魔也可能沿用同类饰品 Trigger 的共享范围。这两点仍是推测，详见[专题 51](51-Effect概率骰子共享与隔离.md)。

### 对应施加率干扰

读取流血抗性时，施术者的 `bleed_chance` 会等量抵消目标的流血抗性。强制过 `death_blow` 同样计入实际施术者的 `deathblow_chance`，无论施术者是英雄还是怪物。大多数单位没有这项修正，不能因此把“英雄读英雄通常不受影响”当成职业豁免。只有 `disease`、`trap` 在这八种前置检定中没有对应分类施加率。依据：上文 Build 28385 施加率表及下方死抗实例。

可以用有效施加率为零的 size0 单独执行读取，以隔离原施术者的加成。若继续使用依赖共享骰点的分段补集方案，要把依赖它的判定放在一起。知识库编写者 2026-11-09 推测**严格同一只 size0** 的各条 spawn 共享骰点，11-27 补充暂未见反例；这不包括同小类的其他单位。

技能里一条最终概率 30% 的 Effect 成功，并不能保证随后召唤的 size0 的 spawn 内同为 30% 的 Effect 成功。如果只把已判定的分支结果传回，后面不再用原骰点比较，就不依赖跨单位共享。完整回传链待验证。记录编号：`SKILL-SPAWN-INDEPENDENT-01`。

### 0%～500%抗性的量程分段

以下既有量程案例仍保留；不额外加入施加率抵消步骤时，案例读取值仍为抗性减读取施术者对应施加率。

对于0%～500%的抗性，需要分成5个100%区间读取：0～100、100～200、200～300、300～400、400～500。**分段与直接利用具体抗性值并不冲突**；它解决一次概率窗口覆盖不了全部量程的问题，不代表只能获得区间标签。英雄死抗0%～87%，不因这一方案而要求分5段。等效计算概率可以是267%等超过100%的值；它不表示事件发生频率超过100%，更不表示最终Effect重复执行。

知识库编写者早期给出的分段草案：以500%基础概率读取的 Effect 为 A；A 成功时抑制下一条 B，A 失败时 B 未被抑制而必定成功，B 的作用是抑制后续全部操作。随后按400%、300%、200%、100%继续读取。该A/B方案作为历史设计过程保留；当前单次最终Effect的代码案例采用下方的共享概率修正方案，不再把历史草案当作唯一实现。

如果使用 size0 但定向不方便，可混合 `target_in_rank`、`effect_chance`、对群反向、技能标记等流程实现特定站位定向；`effect_chance` + `actor_base_class` 的仿 Spawn 定向也可作为选项，但职业筛选不能当作排除自身（见[专题 78](78-actor_base_class目标判定.md#限制)）。知识库编写者明确补充。

### 不使用size0的施加率抵消流程（2026-11-07）

知识库编写者提出的设计方案，按以下条件推导。

1. 先按原有抗性读取流程读取目标抗性减实际读取施术者对应施加率，尝试抑制最终Effect；必须在降低抗性之前完成这一步。
2. 极大降低最终Effect实际受术者对应抗性，使该抗性实际生效值归零。
3. 只调用一次最终Effect，额外声明相同抗性类型的force_resist_type；零抗性下重新计入对应施加率，以抵消读取阶段减去的施加率。
4. 完成后善后，清理本流程的临时减抗与概率修正，避免改变其他效果；不是清空目标所有同类Buff。

**抵消对象与条件：**R为读取阶段受术者的原对应抗性，S_read为实际读取施术者的对应施加率；零抗性最终阶段重新加入S_final。设计意图为读取时减、发生时加，只有S_final与S_read来自同一对应数值且执行期间未变化时，才能按(R−S_read)+S_final=R抵消。不要求所有设计中读取受术者与最终受术者必为同一个单位，但归零必须落在最终Effect实际读取抗性的受术者上。

**反向时的施术者与受术者：**不可机械套用旧目标版示例：旧版读取由A对B，最终Effect反向由B对A；此时读取用A的施加率，最终用B的施加率，且最终受术者为A。若两者数值不一致，不能声称自动抵消，也不能只降低B抗性就声称最终判定是零抗性。须重新核对施术者、受术者、概率Buff持有者与必要的流程调整。自身版前后均自身施术，不存在因反向换人导致的这一差异。

**不适用范围：**不适用于最终Effect原本就要求过抗且需保留该正常判定的情况：前置清零抗性会破坏它本来应有的过抗判定；force_resist_type还会替代原抗性类型而不是追加第二套判定。不能把本方案当作保留原过抗行为的通用补丁。

**备选：**若最终 Effect 本来就要求过抗，可考虑探针补偿，或由有效施加率为零的独立单位承担读取。前者的精度、后者的完整回传流程未实测。

上述代数抵消要求读取和最终判定处于所需概率共享范围，读值未超出分段量程。尤其要确认临时减抗已生效、最终判定使用的抗性确实为 0。

来源：的application_rate_cancellation_without_size0。


### 共享概率下的两次补集：最终Effect只执行一次

知识库编写者明确确认：在所需概率共享范围内，五个读取Effect使用500%、400%、300%、200%、100%基础概率；每成功一次，给**同一个最终Effect**减100个百分点概率。最终Effect基础概率500%，全部读取后只调用一次。两次补集关系使其等效计算概率为被读取抗性减读取施术者对应施加率；不是把抗性换算成多次执行，也不是只能在不共享骰子的假设下求期望。

例如读取流血抗性 267%、对应施加率 0。500%、400% 两次读取必成，300% 的门槛为 33%，200%、100% 两次必败。同一骰点 `r ≤ 33%` 时，共成功三次，最终 Effect 得到 200%；`r > 33%` 时，成功两次，最终得到 300%。**整个流程等效 267% 的计算概率**。这不是把两个独立事件的期望当作结果，也不是在一个 Buff 里存储 267 或多执行两次。

可以用后续统一减 200 个百分点来理解这里的“等效”：在无其他修正、最终为普通非 DOT 纯概率子效果时，前一分支门槛变为 0%，后一分支变为 100%，最终只在原骰点大于 33% 时放行，对应 67% 的概率。这个例子解释分支关系，不是两套写法在同一个骰点上必定选中同一分支。技能与饰品 Trigger 是否共享，按[专题 51](51-Effect概率骰子共享与隔离.md)逐项核对；附魔照搬同类 Trigger 仍为推测。不要让 `.individual_target_actor_rolls true` 在后续项改用新骰点。

**为什么可以再加回施加率？** 以死抗 67%、读取者 `deathblow_chance` 为 20% 为例。先读出等效的 47%：同一骰点 `r ≤ 53%` 时最终门槛降到 0%，否则保留 100%。把最终受术者的死抗降到 0，再以相同的施加率强制过死抗，两支门槛分别变为 20%、120%。放行的是 `r ≤ 20%` 或 `r > 53%`，两段合计 67%。这说明恢复的是成功概率，和直接用 `r ≤ 67%` 选中的骰点并不相同。

一般地，取 100% 为一个单位，读值 `W = R − S` 在 `[0,n]` 内，按 `n,n−1,…,1` 读取，每成功一次从最终基础门槛 `n` 减 1。给定同一有效骰点 `0 < r < 1`，修正后的门槛 `F` 等于满足 `k < W+r` 的读取档位数，所以 `0 < W+r−F ≤ 1`。再统一加上与骰点无关的 `q`，最终过抗条件 `r ≤ F+q` 就是 `W+r−F ≤ W+q`。左侧相当于把骰点循环平移。按均匀连续骰点计算，放行率就是 `min(1, max(0, W+q))`；`q=S` 时便抵消了施加率。这个推导不要求引擎先把门槛截断，也不保证浮点边界上的逐点等价。

### 流血抗性代码案例：自身版与目标版

定义原调用方施术者为A、原调用方单体目标为B。这里的“流血概率”明确指bleed_chance施加率，不是读取Effect自己的基础.chance。

**案例没有排除施加率干扰。自身版等效A的流血抗性减A的流血施加率；目标版等效B的流血抗性减A的流血施加率。** 不能省略“谁的抗性”和“谁的施加率”，也不能称作已隔离施加率的纯抗性值。

所有effect_chance均采用简写。最终Effect治疗1只是观察载荷，不是读取流程必须治疗。按顺序在同一普通queue false层调用；只引用一次最终Effect，且它不能额外自带过抗或忽略概率。辅助Buff持续1但没有即时清理：重复执行前必须确认上次Buff已消失；不要把它当成已经具备生产环境善后清理的完整机制。分段案例覆盖有效读值0%～500%；被施加率平移到范围外的数值不由本案例保证保留。观察治疗还需排除满血、治疗修正及治疗暴击等干扰。

#### 自身版：无需反向

A自身的流血抗性 - A自身的流血施加率bleed_chance；不是完全不受施加率影响的纯抗性读取。

全部.target performer，不反向。读取施术者、读取受术者、辅助Buff持有者、最终Effect施术者、最终治疗对象均为A。

```darkest
effect: .name "BR_Self_Read_500" .target performer .chance 500% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Self_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Self_Read_400" .target performer .chance 400% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Self_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Self_Read_300" .target performer .chance 300% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Self_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Self_Read_200" .target performer .chance 200% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Self_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Self_Read_100" .target performer .chance 100% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Self_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Self_Final" .target performer .chance 500% .heal 1 .on_hit true .on_miss true .queue false .has_description false
```

调用顺序：

```text
"BR_Self_Read_500" "BR_Self_Read_400" "BR_Self_Read_300" "BR_Self_Read_200" "BR_Self_Read_100" "BR_Self_Final"
```

#### 目标版：读取不反向，最终Effect反向

原目标B的流血抗性 - 原施术者A的流血施加率bleed_chance；不是B抗性减B施加率，也不是A抗性减B施加率。

五个读取Effect均.target target且不反向：A读取B，辅助effect_chance Buff落在B。最终Effect为.target target .swap_source_and_target true：改由B向A施放，读取B持有的概率修正，示例治疗对象为A。不得仅把自身版本的performer机械替换为target而遗漏最终Effect的反向。

```darkest
effect: .name "BR_Target_Read_500" .target target .chance 500% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Target_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Target_Read_400" .target target .chance 400% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Target_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Target_Read_300" .target target .chance 300% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Target_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Target_Read_200" .target target .chance 200% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Target_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Target_Read_100" .target target .chance 100% .force_resist_type bleed .buff_type effect_chance .buff_sub_type "BR_Target_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "BR_Target_Final" .target target .swap_source_and_target true .chance 500% .heal 1 .on_hit true .on_miss true .queue false .has_description false
```

调用顺序：

```text
"BR_Target_Read_500" "BR_Target_Read_400" "BR_Target_Read_300" "BR_Target_Read_200" "BR_Target_Read_100" "BR_Target_Final"
```

**目标恰好为自身时的兼容性：**目标B可以恰好就是原施术者A。此时读取为A读取A，辅助Buff落在A；最终Effect的反向交换同一单位后仍为A对A施放，依然能使用A持有的effect_chance修正，不会因反向多执行一次或减两次概率。因此本目标版兼容目标为自身，无需另加分支或同时调用自身版。等效值退化为A的流血抗性减A的流血施加率。该结论来自知识库编写者明确说明反向自身仍可响应，加上对本案例目标、持有者及调用次数的语义核查。

概率共享下等效267%的结论与附魔范围推测由知识库编写者2026-11-06明确补充；代码为会话设计案例。


### 英雄死抗读取代码案例：自身版与目标版

英雄死亡抗性death_blow有效范围0%～87%，仅需一段100%基础概率读取。A为原施术者，B为原调用方的单体目标。实际等效值分别为**A的死抗减A的死击施加率deathblow_chance**、**B的死抗减A的死击施加率deathblow_chance**；不要把deathblow_chance与death_blow混为一项。

本代码直接采用读出值。若设计要求效果概率严格等于目标死抗，应在读取时确保实际施术者的有效死击施加率为零，或准确抵消这一项。也可以用下述独立 Size-0 承担施术。知识库编写者指出，大多数英雄和怪物通常没有这项修正，因此预期施加率为零、允许偶发偏差的常规设计可沿用直接写法。能从 Buff 或 Mod 获得该属性的施术者仍按实际有效值计算。读取与最终Effect须共享所需概率并按顺序在同一普通queue false层调用；不能跨技能与召唤物 spawn 假设共享；同一实例内多条 spawn、同类附魔的共享仍按上文推测处理。读取成功则给最终Effect减100个百分点；最终Effect基础100%、不额外过抗且只调用一次。治疗1是测试载荷，辅助Buff持续1但没有即时清理，再次使用前须确认旧Buff已消失。

原施术者的有效死击施加率不明时，可召唤一个有效 `deathblow_chance` 为零的 Size-0，由它直接对原本要读取的单位施放强制过死抗的 Effect。该次检定取 Size-0 自己的施加率，因此可隔离原施术者的修正。可以用 Spawn 定向，也可以用对群 Effect 按站位或其他条件筛选。需要额外处理时，可以再召唤新的 size0，由新实例执行对应的 Effect。原话“多走几个回传”指增加 size0 的召唤次数。每次调用都要核对实际施术者、读取对象和最终生效目标。

沿用减概率的补集写法时，读取与最终判定须使用同一有效骰点。如果后续 size0 只根据已经判定的分支结果执行效果，该次判定只需在原调用内完成。若后续 size0 还要作用于先前选中的同一单位，需要为后续调用安排定向。此处尚无完整链路的实测。定向方法见[专题 07](07-spawn定向.md)。

#### 死抗自身版：无需反向

A自身的死亡抗性death_blow - A自身的死击施加率deathblow_chance。

全部.target performer，无需反向。读取、辅助Buff持有者和最终Effect施术者均为A，示例治疗对象也是A。

```darkest
effect: .name "DB_Self_Read" .target performer .chance 100% .force_resist_type death_blow .buff_type effect_chance .buff_sub_type "DB_Self_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "DB_Self_Final" .target performer .chance 100% .heal 1 .on_hit true .on_miss true .queue false .has_description false
```

调用顺序：

```text
"DB_Self_Read" "DB_Self_Final"
```

#### 死抗目标版：兼容目标为自身

原目标B的死亡抗性death_blow - 原施术者A的死击施加率deathblow_chance。

读取Effect使用.target target且不反向，A读取B并把辅助Buff施加给B。最终Effect使用.target target .swap_source_and_target true，由B对A施术，使用B持有的概率修正；示例治疗对象是A。

```darkest
effect: .name "DB_Target_Read" .target target .chance 100% .force_resist_type death_blow .buff_type effect_chance .buff_sub_type "DB_Target_Final" .buff_amount -100% .duration 1 .on_hit true .on_miss true .queue false .has_description false .suppress_resist_popup true
effect: .name "DB_Target_Final" .target target .swap_source_and_target true .chance 100% .heal 1 .on_hit true .on_miss true .queue false .has_description false
```

调用顺序：

```text
"DB_Target_Read" "DB_Target_Final"
```

**目标恰好为自身时的兼容性：**B可以恰好是A。此时读取A的死抗减A的死击施加率，辅助Buff在A，反向后最终Effect仍是A对A施放，可正常响应；不需要额外分支或同时执行自身版，不因反向多施加Buff或多执行最终Effect。

这两版死抗代码是知识库编写者于 2026-11-06 确认收录的设计示例，不是另一次实机测试的结果。
