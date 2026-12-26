# Buff 源与真驱散

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 2026-11-05 新版更新

从 2026-11-05 更新起，**所有饰品 Trigger** 都不再强制 Buff 源，Effect 可用 `.buff_source_type` 指定来源。按实际来源安排持续时间、清除和真驱散，不必只为改源转接 size-0。饰品直接提供的[静态 Buff](47-饰品条目定义与装备Buff.md)仍是 `bsrc_trinket`，不是 Trigger 引出的 Buff。

旧版对照：第 100 条 P1573–1585/X1957–1970 中 `was_hit_additional_effects`、`was_hit_all_heroes_additional_effects`、`was_hit_all_monsters_additional_effects` 强制 `bsrc_trinket_additional_effect`，所以按另一个声明来源真驱散会找错源。第 101 条 P1589/X1977 测到相同限制的只有 `kill_performer_additional_effects`；其余击杀入口当时只是推测。旧限制已由官方更新取消，见[专题 48](48-饰品AdditionalEffects触发与顺序.md)。

详见[新版字段与修复](96-新版Modding更新Buff技能地牢饰品怪癖.md)。

## 偷取的使用限制

偷取仍不建议使用：可能错误地偷走不该被偷的 Buff，只有在严格受控的环境中才可自由使用。收录偷取机制或含偷取的方案，不代表推荐在普通环境使用；“标志物”用途不提供隔离其他 Buff 的性质。知识库编写者于2026-11-03明确补充。

### 主动按类型偷取与跨侧卡顿

`.steal_buff_stat_type` 按 `stat_type` 匹配，不看 Buff 源。偷别人的状态会将匹配项转给 Effect 发起者，自己偷自己则直接移除，俗称“超级真驱散”。常见的五种转移为流血 `hp_dot_bleed`、腐蚀 `hp_dot_poison`、愈合 `hp_dot_heal`、恐惧 `stress_dot`、延迟扰乱 `shuffle_dot`。同类的 Effect 型和 Buff 型都可能被转走。燃烧的合并与群体偷取有[单独限制](17-Buff持续时间类型与实际清除.md)。

多目标反向偷取是“依赖状态的效果须按实际时序逐目标检查”的一个例子：首个符合命中条件的目标取走施术者身上的来源状态后，后续目标没有同一份状态可转；若后续目标的 Effect 实际执行前又补入该状态，仍可再次转移。完整的 AOE 分层时序与逐目标状态检查见[专题 02](02-target与群攻重复.md)。

- 按类型偷取会波及城镇建筑等永久 Buff。整合版指出，建筑 Buff 不会向同一英雄重复发放，丢失后可能无法补回。只清自己定义的状态时，优先按 ID 驱散。
- 跨侧转移还可能造成卡顿。例如，把依赖英雄压力的 Rule 移到怪物身上，整合版记录约 70 条就已明显卡顿。对自己能控制的 Buff，可在不满足 Rule 时用 `remove_if_not_active: true` 移除；这会改变 Buff 的寿命，不能当成对所有外部 Buff 都有效的补救。此处是无效判定的开销，和下文一次偷取过多导致崩溃不同。

依据：整合版 2026-12-12 `Effects!A113:D114`，未注明测试构建。被动偷取的范围不同，见下节。

### 受击时被动偷取与 AWR 抑制

A 攻击 B 时，看 B 持有的被动偷取属性。名称中的 `buff`、`debuff` 说的是**从 A 身上转移哪类状态到 B**，不是这条属性本身的图标分类。

| B 的属性 | 从 A 转给 B 的内容 |
|---|---|
| `transfer_buff_from_attacker_chance` | 符合条件的 `bsrc_skill` 源增益 |
| `transfer_debuff_from_attacker_chance` | 符合条件的 `bsrc_skill` 源减益 |

被动偷取只取攻击者的技能源，不经过抗性。若只想保护某一组状态，可为其选用生命周期合适的非技能源；先核对自动清除和图标变化。攻击和反击都可触发：例如 A 反击 B，B 仍能偷走 A 的技能源增益。不要套用主动 `.steal_buff_stat_type` 的跨来源范围。

KKU 的对照：英雄已有技能源增益，怪物具有正值 `transfer_buff_from_attacker_chance`。在本次攻击的 AWR 给怪物施加同属性极大负值，持续 1 回合，用真光环源清理；攻击后英雄增益未被偷走。被动偷取在 AWR 之后的直伤阶段结算，故能用这种方式保护本次攻击。原表还给出进攻向饰品触发器 AWR 的用法。前提是抑制项实际落到对应目标并及时清掉，不能只看定义顺序。

两条被动属性自身均为正值减益、负值与零值增益。第 227 条 P3953 曾把第二条称作增益，P3959–3961 专门澄清正负分类，和 `stat_type` 数字表 74、75 一致；整合版 `Buff Types!D143` 的“一律增益”与此不符。依据：迂回表第 227 条 P3943–3964／X5177–5204（未注明构建）、整合版 `Buff Types!A143:D144` 及[默认分类表](../Buff/stat_type_amount_classification.md)。

## Buff 源声明
- `.buff_source_type <source>` 为 `buff_ids` 中声明的 Buff 指定来源。
- 参数是单个字符串。引擎不识别的名称不会创建自定义源，而是回退到 `combat_end` **来源**（下表第 34 项），不是将持续时间类型改为 `combat_end`。仅在资料表里没找到名字，不能证明引擎也不认识。
- 例：第 126 条 P1921–1922/X2469–2470 在单机写 `.buff_source_type bsrc_daze`，实际可以用 `combat_end` 源真驱散；它不是独立的迷乱源。马戏团的 `dlc/1117860_arena_mp/localization/arena.string_table.xml:174` 确有 `buff_bsrc_daze` 文本，但有本地化 Entry 不等于单机引擎注册了同名源。
- Buff 来源也可能由施加方式或其他专门字段决定。
- Buff 源会影响图标、清除方式和其他独有机制，不只是分类标签。完整的转置表见下文。

