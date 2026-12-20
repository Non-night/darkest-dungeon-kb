# target、群攻重复与 apply_once

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 新版新增目标类型（2026-11-05采纳）

| `.target` 值 | 目标语义 |
|---|---|
| `target_hero_random` | 随机选择一名英雄；与 target_enemy_random 的随机怪物区分，不按施术者友敌关系替换。 |
| `performer_adjacent_random` | 以施术者为参照，随机选择一个相邻单位。 |
| `performer_adjacents` | 以施术者为参照，选择两侧相邻单位。 |
| `performer_adjacent_front` | 选择施术者前方相邻单位。 |
| `performer_adjacent_behind` | 选择施术者后方相邻单位。 |
| `target_adjacent_random` | 以原目标为参照，随机选择一个相邻单位。 |
| `target_adjacents` | 以原目标为参照，选择两侧相邻单位。 |
| `target_adjacent_front` | 选择原目标前方相邻单位。 |
| `target_adjacent_behind` | 选择原目标后方相邻单位。 |
| `other_trinket` | 选择另一装备饰品槽；三个及以上槽位时，取最左侧非发起饰品所在槽，可能为空，即使更后面的槽已装备饰品。 |

- 相邻目标以 performer 或原 target 为参照；不要把说明文字中的 `x_front`／`x_behind` 当成实际枚举，实际字段含 `_adjacent_`。
- `other_trinket` 是饰品目标，不是饰品佩戴者。文档明确支持以饰品为目标的 `.set_trigger_limit`；不要继续一概要求目标只能为 `this_trinket`。其他操作字段能否作用于另一槽位饰品，应按字段证据分别核对。

### 饰品目标的调用边界与描述差异

知识库编写者于 2026-11-11 测试了技能直接引用及饰品静态 Buff 附魔。在当时的配置中，`this_trinket` 和 `other_trinket` 均未生效。

