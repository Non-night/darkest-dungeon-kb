# Effect 条件简写与目标最小化

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 条件简写不是普通目标条件
`.keyStatus`、`.skill_instant true`、`.monsterType` 都会引出临时简写 Buff。它们不是把任意 Effect 变成“若目标满足条件则正常施加”的通用开关。

- `.keyStatus` 属于 `.combat_stat_buff` 系列的条件简写，按本次攻击目标状态启用简写战斗属性 Buff，常见目标是 `performer`。
- `.monsterType` 与 `.keyStatus` 类似，也属于 `.combat_stat_buff` 系列的条件简写；它按本次攻击目标的怪物 type 启用简写战斗属性 Buff。
- `.skill_instant true` 使相关 Buff 在技能选择阶段提前施加，并在 Effect 实际引用时再次施加。
- 当同一条 Effect 使用 `.buff_ids` 引出外部 Buff 时，`.keyStatus` 与 `.monsterType` 会被按等同于 `.skill_instant true` 的机制处理；引用外部 Buff 定义不能绕开 instant-skill 的施加和清除规则。

此处 `Update` 与模型、真光环等章节所称 Update 为同一机制，见 [Update 的统一含义](01-effect执行模型.md#update-的统一含义)；这里没有单独的“Buff Update”。

三者默认使用 `bsrc_instantSkill`。改选另一个技能会清除前一次选中的即时 Buff；真正施放后的残留时间另看下文。

## 两次施加与 `.buff_ids` 等同处理
**两次施加是指点击阶段和实际施放阶段，不是点击一次就必然叠两层。** `.skill_instant true` 与 `.keyStatus` 引出的 Buff 都有这两个窗口。`.monsterType` 与 `.buff_ids` 同用时，引出的 Buff 也按同样的两次施加和 `bsrc_instantSkill` 清除规则处理。下面的先后以进攻技能、默认来源为准：

1. **点击技能**：Buff 立即生效，覆盖攻击者的第一次直伤计算。该步结束后第一次施加消散，早于 AWR。AWR 可以早于伤害实际落到受击者身上，仍晚于攻击者的这次计算。见[专题 04](04-queue与AWR.md)。
2. **实际施放**：Effect 到自己的执行位置才再次施加，不固定在 AWR。要修饰另一个 Effect，须先于它执行。先比较 AWR、普通 `queue false`、`queue true`，同层还要看技能本体、Trigger、附魔和各自列表中的顺序。第二次施加可能在技能结束后仍存在。具体清除时点见下文的两组记录。

第 179 条 P2671 的例子：进攻技能流血 3 点、持续 3 回合，`skill_instant` 把流血量提高 100%。同层先加成再流血是每回合 6 点，反过来只有 3 点。P2673 的友方技能没有测到同样的顺序限制；友方技能也没有独立 AWR，不直接套用这张进攻时序表。

第 301 条 P5942–5977 的对照把第一次消散从旧说的镜头缩放期间精确到攻击者的首次伤害计算结束。例如要修饰 AWR 中的自我流血，修饰项也要放到 AWR 且排在流血前。若它在 AWR 层排在流血后，流血不受益，但普通 `queue false` 的腐蚀仍可受益，即使腐蚀在文件里写得更靠前。第 2-1、2-2 组的文字条件相同、结果不同；这里依据的是 2-3 至 2-5 的差分和原表总结。

只点击不施放，以及高于 100% 的 `.chance` 造成的首次点击重复，另见[专题 76](76-无动画友方技能与skill-instant限制.md#首次点击可能重复施加)。

## 有无条件字段：直伤和反击各吃几层

- **先比较有无 `.keyStatus`。** 第 279 条 P5181–5190 的例子给 `performer` 写 `.combat_stat_buff 1`、`.duration 7`，伤害上下限各加 500%。带 `.keyStatus "tagged"` 且目标被标记时，增伤已经影响本次直伤，不留下通常可见的 7 回合增益。去掉这个条件字段，原例变回普通施加，持续时间有效，但不再改这次直伤。它不只是 `actorStatus` Rule 的另一种拼法。
- **看不见图标不等于存档没有 Buff。** 第 281 条 P5202–5207 中，`.keyStatus` 和 `.monsterType` 两种写法都能修饰直伤，均读到来源编号 2（`bsrc_instantSkill`）。两者把 `.chance` 写到 100% 以上还有无动画切换的用例，并可直接引用 `.buff_ids`。这不是普通概率加成，见[专题 76](76-无动画友方技能与skill-instant限制.md)。
- **反击直伤可用这两条路径修饰**：第 280 条 P5193–5199 测的是 `.keyStatus` 的简写战斗属性，以及 `.skill_instant true` 引用的 Buff。后者在持有者下次行动前多次反击，存档里见到两组，四次反击也只见两组；每次反击直伤却都只吃一层。两组是原样本的观察值，不是全局叠层上限。

这里讨论的是即时 Buff，不是将反击本体的普通 Effect 写成 AWR。后者仍不能提前施加易伤来修改本次反击，见[专题 04](04-queue与AWR.md#反击中的-awr-和两层-queue)。

## 双 false 能否关掉即时 Buff，施放后何时清除

**不能用 `.on_hit false .on_miss false` 关闭常规 `.skill_instant true` 通过 `.buff_ids` 施加的 Buff。** YuriRoseHime 在第 309 条 P6041–6043 的对照中仍得到了增减益。结论限于这个即时 Buff 入口，不把同条的其他字段、普通 Effect 或概率高于 100% 的特殊用途都改判为双 true。

**默认来源下，第二次施加的 Buff 可能残留很久。** 知识库编写者回忆，技能选中记忆未被打断时，残留可以持续相当长一段时间；不能据此指定固定的清除回合。两组记录分别是：

| 依据 | 原记录的时点 |
|---|---|
| 第 301 条 P5975，进攻技能的两次施加；整合版 `Effects!D175` 与 `Sasiji的buff源类型表!D13` | 第 301 条指下一个任意单位回合开始。工作簿用 Update 概括，并举回合交界、镜头等例子。 |
| 第 309 条 P6042，常规 `.buff_ids`；第 280 条 P5196–5199 的多次反击 | 第 309 条明确指持有者自己的下次回合开始。反击对照也见过持有者下次行动前存档仍有多组。 |

第 301 条的直伤、AWR 与后续施加对照可以确定两次施加和第一次清除的位置；P5975 是对第二次清除的总结，并未给出跨过他人回合的逐步记录。第 280 条中四次反击也只见两组，直伤自始至终只吃一层。**不能用存档里还剩几组直接推出当前直伤享受几层**，也不能用反击替主动攻击裁定这个分歧。

**要让当前行动者在本次行动结束时清掉自施的即时 Buff**，显式写 `.duration 1 .buff_duration_type after_turn` 或 `.duration 1 .buff_duration_type round`。正常结算且时长未被修改时，两种写法都会在本次个人回合结束时移除，不是等整轮结束的 `after_round`。第 309 条 P6043 给出前一种写法，知识库编写者 2026-12-15 确认两种都可用。要隔离同一回合内的后续效果，见[专题 25](25-瞬时效果、正负相抵与二段驱散.md)。

## 自定义文本中的 `skill_instant` 用法

知识库编写者补充：在制作自定义文本时，很多 Effect 会使用 `skill_instant`，因为这种写法可以避免游戏自动渲染类似“增益自身”之类的通用 Buff/目标描述，让界面主要显示自定义文本本身。这个用法属于文本演出技巧，不应被误解成 `skill_instant` 的普通条件开关。

使用该技巧时仍必须同时检查：

- `.skill_instant true` 的目标限制和致命组合；
- 两次施加窗口及 `bsrc_instantSkill` 的 Update 清除；
- Buff 是否实际需要超过 1 回合；
- AOE 中是否会重复修饰同一施术者或同一次技能结果；
- 自定义文本是否仍需要精确的 `.target`、清理或其他善后。

若 Buff 需要精确作用于 `target`，不能为了隐藏目标描述强行使用 `skill_instant` 的致命目标组合。长期存在的 Buff 则须核对下文显式改源例外；仅要文本时也可评估 Effect 自身 `.description_tooltip_id`，不必引入即时施加机制。

## 禁用增益/减益技能与自定义文本的误伤风险

知识库编写者明确补充（2026-09-24）：在绝大多数情况下，都不应该设计或使用 `disable_combat_skill_attribute` 的 `buff` 或 `debuff` 副类型，也就是禁用增益技能/禁用减益技能。它们极其容易误伤自定义文本。

这是一条设计安全建议，不是语法非法结论：只有确有必要，并且已经逐项检查所有相关技能、Effect/Buff 描述和自定义文本的影响范围时，才考虑使用例外。该警告只针对 `buff` 与 `debuff` 两个副类型，不自动推广到 `heal`、`bleed`、`poison`、`stun`、`tag`、`stress`、`move`、`guard` 或 `daze`。

## Buff 承载的技能自定义文本须保留描述显示

**在技能描述里靠 Buff 显示文字**（例如 `skill_instant` 的文字载体），让引用它的 Effect 和 Buff 都保留描述：写 `true` 或沿用可见默认。知识库编写者 2026-09-20 记录，这种写法在任一层关闭描述都可能不出字。仅在实际挂载、不需要进入技能说明的寄存器或辅助状态上，才按用途关掉自动描述。Rule 不能充当本地化开关。

先确认文字写在哪一层：

- **Effect 自己的 `.description_tooltip_id`**：不是上述 Buff 载体。即使同一 Effect 写了 `.has_description false`，自定义正文仍可显示。
- **Buff 自己的 `description_tooltip_id`**：不能用 `has_description: false` 保证在所有界面隐藏。普通饰品和套装中的新版自定义正文仍能显示，同对照的旧进化型文字不显示；扎营还分内外两层。不要把这些界面的结果反过来当成可以关闭技能描述入口的依据。

对应界面见[专题 16](16-loc与loc2本地化覆盖优先级.md#has_description-写在哪一层)及专题 100 的 F96、F103、F161。

## 默认来源的适用范围与瞬时效果限制
使用默认 `bsrc_instantSkill` 来源时，这些机制适合需要在当前技能处理期间保持生效的简写战斗属性 Buff，例如按目标状态或怪物类型修正施术者本次技能的伤害、精准或暴击。

它们**高度不建议用于瞬时效果**。如果设计要求某个 Buff 只影响当前某一步结算，而后立即消失，应使用准确指向实际对象的普通 Effect/Buff，并配合顺序、ID 定向驱散、二段驱散等已确认的善后方式。不能因为 `bsrc_instantSkill` 最终会在 Update 时清除，就把它视为足够短暂；在清除前，它仍可能干扰：

- 同一技能的后续 Effect；
- 饰品 Trigger；
- `attack_additional_effect_ids` 带出的附魔 Effect；
- 反击；
- 其他发生在下一次 Update 前的流程。

### 超过 1 回合的 Buff 与来源覆盖
如果某个 Buff 需要实际存在超过 1 回合，通常不应直接使用默认来源的 `.skill_instant true`、`.keyStatus` 或 `.monsterType` 引出，因为它们默认使用 `bsrc_instantSkill`，会在 Update 时清除。

这不是“`.skill_instant true` 布尔字段在任何情况下都绝对禁用长效 Buff”：若在同一 Effect 中用 `.buff_source_type` 明确覆盖为非 `bsrc_instantSkill` 的来源，例如 `.skill_instant true .buff_source_type bsrc_skill`，则可以保留即时获得窗口，并使 Buff 按新来源的生命周期处理。该方案并非通常设计，但有实际用途；必须继续核对两次施加、重复点击、AOE 重复、Buff 残留以及是否需要在其他技能中专门清理。

`.buff_ids` 只改变 Buff 的引用方式，不能自动覆盖来源；`.keyStatus` 或 `.monsterType` 与 `.buff_ids` 同用时，仍按等同于 `.skill_instant true` 处理，除非调用路径确实提供了明确的来源覆盖。反过来，Buff 只计划存在 1 回合或更短，也不代表这些机制必然合适。

## 目标最小化原则
没有绝对必要时，任何 Effect 都不得作用于设计范围之外的目标。

- `.target` 必须与设计要求的实际对象一致。
- 单体效果不得为了绕开崩溃、迁就某种简写或减少代码量而扩大为群体效果。
- `target_group` 不是 `target` 的通用替代品。
- 若某种简写无法在正确目标范围内安全实现设计，应更换机制，而不是扩大受术者范围。
- 对设计之外目标产生“数值为 0”“随后会清除”或“通常看不出影响”的 Effect，仍然属于错误目标扩张；不能以暂时看似无害为理由保留。

反例：某设计只要求给当前单体攻击目标施加临时易伤。`.keyStatus + target` 会立即崩溃，但不能因此改成 `target_group` 给整组目标施加易伤。正确方向是放弃该简写，使用精确指向当前目标的普通 Buff Effect，并在本次结算后及时清除。

## 致命目标组合
同一条 Effect 中，只要存在以下任一有效字段：

- `.keyStatus <status>`；
- `.skill_instant true`；
- `.monsterType <monster_type>`；

则 `.target` 绝对不得为 `target` 或 `target_enemy_group`，否则游戏必定立即崩溃。既有资料还把 `target_group`、`target_group_other` 列为 `.skill_instant true` 的不安全目标；在边界确认前同样禁止。

这条致命限制与目标最小化原则必须同时遵守：不能通过把目标换成设计之外的群体来“规避”致命组合。

## Agent 实现检查
写 Mod 前逐项确认：

1. 设计需要的是整个技能期间的简写 Buff，还是只影响某一步结算的瞬时 Buff？
2. 若使用 `.keyStatus` 或 `.monsterType`，是否确实在同一条 Effect 中提供了需要的简写战斗属性字段，或者明确通过 `.buff_ids` 引出了 Buff？
3. 若使用 `.buff_ids`，是否错误地以为外部 Buff 定义可以绕开 `.keyStatus`、`.monsterType` 的 skill-instant 等同处理？
4. 该 Buff 是否需要存在超过 1 回合？若是，不可保留默认 `bsrc_instantSkill` 来源；通常改用其他施加方式，明确采用 `.buff_source_type` 覆盖时则按新源核对生命周期、两次施加与清理。
5. 是否错误地把第二次施加固定理解成 AWR，而没有读取 Effect 的实际时序？
6. 是否考虑了 `bsrc_instantSkill` 在下一次游戏 Update 前仍可能干扰其他流程？
7. Effect 的最终受术者集合是否严格等于设计要求，是否为了绕开限制而扩大目标？
8. 是否触发已确认的致命目标组合或 `.skill_instant true` 的其他不安全群体目标？