## 图标
源类型表的 `Icon` 行若写为 `None`，该来源下的 Buff 不具有图标；表格空白表示资料未填写，不等同于 `None`。

2026-11-30 轮次结束附魔测试中，敌方已获得 `bsrc_quest_failure` 来源的固定治疗量 Buff，Buff 栏未显示它的图标，即使定义中有 `has_description: true`。测试需要在 Buff 栏观察标记时，可选用 `bsrc_skill` 等可见来源。仅凭 Buff 栏没有图标，无法判断 `bsrc_quest_failure` 来源的 Buff 是否施加成功。

## 隐藏图标、施加跳字和抵抗提示是三件事

| 想省掉什么 | 在哪里处理 | 不会代替什么 |
|---|---|---|
| 普通 Buff 的自动描述 | Buff 的 `has_description: false` | 不能移除来源图标。能合并时还会受先施加者影响。 |
| 成功施加的增益、减益跳字 | Buff 的 `suppress_apply_poptext: true` | 失败时的抵抗提示仍在。 |
| 这条 Effect 的抵抗提示 | `.suppress_resist_popup true` | 不改施加率或抗性。可以与上一项配合。 |
| 普通增减益的图标及施加时的弹字、音效 | 使用合适的无图标来源 | 换来源也换清理条件，不能当成只改演出。 |
| 整个单位收到某类提示时的演出 | Art 的 `display_modifier: .disabled_popup_text_types` | 不区分是谁施加，连正常技能的同类提示也会一起隐藏。 |

比如 size-0 没有可见模型却有施加音效，可以按实际类型屏蔽 Pop。原版尸体 Art 有屏蔽 `resist` 的例子。如果只是隐藏一条辅助机制，优先改对应 Buff 和 Effect，不必改所有单位的 Art。

**DOT 要分施加和实际结算。** 第 243 条 P4450–4464：改成无图标源不能抹掉 DOT 自己的图标。原测 Effect 型 DOT 施加照常；Buff 型 DOT 施加时可没有音效，仍有弹字和动画。Art 禁用对应 Pop 能拦施加提示，这几种做法都没消掉 DOT 实际结算时的音效。

原表推荐 `bsrc_notspecified` 的理由是认为真驱散不会用它。知识库编写者 2026-11-02 已补充其他 Mod 确实用它做瞬间真驱散。长期状态优先看下文的 `bsrc_quest_failure` 或 `bsrc_vampire`；依赖特定清理时点的方案不要只为静音换源。两项专用跳字开关见新版说明 B039–B042、整合版 `Buff Attributes!B44`。

## 可见 Buff 的正负图标与 force_positive 合并显示

普通可见来源把增益和减益分在两种图标里。先按具体 `stat_type` 及其副类型判断哪一项算增益，不能只看 `amount` 正负（知识库编写者，2026-09-20）。

- 在可见来源、没有特殊处理的情况下，暴击 Buff A 为 +15%，同类 Buff B 为 -5%：增益图标显示 +15% 暴击，减益图标显示 -5% 暴击。
- 给 B 写 `"force_positive": true` 后，即使 B 本应显示为减益，也会进入增益图标，并与同类增益数值合并显示。该例只在增益图标显示 +10% 暴击，不再出现由 B 产生的减益图标；场上其他减益是否有图标不在此例结论内。
- `force_positive` 不把 B 的 -5% 改成 +5%。显示合并也不证明两个 Buff 实例、Rule、来源、持续时间或清除条件被合并，不能据此推断驱散行为。同一图标下能否合成一条文字，还要比较副类型、Rule 和计时类型，见下文。

### 默认分类和来源例外

普通可见来源、未强制正负时，以下三项按无夜的实测分类表查（存档 ID 41、71、72）：

| `stat_type` | 正值 | 负值 | 零值 |
|---|---|---|---|
| `tag_blocked` | 增益 | 减益 | 减益 |
| `torch_decrease_percent` | 增益 | 减益 | 减益 |
| `torch_increase_percent` | 减益 | 增益 | 增益 |

- `tag_blocked` 大于 0 才阻止 Effect 型标记；零值不阻止，Buff 型标记不受它限制。`tag_block` 是 Pop 类型，不是 Buff 主类。

- 实测表与旧说明对照：2026-09-20 的口述将 `tag_blocked` 的零值记为增益，两种亮度修正一律记为减益。知识库编写者 2026-12-15 指明优先查已测表，四处差异均有表值，默认分类采用上表。若要核实旧口述的图标表现，需另对照来源和强制正负设置，不能由图标推算数值效果。
- “余生不回”来源 `bsrc_never_again` 下的同类 Buff 会自动合并正负数值；不要对该来源照搬普通可见来源的正负分开显示预期。此结论不等于任意不同类型 Buff 都能合并，也未指定其专属图标的完整表现。
- 无图标来源与可见来源分开判断；不能把 `force_positive` 当作让无图标来源生成图标的开关。

字段定义见 [Buff schema](../Buff/buff_schema.md)，长期 Buff 是否使用无图标源仍按本页对应小节处理。

## 同类动态 Buff 谁先施加，谁决定合并行是否显示

这里比较**副本中同一英雄或怪物 Buff 栏里的普通动态增减益**，不是饰品或怪癖定义里的静态 Buff，也不是技能面板。先判断两项本来能否合成一行，再看谁的 `has_description` 生效。

1. **先看两项是否进入同一组可见图标。** 增益和减益通常分开；`force_positive` 与 `bsrc_never_again` 的例外见上节。无图标来源没有这个栏内详情。不能把“来源 ID 相同”当成必需条件：`bsrc_crit` 与 `bsrc_skill` 可以合并，由暴击图标覆盖普通技能源图标；`bsrc_town_event` 与 `bsrc_skill` 不会合并。其他特殊源按各自规则，不根据图形相似就推定可合并。
2. **再比较属性、条件和计时方式。** 原表的同源对照要求 `stat_type`、`stat_sub_type`、`duration_type`、`rule_type`、`is_false_rule`、`rule_data.float` 和 `rule_data.string` 一致。区别在 `amount` 或剩余时长，并不一定分行。比较的是计时类型，不是必须都剩 2 回合。相同 ID、相同类型但时长不同的样本，合计数值并显示较长时长，实际仍是多份实例（专题 100，F120、F122、F123）。