2026-11-28 实测确认，已装备饰品的 `was_killed_additional_effects` 与佩戴者技能共用同一条 `.target this_trinket .is_trigger_effect true` Effect 时，技能调用可扣减饰品的剩余触发次数。 [配置与实测](48-饰品AdditionalEffects触发与顺序.md#技能调用饰品登记的-effect)。

目标标题看描述的调用入口，不能用来判断 Effect 是否生效：

- **技能直接引用、饰品静态 Buff 附魔的原测试**：`this_trinket` 没有额外的目标标题，`other_trinket` 有。原测试未记下后者显示的具体文字（知识库编写者 2026-11-11）。
- **饰品 Trigger 描述**：简中 `this_trinket` 的标题是“此饰品： ”，含末尾半角空格，UTF-8 共 13 字节。原版 `dlc/4964110_fires_edge/localization/rd.string_table.xml:822` 的 `effect_tooltip_this_trinket` 本身为“此饰品：”（12 字节），另 1 字节来自拼接。见 Build 28385 的[描述专题](100-技能描述容量拼接排版与面板战斗可见性.md)第 19、25 节及 F150。

### 新增目标的其他边界
- 文档没有说明空位、大体型、阵营边界、首尾目标缺失、多名相邻者的处理与新目标的特殊抗性规则。
- AOE 仍需逐次计算最终受术者集合；新增相邻目标不自动提供整次技能去重。`performer_adjacents`／`target_adjacents` 可产生多个目标，实际独立掷骰语义仍按对应机制证据核对。
- 来源：新版《Darkest Dungeon Modding Update | Feature List》B010–B017；知识库编写者于2026-11-05要求采纳，且已明确新版文档优先。

## 随机怪物：默认目标和最终目标

`target_enemy_random` 从怪物一侧随机选一个，不是“总从施术者的敌人里选”。`target_hero_random` 则选英雄。**两种随机目标的前置条件分别待测**：整合版 `Effects!D16` 称随机怪物要求调用方的默认目标在英雄侧，尚未验证默认已指怪物时能否重抽。`Effects!B17:C17` 只给出随机英雄的选取对象。知识库编写者提醒随机英雄也可能受默认目标限制，但限制哪一侧、是否与随机怪物相同都不确定。

- 原版 `pile_of_ash` 的 `round_end_additional_effects` 调用 `On Round End If in Inventory Random Monster Burn`。它写了 `.is_in_inventory true` 和 `.target target_enemy_random`，不是普通攻击指定怪物的例子。见饰品和 Effect 行号。
- [专题 92](92-附魔自附魔时序与 AWR 边界.md)的战斗开始附魔测试能选中已召出的 size-0。抽中谁、是否交换施受，以及最终 Buff 是否按同侧算，是三个问题；同侧规则见专题 95。

## 技能初始目标与 Effect 目标映射

技能 Info 的 target 字段与 Effect 的 target 字段位于不同调用层。检查调用次数和最终受术者时，先分别确定：

- Info target 决定本次技能提供的初始目标集合。单体技能只有一个初始目标，因此只产生一次以该目标为输入的外层 Effect 调用。
- Effect target 把本次调用提供的目标映射为最终受术者。target 保留当前目标；target_group 把这一次调用映射到目标一侧全体。
- 因此，单体技能中的 Effect 即使写 target_group，也只是一次调用映射到多个最终受术者；它不会生成按多个初始目标逐次调用的 AOE 外层循环。
- 群体 Effect 目标列表的骰点处理按专题 51 的 individual_target_actor_rolls 与已确认调用规则分析。只有实际代码提供多个初始目标或其他重复调用入口时，才纳入 AOE 重复结算；不要把调用链中未使用的随机目标或其他目标机制带入概率推导。

## 群攻调用
群攻技能通常按每个单体目标分别调用其 Effect；`.target` 再把本次调用提供的目标映射为最终目标。

**挨打时和打完后的层数可能不同。** AWR 和直伤逐个目标相继结算。AWR 每次都给全队加一层时，四个目标受伤时依次有 1、2、3、4 层，打完各有 4 层。前提和过程见[专题 04](04-queue与AWR.md#aoe-的分层遍历)。

**群体目标的死而不僵检查**：`performer_group`、`target_group` 等逐个检查最终目标；反向 Effect 按交换后的实际施术者逐个检查。遇到死而不僵的单位，只有同一 Effect 同时显式写 `.can_apply_on_death true` 和 `.can_apply_on_corpse true` 才能通过该检查；不通过只影响该单位，不连带跳过其他目标。这与 AOE 重复调用是两个不同问题。详见[专题 28 的目标死亡门与双字段例外](28-spawn、生命反馈与size0执行链.md)。

## Effect 自带对群与 `.target` 的区别

知识库编写者补充：`kill_enemy_types` 虽然名称和参数看起来像“对一组怪物操作”，但它本身不自带对群范围；它仍然只作用于该 Effect 的最终目标，最终目标由 `.target` 决定。若 `.target target`，只处理当前目标；若明确写 `.target target_group` 或其他群体目标，才按该目标映射处理。

目前 Effect 中确认的自带对群效果只有 `.shuffleparty`（群体乱位）。除 `.shuffleparty` 外，其他 Effect 都不能仅凭字段名称或参数看起来像复数，就推断为自动作用于目标群体；必须逐条检查 `.target` 和调用方提供的目标集合。

| 写法 | 最终范围 |
|---|---|
| `kill_enemy_types` + `.target target` | 当前 Effect 目标；按参数筛选能处理的 enemy_type，不自动扩展到目标群体 |
| `kill_enemy_types` + `.target target_group` | 由 `.target target_group` 映射出的群体 |
| `.shuffleparty` | 当前确认的 Effect 自带对群逻辑；仍须核对调用方和目标上下文 |

| 调用情况 | apply_once | 常见结果 |
|---|---:|---|
| 群攻，Effect 指向 `target` | false | 对每个技能目标各生效一次 |
| 群攻，Effect 指向 `target` | true | 同名 Effect 通常只实际生效一次 |
| 群攻，Effect 指向群体 | false | 每个调用目标都触发一次全体 Effect，造成全体重复 N 次 |
| 群攻，Effect 指向群体 | true | 同名 Effect 通常只执行一组；筛选条件可能影响是否消耗这一次 |
| 单体技能内重复调用同名 Effect | true | 已观察到只实际生效一个 |
| 饰品 Trigger 等流程重复调用同名 Effect | true | 也会受到去重干涉 |

## AOE 中的逐目标调用、状态依赖与 `apply_once`
AOE 技能会按照调用方提供的每个目标分别调用所引用的 Effect。因此，不能只看到技能本身是“一次群攻”，就默认其中每条 Effect 也只执行一次。

### AOE 中依赖状态的 Effect 要按实际时序逐目标检查

AOE 里凡是生效条件或结果依赖某个状态是否存在或其当前值的 Effect，都要按[专题 04 的 AOE 分层遍历顺序](04-queue与AWR.md#aoe-的分层遍历)，逐个目标检查该 Effect **实际执行时**所依赖的状态是否仍然存在且满足条件。不能假定先对一个目标完成整套技能流程，再处理下一个目标：不同目标可能依次处于不同的大时序层。

检查时要确认所依赖的状态属于施术者、当前目标，还是会被多目标调用共同读取或改变的其他单位或本次技能状态；再核对前序 Effect 或目标是否建立、改变、消耗、移除该状态，以及后续目标执行前是否重新补入。若状态在某目标的 Effect 执行前已经改变或消失，就按该时点的实际状态重新判断这条依赖效果对该目标是否仍有意义。不能只因 Effect 被重复调用，就认为它对每个目标仍有相同的前提。这里讨论的是时序与状态可用性，不是新增的 AOE 专属效果机制，也不等同于 `.apply_once` 去重。

反向偷取的实测观察是这一检查的一个例子：

知识库编写者于 2026-12-16 补充的实测观察：AOE 逐目标调用中的反向偷取（把施术者自身已有的流血等状态转给目标），以及单次调用内把反向偷取 Effect 映射到多个目标时，都只会实际转移给首个符合命中条件的目标。首个目标完成转移后，施术者身上的对应来源状态已被取走，后续目标便没有同一份状态可转；若在后续目标的 Effect 实际执行前再次给施术者补上该状态，后续符合条件的目标还可以再次获得转移。其他偷取同理：要按后续目标实际执行时点检查来源状态是否已被前序调用消耗、以及是否在此前补回。具体测试构建未注明。

这条观察的具体表现是来源状态被前序目标取走；它说明要按后续目标的实际执行时点检查前提，并不等于 `.apply_once` 去重，也不意味着同一 Effect 中其他伤害、治疗或概率分支只会结算一次。

### 最终受术者重叠与 `apply_once`

检查重点**不只是 Effect 是否再次指向群体**，而是每轮调用产生的最终受术者集合是否重叠。只要同一最终单位会在多个 AOE 调用轮次中再次成为受术者，就可能按技能目标数反复承受同一 Effect。典型情况包括但不限于：

- `.target performer`：每轮调用最终都落回同一个施术者；
- `.target performer_group`：每轮调用都再次作用于施术者方全体；
- `.target target_group` 等群体映射：不同外层调用产生重叠的最终目标集合；
- `.skill_instant true` 用于修饰同一个施术者或同一次技能结果：如果未写 `.apply_once true`，可能随每个 AOE 目标重复施加，使技能目标越多，当前技能获得的修正越强；
- 其他任何让不同外层调用最终落到同一单位或同一组单位的目标映射或条件简写。

群体映射仍是最直观的放大案例。例如：

```text
AOE 技能目标数 = 4
Effect.target = performer_group
Effect.apply_once = false
```

该 Effect 会因 4 个技能目标而被调用 4 次，并在每次调用中作用于整个施术者方队伍，即全队各承受 4 次；AOE 只有 3 个调用目标时，全队各承受 3 次。但即使最终目标只是同一个施术者，只要每轮调用都重新作用于该施术者，也同样存在按 AOE 目标数重复叠加的问题。

因此，制作或审查 AOE 技能时，必须逐条检查其引用的 Effect：

1. 该 Effect 是否会按每个 AOE 目标重复调用；
2. 每轮调用经过 `.target`、`.skill_instant` 或其他机制映射后，最终受术者分别是谁；
3. 各轮最终受术者集合是否重叠，是否会让同一单位多次获得伤害、治疗、压力、Buff、DOT、技能修正或其他可明显叠加的结果；
4. 设计需要“整次技能只执行一次”，还是有意要求“随技能目标数量增加而重复叠加”。

如果重复结果会明显叠加，而当前用户的设计没有明确说明是否允许随 AOE 目标数量增加，则这是会改变技能强度和机制的实质性歧义，**必须先询问当前用户设计意图**，不得自行添加或省略 `.apply_once true`：

- 当前用户要求整次技能只执行一次：通常考虑 `.apply_once true`，同时仍须检查同名 Effect 去重会不会误伤同一流程中的其他预期调用。
- 当前用户要求每个 AOE 目标都带出一次：保留重复调用，通常不写 `.apply_once true`。
- 当前用户尚未说明：先确认，不能把任一方案当成默认答案。

不得反向推断“AOE 中的 `.skill_instant` 一律必须写 `.apply_once true`”。`.skill_instant` 只是最典型的重复风险之一；是否去重仍取决于设计究竟要求整次技能一次，还是允许随目标数叠加。

## `individual_target_actor_rolls`
- 此字段用于 Effect 自身有多个目标的情况。Win64 Build 28385 中，`true` 时第一项目标复用传入骰点，其余项分别取新骰。`false` 或省略时，本次 Effect 各项目标沿用传入骰点。
- 同一目标在不同 Effect 中若处于后续项，不保证复用。AOE 技能的各次调用与 Effect 自身的目标列表分开计算。详见[骰点专题](51-Effect概率骰子共享与隔离.md)。

## apply_once 的范围
- 同一次技能里，同名 Effect 写多次也受 `.apply_once true` 限制，不只处理群攻。按名称核对重复即可；不是跨技能、跨回合的锁，也不负责随机选人。
- 饰品攻击、近战、远程、攻击暴击四类 Trigger 在同一次普通进攻中共用同名次数。关闭去重时，按各入口的“引用次数 × 实际触发次数”求和，详见[专题 48](48-饰品AdditionalEffects触发与顺序.md#进攻向饰品-trigger-共用-apply_once-次数)。反击时同名 AWR 另算。
- 普通 size-0 的 spawn 定向会对每个匹配单位调用，`.apply_once true` 也不能只选其中一个。

## 命中顺序：未完全确认
对于 `.on_hit true .on_miss false .apply_once true` 的群攻 Effect：如果第一个目标未命中、第二个目标命中，观察上第二个目标仍可能触发该 Effect。这提示 `apply_once` 可能在首次实际生效时才被消耗，而不是在首次调用尝试时立即被消耗。

不能把第一目标未命中推广到所有未生效原因。整合版（2026-12-12）`Effects!D13` 记录了另一种情况：AOE 打 123，`.target target_enemy_rank .clear_rank_target 2 .apply_once true` 在 1 号位的那次调用就消耗了次数，2 号位也没获得效果。若想筛出 2 号位而非限制调用次数，保留站位过滤，不加 `.apply_once true`。这是根据该例和[当前目标过滤](91-target_enemy_rank站位检测语义.md)得出的写法。`.chance` 失败和过抗失败是否消耗仍未确定。

## 其他边界
- 群体最终目标的应用顺序，社区资料记录为 rank 从低到高。
- 想做一次全体效果时，应避免群攻技能 + 群体 `.target` + `.apply_once false`，否则会按调用目标数重复全体 Effect。