| 两项原本可合并，A 显示、B 隐藏 | 两项共存时 | 最先施加的一项消失后 |
|---|---|---|
| 先 A，后 B | 合并行可见，B 也计入显示 | 只剩 B，恢复隐藏 |
| 先 B，后 A | 合并行隐藏，A 也看不见 | 只剩 A，恢复显示 |

**要让辅助 Buff 不干扰正常描述**，可以把该 Rule 不参与判定的 `float` 或 `string` 换成与正常项不同的值，主动拆开两行。只改确实不用的参数；例如 `monster_type_count_min` 的数量和种族都参与判定，不能拿这两个参数当标签。分行不是驱散，不会替你清理 Buff。自定义文本和附魔另看[专题 16](16-loc与loc2本地化覆盖优先级.md#副本-buff-栏详情的自定义文本合并与附魔边界)。

依据：第 245 条 P4494–4531 的对调施加顺序实验；其中 P4530 不同源一律不合并的说法有上述暴击源反例。来源和自定义文本边界见九封的测试与知识库编写者更正。

## 长期 Buff 的无图标源选择

知识库编写者补充：如果 Buff 预计长期存在，或不会在施加后很快被清除，施加时应优先把它放入无图标 Buff 源，避免长期 Buff 图标造成不需要的界面/演出问题。当前推荐优先使用：

```text
bsrc_quest_failure
bsrc_vampire
```

这两个来源在源表中明确为 `Icon: None`，且知识库编写者认为它们比其他无图标来源更适合作为长期 Buff 的来源。其他 `Icon: None` 来源可能带有不合适的默认清除、语义或专属流程，不应因为“无图标”三个字就随意替换；必须逐源核对其用途和生命周期。

这条建议只针对需要长期保留的 Buff。瞬时 Buff、立即清理的逻辑门 Buff 和明确需要图标/专属来源语义的 Buff，仍按各自调用链选择来源。无图标源不能替代 `duration_type`、清理 Effect 或 Rule 生命周期设计。

## `.steal_buff_source_type`
`.steal_buff_source_type <source>` 会偷取目标身上属于指定来源的全部 Buff。

- 一般情况下，匹配 Buff 从目标转移给 Effect 发起者。
- 目标就是 Effect 发起者自身时，匹配 Buff 会直接消失，称为**真驱散**。
- 若由 size0 等特殊单位发起偷取，并在完成后自灭，最终效果也等同于真驱散。

该字段按来源批量处理，不是只处理某个 Buff ID。

## 清理标记：按 ID 驱散还是按主类型偷取

例如用 `heal_crit_chance_multiply` 做标记，`.steal_buff_stat_type heal_crit_chance_multiply` 也可能转走其他来源的同类 Buff。这个名称是已知的 `stat_type`；静态检查接受它并不表示对每种属性都做过偷取实测。见[字段页](../Effect/keyword/Effect.steal_buff_stat_type.md)。

如果只想清掉自己的标记，给**标记持有者**施加一个清理 Buff。例如清理 Buff 的 ID 是 `my_clear`，用 `"rule_type": "always"` 和 `"clear_buffs_on_rule_active": ["my_mark", "my_clear"]` 清掉标记和清理 Buff 自身。这里是 Buff 字段片段，不是直接写在 Effect 上的参数。详见[专题 25](25-瞬时效果、正负相抵与二段驱散.md)。

严格控制 Mod 组合并确认没有其他同类 Buff 时，可以保留按类型偷取。按 ID 清理只解决误删，不改变 [`has_buff` 的检测方式](../Buff/rule_type/has_buff.md)。

### 用 `has_buff` 读标记：持有者、合计值与刷新

[高度可信] Win64 Build 28385：对于无副类型的主类，`has_buff` 读取持有者该属性的当前合计值，未取反时严格大于 0 才成立。其他来源的正值可让条件误成立，负值也可把标记抵消。以 [`remove_negative_quirk_chance`](../Buff/stat_type/remove_negative_quirk_chance.md) 为例，英雄可用正值做标记，怪物不累加，不能照搬。即使排除了同类干扰，仍要检查已有 Rule 在读取前是否刷新。

### 实例：直伤前标记与死亡附魔

案例中的怪物预先持有一个条件 Buff，用取反的 `has_buff` 检测 `heal_crit_chance_multiply`。攻击命中后，`.apply_with_result true` 在直伤前向怪物施加标记（`amount: 0.0001`）。怪物死亡时，该条件决定死亡附魔 `was_killed_additional_effect_ids` 能否调用随机特效。清理用 `.steal_buff_stat_type heal_crit_chance_multiply`，按主类型而非标记 ID 处理。

外部来源作者 NeMeSiS 实测这条路径未见延迟，本体、官方 DLC 及其自用 Mod 组合也未见同类冲突。该环境下无需改写，若以后实际冲突可再做兼容补丁。**这是特定时序与组合的结果**，不代表所有 `has_buff` 都会即时刷新，也不排除其他 Mod 的同类 Buff 干扰检测或被误偷。作者测试的游戏 Build 未核实。

## `.clear_debuff`：假驱散
`.clear_debuff 1` 会清除目标身上同时满足以下条件的 Buff：

- Buff 被游戏归类为减益。
- Buff 的 `is_clear_debuff_valid` 为 `true`。

即使增益 Buff 将 `is_clear_debuff_valid` 写为 `true`，也不会被 `.clear_debuff` 清除。因此社区将 `.clear_debuff` 称为**假驱散**：它受 Buff 的增益/减益分类及 `is_clear_debuff_valid` 限制，不能任意移除 Buff。

真驱散与假驱散的区别：

- `.clear_debuff`：按减益分类和 `is_clear_debuff_valid` 清除。
- 对自身使用 `.steal_buff_source_type`：按 Buff 源移除该来源下的全部 Buff，属于真驱散。

## 驱散溢出与 ID 定向驱散
- 旧式偷取／真驱散一次处理的 Buff 数量大于 `1024` 时必定崩溃；实际起崩点不确定。`1000` 是安全极限参考，大于 `1000` 有较高崩溃概率，小于 `1000` 也不保证不崩溃，只是概率更低；不得把该参考理解为安全保证。恰好 `1000` 或 `1024` 的必现性未单独确认。
- 这项数量边界由知识库编写者于2026-11-03补充确认。迂回表第34条 P902–P906/X1055–X1059 中的963未崩溃、1005已崩溃，只是该组测试观察，不能据此推出统一的精确阈值。该问题亦称“驱散溢出”或“偷取溢出”；按来源调用时，检查单个目标、指定来源下匹配的 Buff 数量。原表中“先集中多个目标的 Buff，再对自身进行真驱散”的流程会集中数量，不代表所有真驱散都采用该流程。
- `clear_buffs_on_rule_active` 是按 Buff ID 列表清除的 **ID 定向驱散**，与按来源或类型批量偷取不同。
- ID 定向驱散只检查并清除**清理 Buff 持有者自身**身上 ID 与列表项相同的 Buff；不会清除场上其他英雄、怪物或特殊单位身上的 Buff。
- 所有 Effect 简写形式生成的 Buff ID 都是空字符串 `""`。若列表中包含 `""`，会清除持有者身上全部简写 Buff，而不是只清除某一种简写效果，因此通常不建议这样写。
- 已有测试在其数组中填写 `16385` 个 Buff ID，所有对应 Buff 均成功移除，游戏仅轻微卡顿，没有发生驱散溢出。
- `16385` 是测过的列表长度，不是上限。常规设计仍应只列需要清除的 ID。
- ID 定向驱散的即时检测、链式清除、自清除及二段驱散用法见：[瞬时效果、正负相抵与二段驱散](25-瞬时效果、正负相抵与二段驱散.md)。

## 瞬间真驱散
瞬间真驱散是实现临时 Buff 的一种旧式方案：先施加临时 Buff，再执行依赖它的 Effect，最后对该来源使用 `.steal_buff_source_type`。它没有 Buff 残留，但仍受驱散溢出和来源误伤风险影响。

迂回表第 1 条 P349/X357 记录国内代码作者常将以下两个来源留给瞬间真驱散，以减少批量偷取对正常 Buff 的干扰：

```text
bsrc_last_hero
bsrc_flashback_start
```

知识库编写者于 2026-11-02 更正原表 P350/X358 的用源经验：国外作者较常用 `bsrc_notspecified`、`bsrc_flashback_start`、`bsrc_last_hero` 做瞬间真驱散；国内较少使用 `bsrc_notspecified`，更常用后两者。`bsrc_battle_modifier` 也可用于瞬间真驱散，但不算常见，不能沿用原表把它与 `bsrc_notspecified` 一并列为 Sasiji 常用来源的概括。这些是作者实践范围的说明，不是引擎强制的源选择规则。

非必要不应将 `bsrc_notspecified`、`bsrc_flashback_start`、`bsrc_last_hero` 用作持久 Buff 来源。`bsrc_battle_modifier` 在下方 Sasiji 来源表中标为 Any Update 清除，因此不适合作为持久 Buff 来源。`bsrc_flashback_start` 又称“蛇梦开始源”。

知识库编写者于 2026-11-02 补充确认：真光环源 `bsrc_battle_modifier` 必须有图标，不得当作无图标来源。来源表的 Icon 栏为空只表示该表未填写此项；真光环独立的增益／减益图标与普通来源图标不共用，仍按真光环的图标机制处理。

上述来源经验仅供理解旧式迂回。对于支持 `clear_buffs_on_rule_active` 的版本，优先用该字段按 Buff ID 定向驱散瞬时 Buff；较旧版本若不支持该字段，应明确说明兼容边界，不能把旧的按来源真驱散方案默认当作现行建议。流程、时序前提和 ID 定向方案见：[瞬时效果、正负相抵与二段驱散](25-瞬时效果、正负相抵与二段驱散.md)。

## 多个怪物的真光环：效果并存，图标共用

怪物 `battle_modifier:` 的 `.living_other_enemy_buffs` 给其他怪物提供 Buff，`.living_hero_buff_instance_ids` 给英雄提供 Buff。多个真光环同时存在时，**效果和描述都保留，图标最多只有一组**，即增益、减益各一个。不同发起者提供不同贴图时，原测显示站位最靠后的真光环怪物的贴图；前排怪物的图标没显示，不表示其 Buff 被覆盖。第 201 条 P2999–3009 的阿洛测试没有证明引擎一定按站位逐一刷新，也没有验证所有相同 ID 的数值如何叠加。

图标放在怪物大类的 `ui/` 下。原版 `monsters/skeleton_bearer/ui/skeleton_bearer.tray_battle_modifier_buff.png` 是增益图标；`monsters/virago_shroom/ui/virago_shroom.tray_battle_modifier_debuff.png` 是减益图标。另有 `skill_overlay_battle_modifier.png`，不要把它当作 Buff 栏图标。见整合版 `Battle Modifiers!B14:D15` 与原版字段、资源对照。

这是一组独立的真光环图标。普通 Buff 栏的文本折叠、来源混合以及只借 `bsrc_battle_modifier` 做短暂动画，是不同问题。

## 真光环源的短暂 buffFX 播放窗口
迂回表第86条 P1389–P1393/X1670–X1678 记录一种动画用途：由其他单位触发时，在具有相应动画资源的指定英雄上施加 `bsrc_battle_modifier` 来源的 Buff，借下一次 `Update` 前的短暂窗口播放 buffFX，随后由该来源的自动清除结束其存在。原表以队友触发饰品、在指定英雄本人播放动画为例。这里只保留该用途，具体 Mod 实现未核对。

此处仅使用来源的性质，不是怪物 `battle_modifier` 中 `.living_hero_buff_instance_ids`、`.living_other_enemy_buffs` 的真光环机制。清除按统一的 `Update` 机制处理，不固定为当前施法者回合结束，也不依赖被播放动画英雄的自身回合。窗口不保证动画完整播放、任意次数重播或无副作用；不用于依赖精确存续时间的功能迂回。真光环源需要且必有图标的已确认边界仍适用，不称无图标方案。这里的动画生命周期用途不撤销瞬时功能 Buff 优先按 ID 定向驱散的要求。知识库编写者于2026-11-04确认用途及以上边界。

## Sasiji 的 Buff 源类型表（转置版）
以下内容将术语表工作簿中的横向表转置为“一行一个源”，供 Agent 直接检索。`—` 表示原表该单元格为空；原表明确写出的 `None` 保留为 `None`。

**读存档查来源，看下表的 `ID Number` 列，不看术语表行号。** `source` 与 [`rule` 条件编号](93-Buff%20rule存档内ID与rule_type对照.md)、[`stat_type` 属性编号](../Buff/stat_type_amount_classification.md) 是三套编号。例如 `source: 8` 是 `bsrc_campingskill`，`26` 是 `bsrc_district`。专题 49 同一轮扎营前、首次扎营后、再次扎营后，前者分别为 0、258、272 条，后者每份都是 251 条；专题 93 的打标片段另有 5 条建筑 Buff 为 26。存档 Build 未核实。34 个来源编号以 Sasiji 原表为据，未逐项做运行测试。

**来源编号与清除行为分开看。** 表中 `bsrc_torchsettings`（27）和 `bsrc_quest_modifier`（32）分别表示火把和任务修正，不能凭任务同时写了两组配置就认定它们共用清除条件。表里的历史触发说明若与新版明确更正不一致，以相应版本的更正为准。

**原表中的 Update 不能直接当成清除时刻表。** `bsrc_instantSkill` 一栏（D13）举了任意单位回合交界和镜头缩放等例子。进攻技能预览和实际施放是两次施加；第二次究竟在谁的回合清除，第 301 条与第 309 条写法不同。不要据 D13 断定下一名单位一行动就清空，也不要和真光环的 `Any Update` 混用。见[专题 35：即时 Buff 的清除](35-Effect条件简写与目标最小化.md#双-false-能否关掉即时-buff施放后何时清除)。

### 基础属性
| ID Number | 源 ID | 中文名称/释义 | Icon | 游戏内默认来源 | Safe to use |
|---:|---|---|---|---|---|
| 0 | `bsrc_notspecified` | （红钩原版未使用） | None | ? | Yes |
| 1 | `bsrc_skill` | 技能 | — | Default for Skills | — |
| 2 | `bsrc_instantSkill` | skill_instant专属 | None | No Default Sources, .skill_instant Cause buff source | — |
| 3 | `bsrc_affliction` | 折磨 | None | Afflictions | Yes |
| 4 | `bsrc_virtue` | 美德 | None | Vitrue | Yes |
| 5 | `bsrc_quirk` | 怪癖 | None | Quirks | — |
| 6 | `bsrc_trinket` | 饰品 | None | Trinkets | — |
| 7 | `bsrc_trinket_set` | 饰品套装效果 | None | Trinket Sets | — |
| 8 | `bsrc_campingskill` | 扎营 | — | Camp buffs | — |
| 9 | `bsrc_deathsdoor` | 死门 | None | Deathdoor | Yes |
| 10 | `bsrc_town` | 城镇活动 | — | Happens in stress  healing facilities | — |
| 11 | `bsrc_curio` | 奇物 | — | Curios | Yes |
| 12 | `bsrc_stun` | 眩晕 | — | After Stun | Yes |
| 13 | `bsrc_guard` | 守护 | None | Default source of .guard effect | Yes |
| 14 | `bsrc_riposte` | 反击 | — | No Default Sources, .riposte Cause buff source | Yes |
| 15 | `bsrc_item` | 物品 | — | No Default Sources, .item Cause buff source | Yes |
| 16 | `bsrc_disease` | 疾病 | None | Diseases | — |
| 17 | `bsrc_companion` | 同伴（投锚手给船长加buff） | — | Crew fight, Anchored gives it to captain | Yes |
| 18 | `bsrc_deathsdoor_recovery` | 重创（死门恢复） | — | Deathdoor Recover | Yes |
| 19 | `bsrc_deathsdoor_recovery_heart_attack` | 心衰恢复 | — | Heartattack | Yes |
| 20 | `bsrc_quest_failure` | 任务失败 | None | Quest Fail Parameter | Yes |
| 21 | `bsrc_completed_darkest_dungeon_quest_party_hero` | DD本成功完成任务“老兵”入队给队友的经验值增益 | None | Hero that was in DD gives Aura of exp | Yes |
| 22 | `bsrc_town_event` | 城镇事件 | — | Town Event | — |
| 23 | `bsrc_vampire` | 血裔 | None | ? | Yes |
| 24 | `bsrc_never_again` | DD本的“余生不回”规则 | — | Going again to Darkest Dungeon | Yes |
| 25 | `bsrc_battle_modifier` | 怪物侧的真光环 | — | Aura like Virago Shroom | — |
| 26 | `bsrc_district` | 区域建筑 | None | Districts | — |
| 27 | `bsrc_torchsettings` | 火把 | None | torch | — |
| 28 | `bsrc_flashback_start` | 破盾闪回（蛇梦）开始 | None | No Default Sources, forced source for couple effects | — |
| 29 | `bsrc_flashback_result` | 破盾闪回（蛇梦）结束 | — | Buff After Flashback, also in camp after beating them | — |
| 30 | `bsrc_crit` | 暴击 | — | No Default Sources, forced source for couple effects | Yes |
| 31 | `bsrc_trinket_additional_effect` | 饰品触发的effect | — | Effects from trinkets | — |
| 32 | `bsrc_quest_modifier` | 任务修正 | None | ? | — |
| 33 | `bsrc_last_hero` | 最后存活英雄（马戏团DLC） | None | Butcher Circus | Yes |
| 34 | `combat_end` | （红钩原版未使用，注意这是buff源类型，不是“一场战斗”的那个持续时间类型，勿混淆） | — | Not used by anything, base source of invalid sources | Yes |

### 自动清除时机
| 源 ID | Clear Debuff | Battle End | Camp | Quest End | Quitting Game | Death |
|---|---|---|---|---|---|---|
| `bsrc_notspecified` | No | No | Yes | Yes | Yes | No |
| `bsrc_skill` | Yes | No | Yes | Yes | No | No |
| `bsrc_instantSkill` | Not Valid | Not Valid | Not Valid | Not Valid | No | Not Valid |
| `bsrc_affliction` | No | No | Yes | No | Yes | No |
| `bsrc_virtue` | No | No | No | Yes | Yes | No |
| `bsrc_quirk` | No | No | No | No | Yes | No |
| `bsrc_trinket` | No | No | No | No | Yes | Yes |
| `bsrc_trinket_set` | No | No | No | No | Yes | Yes |
| `bsrc_campingskill` | Yes | No | Yes | Yes | No | No |
| `bsrc_deathsdoor` | No | No | No | Yes | Yes | No |
| `bsrc_town` | No | No | No | Yes | No | No |
| `bsrc_curio` | Yes | No | Yes | Yes | No | No |
| `bsrc_stun` | No | No | Yes | Yes | No | No |
| `bsrc_guard` | No | Yes | No | Yes | No | No |
| `bsrc_riposte` | No | Yes | No | Yes | No | No |
| `bsrc_item` | Yes | No | No | Yes | No | No |
| `bsrc_disease` | No | No | No | No | Yes | No |
| `bsrc_companion` | No | No | No | No | Yes | No |
| `bsrc_deathsdoor_recovery` | No | No | No | Yes | Yes | No |
| `bsrc_deathsdoor_recovery_heart_attack` | No | No | No | Yes | Yes | No |
| `bsrc_quest_failure` | No | No | No | Yes | No | No |
| `bsrc_completed_darkest_dungeon_quest_party_hero` | No | No | No | Yes | Yes | No |
| `bsrc_town_event` | No | No | No | No | No | No |
| `bsrc_vampire` | No | No | No | No | No | No |
| `bsrc_never_again` | No | No | No | Yes | Yes | No |
| `bsrc_battle_modifier` | No | Not Valid | Not Valid | Not Valid | Not Valid | Not Valid |
| `bsrc_district` | No | No | No | No | No | No |
| `bsrc_torchsettings` | No | Yes | No | Yes | Yes | No |
| `bsrc_flashback_start` | No | No | No | Yes | No | No |
| `bsrc_flashback_result` | No | No | No | Yes | No | No |
| `bsrc_crit` | Yes | No | Yes | Yes | No | No |
| `bsrc_trinket_additional_effect` | No | No | No | Yes | No | No |
| `bsrc_quest_modifier` | No | No | No | Yes | Yes | No |
| `bsrc_last_hero` | No | No | No | Yes | Yes | No |
| `combat_end` | No | No | No | No | Yes | No |

### 其他清除方式与机制
| 源 ID | Also Cleared By | Uniq Properties | 补充说明 |
|---|---|---|---|
| `bsrc_notspecified` | None | None | — |
| `bsrc_skill` | None | None | — |
| `bsrc_instantSkill` | on Updates 状态更新时（任意单位回合结束/开始、镜头缩放等）<br>交错按下技能而不实际施法时，也会自动移除前一个的该源类型 | None | — |
| `bsrc_affliction` | Base: 0 Stress If Afflicted （压力0时自动移除折磨） | ignore_stealth buff is shown on Affliction icon during affliction<br>无视潜行buff会在折磨图标上显示描述（原因出自农场折射） | — |
| `bsrc_virtue` | Base: 200 Stress if virtued（压力200时自动移除美德）<br>.clear_virtue 强制移除美德代码 | ignore_stealth buff is shown on Virtue icon during Vitrue<br>无视潜行buff会在美德图标上显示描述（原因出自农场折射） | — |
| `bsrc_quirk` | None | None | — |
| `bsrc_trinket` | None | None | — |
| `bsrc_trinket_set` | None | None | — |
| `bsrc_campingskill` | None | None | — |
| `bsrc_deathsdoor` | 英雄0血时显示的【红骷髅图标】脱离死门时清除此源的buff | Shown on Death Door Icon | — |
| `bsrc_town` | None | None | — |
| `bsrc_curio` | None | None | — |
| `bsrc_stun` | None | None | — |
| `bsrc_guard` | None | Infinite Duration | — |
| `bsrc_riposte` | .clear_riposte 1 | Buffs Affect Only Riposte<br>此源内的buff仅对反击有效 | — |
| `bsrc_item` | None | None | — |
| `bsrc_disease` | None | None | — |
| `bsrc_companion` | None | None | — |
| `bsrc_deathsdoor_recovery` | remove_deaths_door_recovery_buffs<br>注意：强制扣除生命上限到死门然后脱离死门时则不会自动移除 | Count as Recovery for Camp Skills <br>对于扎营代码而言，本源视为“移除重创”里的所谓重创 | 若进入死门前不具有心衰减益<br>离开死门时得到源为重创减益的重创减益buff |
| `bsrc_deathsdoor_recovery_heart_attack` | remove_deaths_door_recovery_buffs<br>注意：强制扣除生命上限到死门然后脱离死门时则不会自动移除 | Count as Recovery for Camp Skills<br>对于扎营代码而言，本源也视为“移除重创”里的所谓重创 | 若进入死门前具有心衰减益<br>离开死门时优先得到源类型为心衰减益的心衰减益debuff<br>而非死门恢复减益debuff |
| `bsrc_quest_failure` | None | None | — |
| `bsrc_completed_darkest_dungeon_quest_party_hero` | None | None | — |
| `bsrc_town_event` | None | Only Buffs have icon<br>知识库编写者于2026-10-12更正：amount <= 0 的 Buff 无法显示描述；amount > 0 时增益和减益均可显示描述。 | — |
| `bsrc_vampire` | None | None | — |
| `bsrc_never_again` | None | None | — |
| `bsrc_battle_modifier` | Any Update | buff and debuff icons Dont Stack with ones from other sources<br>真光环具有独立的一组增益和减益图标，且可由光环发起者怪物进行自定义 | — |
| `bsrc_district` | None | None | — |
| `bsrc_torchsettings` | None | None | — |
| `bsrc_flashback_start` | None | Makes Horror uncurable<br>此源以及扎营源引出的恐惧均不可被治愈（鸦片酊） | — |
| `bsrc_flashback_result` | None | None | — |
| `bsrc_crit` | None | None | — |
| `bsrc_trinket_additional_effect` | None | Buffs from Was-Hit triggers Always have this source<br>饰品受击特效引出buff永远为此源，另行声明无效 | — |
| `bsrc_quest_modifier` | None | None | — |
| `bsrc_last_hero` | None | None | — |
| `combat_end` | None | It doesnt show how much add/remove from stats in character sheet<br>此源引出的增减益即使对角色面板属性有影响，鼠标移到对应属性也不可见具体修正详情 | 非法（不实际存在）的源类型声明，将一律被纳入该源类型 |

## 扎营有自动清除例外的 Buff 类型

上表 `Camp` 是来源的通常清除规则，不保证该来源下所有属性都会消失。迂回表第 198 条 P2942–2949/X3905–3917（士季）记录：`quirk_tag_evolution_duration` 在暴击源 `bsrc_crit` 和扎营源下都不清，折扣 `upgrade_discount` 则正常清除。第 268 条 P4979–5022/X6486–6537 补充了技能禁用的例外，并以 `bsrc_campingskill` 测出下面 46 个再次扎营后仍保留的 `stat_type`。清单见 P4998–5019/X6512–6533；两组历史测试均未标构建号。不能把扎营源的整表结果直接套到其他源。

- `ambush_chance`
- `activity_side_effect_chance`
- `vampire_evolution_duration`
- `quirk_evolution_death_immune`
- `disable_combat_skill_attribute`、`hp_dot_bleed`、`hp_dot_poison`
- `hp_dot_heal`、`stress_dot`、`shuffle_dot`、`vampire`
- `torch_increase_percent`、`torch_decrease_percent`
- `stress_on_miss`
- `stress_from_idle_in_town`
- `shard_reward_percent`、`shard_consume_percent`
- `hp_dot_bleed_duration_received_percent`、`hp_dot_bleed_duration_percent`、`hp_dot_bleed_amount_received_percent`、`hp_dot_bleed_amount_percent`
- `hp_dot_poison_duration_received_percent`、`hp_dot_poison_duration_percent`、`hp_dot_poison_amount_received_percent`、`hp_dot_poison_amount_percent`
- `stress_dot_duration_received_percent`、`stress_dot_duration_percent`
- `stress_dot_amount_received_percent`、`stress_dot_amount_percent`
- `hp_heal_dot_duration_received_percent`、`hp_heal_dot_duration_percent`、`hp_heal_dot_amount_received_percent`、`hp_heal_dot_amount_percent`
- `shuffle_dot_duration_received_percent`、`shuffle_dot_duration_percent`
- `guard_duration_received_percent`、`guard_duration_percent`
- `cure_bleed_received_chance`、`cure_poison_received_chance`、`cure_bleed_chance`、`cure_poison_chance`
- `transfer_debuff_from_attacker_chance`、`transfer_buff_from_attacker_chance`
- `quirk_tag_evolution_duration`
- `buff_duration_percent`
- `riposte_duration_percent`

决定充能、冷却是否随扎营重置时，要把逻辑 Buff 和显示 Buff 配成相同的清除行为。用普通可清除 Buff 记录的充能若配进化文本，扎营会清掉数值却留下文字；改用同样会清除的折扣文本。反过来，`disable_combat_skill_attribute` 实现的禁用会保留，光让描述消失并不会重置冷却。第 268 条还提醒：强制指定为某源的 Buff 与该源的原生常驻效果不同。例如表中 `bsrc_affliction` 的清除性质不意味着扎营能清掉折磨固有 Buff。

另有一组可按实例复核的留存对照：在第二次扎营的样本中，14 个 `hp_dot_burn_amount_percent` 旧实例全部保留，其他 244 个旧实例均消失。两组都重新获得了一套与首次相同的新实例。见[三阶段存档对照](49-扎营技能文件、通用专属分类与图标.md#配置与存档对照的边界)。

### 存档编号与 DLC 新增类型的待验证关系

不能按编号或“是否出现在 DLC 文件中”决定能否跨扎营。迂回表第 268 条列出的 46 项散布在编号 `4–86`；`1–87` 还有 41 项没列出，未列出不等于有逐项清除记录。知识库编写者提出“随 DLC 首次新增的属性可能都保留”，按下列证据仍须区分**属性首次引入**和**某个 DLC 引用它**。

| 编号 | 本地游戏定义与扎营证据 |
|---|---|
| `31`、`38–39` | `31` 为 `vampire`，`38–39` 为 `quirk_evolution_death_immune`、`vampire_evolution_duration`，后两项可在猩红庭院 `crimson_court.buffs.json` 中核对。三项均列入第 268 条。可将 `31` 视为目前可辨认的血病相关批次线索。 |
| `41–42`、`44` | `tag_blocked`、`ignore_protection`、`guard_blocked` 均见破盾 DLC 的 `shared/buffs/shieldbreaker.buffs.json`，均未列入保留清单。在上面的存档对照中，`41` 的 96 个旧实例（`amount: 0`、`in_mode`、`combat_end: 2`）均消失，另有 96 个新实例。这里看实例，不以能否免疫标记判定。未见 `42`、`44` 的同条件对照，三者的首发版本也未确定。 |
| `46–48` | 农庄 DLC 的 `shared/buffs/com.buffs.json` 直接使用 `damage_reflect_percent`（`46`）、`shard_reward_percent`（`47`）和 `shard_consume_percent`（`48`）。`47–48` 有历史保留记录，`46` 未列入清单，首发归属与直接清除结果待核对。 |
| `88–94` | 当前编号表里的连续燃烧相关区段。`89`（`hp_dot_burn_amount_percent`）已有再次扎营留存实例。`88`、`90–94` 未见同条件测试记录。 |

Fire's Edge Modding Features 新文档中另有七个尚未核定数字 ID 的属性：`crit_dmg_add`、`crit_dmg_multiply`、`disable_combat_skill`、`effect_chance`、`heal_crit_chance_add`、`heal_crit_chance_multiply`、`hp_heal_amount_received`。其中 `heal_crit_chance_add` 和 `heal_crit_chance_multiply` 在 2026-11-05 更新加入，可修正施术者的治疗暴击率，见[专题 27](27-治疗源与真吸血.md)。其余字段的版本依据分项见[专题 96](96-新版Modding更新Buff技能地牢饰品怪癖.md)。是否属于付费 DLC 与扎营保留行为分别待核对。现有资料可以定位 `88` 为燃烧相关编号区段的起点，DLC 新增类型尚无统一编号分界。

对照依据：[存档 Buff 类型编号表](../Buff/stat_type_amount_classification.md)、第 198、268 条与三份存档的对应关系、上述本地游戏定义，以。

## 用 `in_camp` 定向驱散模拟扎营清除

对于扎营时不会自动清除的特殊 Buff，可在同一持有者身上挂一个清理 Buff。清理 Buff 用 `rule_type: in_camp` 和 `remove_if_not_active: false`，以便在非扎营期间留存。它的 `clear_buffs_on_rule_active` 列出目标 Buff 的专用 ID 和清理 Buff 自身的 ID。扎营 Rule 成立时，列表会先处理清除目标，再移除清理 Buff 自身。目标 Buff 应使用有专用 ID 的完整定义，空 ID 会匹配该持有者身上的全部简写 Buff。清理 Buff 的源和持续时间须允许它留到需要清理的扎营节点。见[扎营 Rule](../Buff/rule_type/in_camp.md)和[定向驱散及自清除](25-瞬时效果、正负相抵与二段驱散.md#clear_buffs_on_rule_active-的关键性质)。

- **目标 Buff 在扎营内获得**时，先同步挂一个能在战斗中触发的一次性附魔，可选战斗开始、轮次结束、个人回合开始或个人回合结束。选定节点发生时，附魔给目标 Buff 的持有者施加上述清理 Buff，成功挂上后再定向驱散承载这次附魔的 Buff。如果直接在当前扎营挂清理 Buff，`in_camp` 当时可能已经成立，目标 Buff 会立刻被清掉。如果下次扎营前未经过选定节点，例如连续扎营且中途没有战斗，清理 Buff 尚未挂上，下次扎营就会漏清。
- **目标 Buff 仅在扎营外获得**时，在每条施加路径上直接给同一持有者挂清理 Buff，例如战斗或奇物施加时一并挂上。只要清理 Buff 成功施加并存续到下次扎营，`in_camp` 成立时就会清除目标和自身。这条路径在下一次扎营前无需经过战斗节点，可覆盖连续扎营的情形。

方案由知识库编写者于 2026-11-27 提出。上述顺序依据已有 Rule 和定向驱散机制推导，整套组合、进入扎营时的实际生效节点，以及夜袭等特殊衔接仍待实机核对。

## `bsrc_town_event` 的 Buff 描述显示边界

知识库编写者于 2026-10-12 更正：`bsrc_town_event` 并非不能显示减益描述。实际边界按 Buff 的 `amount` 判断：`amount <= 0` 时该来源的 Buff 无法显示描述；`amount > 0` 时，无论该 Buff 按默认分类属于增益还是减益，都可以显示描述。不要把“无法显示非正 amount 的描述”简化为“无法显示减益”。

此规则描述的是 Buff 描述显示，不代表图标分类或实际增益/减益效果由来源决定；仍需分别按 Buff 的 stat_type、amount 与来源规则判断。

## `.clearvirtue` 与美德源
- 转置表沿用原注 `.clear_virtue`，可用的 Effect 字段实际是 `.clearvirtue 1`（整合版 `Effects!A217:C217`）。[清除后的压力判定](21-美德与压力机制.md#clearvirtue)不等于已经证明能驱散美德源下所有 Buff。
- 在该关系确认前，不要用 `.clearvirtue` 推断或替代 `.steal_buff_source_type` 的来源清除逻辑。

## 解除守护与守护源 Buff `bsrc_guard`

**解除守护关系不等于按来源驱散。** 仅写 `.buff_source_type bsrc_guard` 不能让独立 Buff 随之消失。知识库编写者实测（Win64 Build 28385，2026-12-20）：

| 守护方向 | 老兵对自己使用的字段 | 老兵的独立 Buff |
|---|---|---|
| G2：队友守护老兵（反向守护） | `.clearguarded 1` 解除被守护 | 最大生命值 +9999 仍保留 |
| G3：老兵守护队友（正向守护） | `.clearguarding 1` 解除自己提供的守护 | 最大生命值 +9999 仍保留 |

两组均先建立关系，再用 `.queue false` 给老兵独立施加 `bsrc_guard` 来源的 `combat_stat_add / max_hp` Buff（`always`，`combat_end`）。平 A 用 `.skill_instant true` 在本次行动结束前解除关系。

守护自然到期、守护者死亡、其他驱散方式和其他 `stat_type` 的特殊行为均未测。见 `guard_tests_20261220` G2、G3。

## 使用边界
- 使用前必须确认同一来源下是否还有其他不应被清除的 Buff。
- 社区资料不建议对 `bsrc_district` 或 `bsrc_skill` 使用真驱散。
- 真驱散用于实现迂回，不用来给角色加强度。不要借它解除其他 Mod 设计为不可驱散的增减益。迂回表第 1 条 P352/X362 警告，这样做可能破坏设计、引发崩溃或留下不可逆的存档变动。知识库编写者于 2026-11-02 确认这项设计约束。
