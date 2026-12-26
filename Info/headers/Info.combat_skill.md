# `combat_skill:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄特有。
- **用途**：定义英雄主动战斗技能。
- **官方实例分布**：英雄 8285 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.id` | 一个字符串，最多 64 字符 | 英雄特有。 | 技能代码名 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.dmg` | 一个数字；支持整数、小数、百分号 | 英雄特有。 | 英雄技能的基础伤害修正：一个数字，可写小数或百分号。计入目标站位前的自身修正。常规进攻写 −100% 不显示伤害数字，也不能靠固定值伤害 Buff 加回。另见 .rank_damage_modifiers。 | 静态字段表、专题 32、100；第 116、247 条（英雄攻击对照）；整合版 Info & Art!B33:D33、B73:D73、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.atk` | 一个数字，支持小数及百分号 | 英雄特有。 | 精准修正，数值可含小数和百分号。英雄普通攻击技能即使设 `.can_miss false`，也要声明 `.atk` 才能命中；目标可被命中时，`.atk 0` 已足够。怪物 `battle_modifier: .can_be_hit false` 优先于这种必中和常规保底命中；允许未命中时执行的 `.on_miss true` Effect 仍可生效。 | 静态字段表、迂回表第 140 条；英雄普通攻击的 .atk 条件见专题 38（知识库编写者 2026-10-10 确认）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.def` | 一个数字，支持小数及百分号 | 英雄特有。 | 闪避修正(一个数字，支持小数及百分号) | 静态字段表、Oni 术语表 |
| `.move` | 两个数字 | 英雄特有。 | 技能造成的施术者自身位移，参数为后退量、前进量；不进行位移抗性判定。官方移动技能中可表示可选位移范围。知识库编写者于2026-10-22确认：第一次伤害结算（Buff、防御等，不含易伤）→技能.move自带位移→AWR→第二次伤害结算（计算易伤并应用最终伤害）。一号位时+50%伤害的英雄使用后退1的攻击技能，本次攻击仍享受该加成。两次结算为描述术语，不套用Effect推拉时序；不外推到反击、友方技能或非技能调用。详见 Mechanics/04-queue与AWR.md。 | 静态字段表、时序与站位伤害例子：知识库编写者2026-10-22明确确认；非原版代码阶段命名、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.crit` | 一个数字，支持小数及百分号 | 英雄特有。 | 暴击修正(一个数字，支持小数及百分号) | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.level` | 一个数字 | 按 Header 区分；`riposte_skill:` 的官方英雄与怪物实例均可出现 | 英雄技能等级。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.type` | 固定候选：`melee`、`ranged`、`move`、`teleport`；一个字符串，最多 64 字符 | 英雄特有。 | 英雄技能类型。合法值为 melee、ranged、move、teleport。单机 Win64 Build 28385：普通地图英雄用 `.type "teleport"` 传送离战，返回时区域 ID 和格子索引都匹配中断记录、恢复原战斗，双方跳过模式开战效果。开战附魔另看本战是否已处理；已处理且标记随之恢复时双方不重放。新遭遇另判，不外推普通撤退再进，见专题 92。 | 静态字段表、[高度可信] 单机 Win64 Build 28385，专题 92：传送离战后恢复原战斗、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.starting_cooldown` | 一个整数；仅怪物侧行为有资料支持 | 怪物技能特有 | 战斗开始时的技能冷却剩余回合（只对怪物侧有用） | 静态字段表、Oni 术语表 |
| `.per_battle_limit` | 一个数字 | 英雄特有。 | 本技能每场战斗允许使用的次数上限。与每回合次数或回合冷却分开。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B15:D16、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.per_turn_limit` | 一个数字 | 英雄特有。 | 本技能每个回合允许使用的次数上限。例如原版 `transform` 与 `anticipation` 写 `.per_turn_limit 1`。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B15:D16、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.is_continue_turn` | 布尔值：`true` 或 `false` | 英雄特有。 | 普通技能写 true 时不结束回合。官方 move 型例外：游戏玩家使用后仍结束回合，写 true 曾导致被魅惑时无限移动。移动承载脱战返回时还须排除 AI 选用；已知 .ai_valid 的写法在 combat_skill:，combat_move_skill: 本身是否支持未核实。见专题 61。 | 静态字段表、专题 61，官方移动与非 move 型区分、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.launch` | 支持‘~’及数字 | 英雄特有。 | 允许施术者发动技能的站位，不是可选目标的站位；选谁另看 `.target`。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B18:D19、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.target` | 支持‘~’，‘@’，‘？’及数字 | 英雄特有。 | 英雄技能目标站位。`~` 表示群体，`?` 表示随机，极负的 random_target_attack_chance 不会取消 `?1234` 的随机（专题 14，第 265 条）。未写或参数为空时指向自身；避免空 `.target` 紧邻带数字的模式差分，以免误读数字。参数带 `@` 时指向友方。使用无等级共用分行且目标不为自身时，每个等级第一条定义必须写非空.target；同等级后续行或无等级行不能补救首行缺失。其余分行无须重复填写；下方无等级行可覆盖已建立的目标站位。友方技能无论怎样填写 `.is_stall_invalidating` 都无法阻止增援。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.self_target_valid` | 布尔值：`true` 或 `false` | 英雄特有。 | 友方目标技能是否允许选择施术者自身。true：允许；false：不允许。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.extra_targets_chance` | 一个数字，支持小数及百分号 | 怪物技能特有 | 怪物技能的额外目标概率；必须与 `.extra_targets_count` 同时存在。 | 静态字段表、Oni 术语表 |
| `.extra_targets_count` | 一个数字 | 怪物技能特有 | 怪物技能的额外目标数量；必须与 `.extra_targets_chance` 同时存在。 | 静态字段表、Oni 术语表 |
| `.is_crit_valid` | 布尔值：`true` 或 `false` | 英雄特有。 | 控制技能直伤是否允许暴击。`true`：允许；`false`：不允许。知识库编写者测试确认友方技能不可暴击，至少不会获得暴击带来的20% Effect概率加成；不能将该字段或技能暴击与治疗暴击混同。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.effect` | Effect ID 列表；检查器按单字段 8 项检查。单个 ID 静态上限 64 字符，整合表可能排除 64；兼容写法用 ≤63 个 ASCII 字符。 | 英雄特有。 | 英雄普通技能的公共 Effect 列表，不区分模式。单行一个 `.effect` 仍建议最多 8 项，更多按专题 37 分行。Windows Steam 单机 Build 28385 读取层反馈：短、不同且能解析的 ID 可读入公共列表至第 16 项，第 17 项超出该次读取范围。第 9–16 项实际结算待测，不能把 16 当作实战上限。模式差分 `.<mode_id>_effects` 仍按每字段 6 项。 | 静态字段表、历史资料与兼容口径；28385 社区读取反馈，未提供实战结果、专题 75「英雄普通技能单行公共效果容量」；迂回表第 40 条 P1012、P1016、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.valid_modes` | 每行至多 4 个模式 ID，分开传参；静态字段表每个最多 64 字符。模式定义本身的 .id 上限另看 mode:。 | 英雄特有。 | 英雄定义了模式就要给技能声明可用模式，只有一个模式也要写，否则可能禁用不生效。无模式不必写。多组模式 ID 分开写；各等级允许模式相同且没有分级的模式差分时，可在等级行之后用无等级分行共用。写 `.<mode_id>_effects` 的那一行必须在 .valid_modes 中列出对应模式，不能借用其他行。避免让 Effect ID 与模式 ID 完全相同。 | 静态字段表、原版与官方 DLC 静态实例、迂回表第 37／180／189／240 条及专题 37、61、75 分场景核对、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.ignore_stealth` | 布尔值：`true` 或 `false` | 英雄特有。 | `true`：选取目标时忽略潜行，不等于解除目标潜行。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B27:D27、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.ignore_guard` | 布尔值：`true` 或 `false` | 英雄特有。 | `true`：本技能无视守护，不是解除目标已有的守护关系。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B28:D28；守护关系见专题 03、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_miss` | 布尔值：`true` 或 `false` | 英雄特有。 | 是否允许被闪避。英雄普通攻击技能即使设 `.can_miss false`，也要声明 `.atk` 才能命中；目标可被命中时，`.atk 0` 已足够。怪物 `battle_modifier: .can_be_hit false` 优先于这种必中和常规保底命中；允许未命中时执行的 `.on_miss true` Effect 仍可生效。 | 静态字段表、迂回表第 140 条；英雄普通攻击的 .atk 条件见专题 38（知识库编写者 2026-10-10 确认）、Oni 术语表 |
| `.can_be_riposted` | 布尔值：`true` 或 `false` | 英雄特有。 | 控制技能能否被反击。`true`：可以被反击；`false`：不可被反击，即无视反击。 | 静态字段表、Oni 术语表 |
| `.ignore_protection` | 布尔值：`true` 或 `false` | 英雄特有。 | 技能写 `true` 时直伤绝对穿甲，跳过目标防御和施术者正负穿甲 Buff。不等同于叠加 100% 的 `ignore_protection` Buff。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B31:D31；专题 32、69、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.required_performer_hp_range` | 两个数字，支持小数及百分号 | 英雄特有。 | 当前生命值在某个范围内才可以使用这个技能 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.rank_damage_modifiers` | 最多四个数字，支持小数 | 英雄特有。 | 按目标所在位置追加伤害修正，四个值依次对应 4、3、2、1 号位。字段本身不生成伤害修正说明。英雄攻击的对应项与 .dmg 加算。若只因合计修正不大于 −100% 而归零，仍显示 0 且可加固定伤害；与常规攻击自身 .dmg -100% 不同。 | 静态字段表、专题 32、100；第 116、247 条（英雄攻击对照）；整合版 Info & Art!B33:D33、B73:D73、Oni 术语表 |
| `.heal` | 最小治疗量 最大治疗量 | 英雄特有。 | 友方技能本体的区间治疗；攻击技能写此项无效。上下限倒置时取第一个数，例如 `.heal 30 20` 基础值固定为 30。Effect 的 `.heal` 只跟一个值。 | 静态字段表、工作簿示例与原版用例范围、整合版 Info & Art!B34:E34；专题 27、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_crit_heal` | 布尔值：`true` 或 `false` | 英雄特有。 | 控制技能本体治疗能否暴击，省略时允许。英雄单目标基础 12%，多目标 5%。普通攻击暴击率不修饰治疗。2026-11-05 起可用 `heal_crit_chance_add`、`heal_crit_chance_multiply`。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B35:E35；专题 27、96；不沿用 E23/E35 排除专用 Buff 的概括。Oni 术语表 |
| `.generation_guaranteed` | 布尔值：`true` 或 `false` | 英雄普通战斗技能 | 保证该技能在英雄生成时已解锁。知识库编写者于 2026-12-03 更正：必带技能计入 `generation:` 的 `.number_of_random_combat_skills` 初始解锁总数，不额外增加名额。需要保底时只给一个技能写 `.generation_guaranteed true`。第 174 条 P2638/X3486 实测：多个技能都写时只随机保底一个；旧字段说明所说的“按书写顺序取第一个”只是推测。两者未在同一版本对照，不能依赖书写顺序，更不能靠重复标记保证多个技能解锁。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.is_user_selected_targets` | 布尔值：`true` 或 `false` | 怪物技能特有 | 目标可以选择技能承受者（参考老祖的回归造物主技能） | 静态字段表、Oni 术语表 |
| `.is_knowledgeable` | 布尔值：`true` 或 `false` | 怪物技能特有 | 是否可被玩家知晓怪物技能(玩家见过怪物技能第一次被使用后，是否显示该技能名称在怪物面板上) | 静态字段表、Oni 术语表 |
| `.is_monster_rerank_valid_on_attack` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物侧布尔字段。按原表推测，控制攻击时是否允许重排怪物站位；尚无对照说明实际移动结果。不要把共用字段表当作本 Header 的生效证明。 | 静态字段表、原表推测；区分字段与运行效果、整合版 Info & Art!B39:E41、Oni 术语表 |
| `.is_monster_rerank_valid_on_friendly_presentation_end` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物侧布尔字段。按原表推测，控制友方技能演出结束时是否允许重排怪物站位；尚无对照说明实际移动结果。原版 `kill_self` 等两条 Info、`pod_die` 与 `xform_to_galaxy` 两条 Art 均写 false。不要把共用字段表当作本 Header 的生效证明。 | 静态字段表、原表推测；区分字段与运行效果、整合版 Info & Art!B39:E41、Oni 术语表 |
| `.is_monster_rerank_valid_on_friendly_post_result` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物侧布尔字段。按原表推测，控制友方技能结果结算后是否允许重排怪物站位；尚无对照说明实际移动结果。不要把共用字段表当作本 Header 的生效证明。 | 静态字段表、原表推测；区分字段与运行效果、整合版 Info & Art!B39:E41、Oni 术语表 |
| `.is_stall_invalidating` | 布尔值：`true` 或 `false` | 英雄侧技能特有；不得用于怪物技能 | 控制英雄攻击技能是否能计入防增援次数，不要求技能造成伤害。该字段是英雄侧特有，默认值为 `true`；省略等同于写 `true`。写 `false` 时不能拖延增援。友方技能是例外：无论写 `true`、写 `false` 或省略该字段，都无法阻止增援。英雄 `combat_skill:` 未写有效 `.target` 时指向自身，`.target` 带 `@` 时指向友方，这两类友方技能都不因本字段改变增援结果。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.refresh_after_each_wave` | 布尔值：`true` 或 `false` | 英雄特有。 | 每波后刷新（农场无尽本的波次） | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.damage_heal_base_class_ids` | 英雄或怪物大类 ID；至多 4 个字符串，每个最多 64 字符 | 英雄特有。 | 启用真吸血并列出获得回复的英雄或怪物 base class ID。基础回复等于最终直伤跳字，计算过量伤害和尸体直伤，不计算技能附带真伤；多个 ID 可同时回血。每位获得回复的单位自己发起治疗，不能把进攻者的治疗量修正统一乘给同职业其他单位；极大固定值导致跳字为负或 0 仍可回血（第 298 条、专题 27）。相同真吸血代码重复分行会导致翻倍，按每个技能等级最终合并后的定义避免重复；可各等级分别写一次，正确的无等级共用分行则共用部分整体写一次，不要两处重复。依据第88条P1422及知识库编写者2026-11-04确认。AOE 合并方式尚未确认。 | 静态字段表、Oni 术语表 |
| `.ignore_deathsdoor` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物技能是否跳过英雄死门判定。`true`：跳过；`false`：不跳过。 | 静态字段表、Oni 术语表 |
| `.icon` | 一个字符串，最多 64 字符 | 英雄特有。 | 技能图标标识。值 `one` 通常对应职业根目录 `<hero_id>.ability.one.png`；`two` 等同理。`generic_move` 是通用移动图标。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.anim` | 一个字符串，最多 64 字符 | 英雄特有。 | 填写基础动画名，不是 `.skel/.atlas/.png` 文件名。Skeleton 可提供 `<动画名>_<mode_id>` 作为模式专用变体，调用时仍只写基础动画名；无模式后缀的基础动画可由多个模式共用。三大基础动画 `idle`、`combat`、`walk` 无需在 Art 中指定，名称与资源路径正确时由游戏自动识别。默认技能动作第 56 帧截断，延后回切见专题 33。 | 静态字段表、专题 33；迂回表第 146、285 条（技能镜头对照，不将 3 帧差外推至目标 FX）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.fx` | 一个字符串，最多 64 字符 | 英雄特有。 | 填施术者侧 FX 调用名，不填路径或扩展名。自定义资源查 `heroes/<职业>/fx/` 或 `monsters/<怪物大类>/fx/`，用中缀核对文件组，再查内部动画。常规技能演出比角色 .anim 晚 3 帧出现，不受同一 56 帧截断。 | 静态字段表、专题 33；迂回表第 146、285 条（技能镜头对照，不将 3 帧差外推至目标 FX）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.targfx` | 一个字符串，最多 64 字符 | 英雄特有。 | 命中时在目标 `fxskill` 锚点播放特效。职业自身的调用名对应 FX 文件中缀；另有游戏共用 FX。按模式区分时要保留无模式后缀的默认动画 ID，不能只放差分。 | 静态字段表、专题 33；迂回表第 228 条 P3967–3971、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.targheadfx` | 一个字符串，最多 64 字符 | 英雄特有。 | 命中时目标身上出现的特效，特效的起点为目标的fxhead骨骼处 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.targchestfx` | 一个字符串，最多 64 字符 | 英雄特有。 | 命中时在目标 `fxchest` 锚点播放指定 FX 动画名；`blood_splatter`、`mark_target` 等可来自游戏全局共用 FX。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.misstargfx` | 一个字符串，最多 64 字符 | 英雄特有。 | 未命中时在目标 `fxskill` 锚点播放指定 FX 动画名。 | 静态字段表、Oni 术语表 |
| `.misstargheadfx` | 一个字符串，最多 64 字符 | 英雄特有。 | 未命中时目标身上出现的特效，特效的起点为目标的fxhead骨骼处 | 静态字段表、Oni 术语表 |
| `.misstargchestfx` | 一个字符串，最多 64 字符 | 英雄特有。 | 未命中时在目标 `fxchest` 锚点播放指定 FX 动画名。 | 静态字段表、Oni 术语表 |
| `.area_pos_offset` | X Y 两个数，可用小数 | 英雄特有。 | 技能镜头缩放时偏移施术者的演出位置，不改变实际站位或结算。以英雄为例，进攻时 X 正向左、负向右，即负向前；友方技能 X 正向前。Y 正上负下。友方全队演出重叠例见专题 33。 | 静态字段表、社区对照与原版静态字段、整合版 Info & Art!B63:E64；第 103、104 条及专题 33、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.target_area_pos_offset` | X Y 两个数，可用小数 | 英雄特有。 | 技能镜头缩放时偏移目标的演出位置，不改变实际站位或结算。以英雄为例，进攻时 X 正向右、负向左，即负向前；友方技能 X 正向前。Y 正上负下。即使包含施术者也不叠到其自身偏移。 | 静态字段表、社区对照与原版静态字段、整合版 Info & Art!B63:E64；第 103、104 条及专题 33、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.reset_source_stance` | 布尔值：`true` / `false` | 英雄特有。 | 是否按通常时点让施术者从技能动画回到 `combat`。省略按 `true`。英雄技能自然结束回合时写 `false` 有崩溃记录。第 146 条另测扣光行动点可恢复战斗待机；这会跳过部分回合结束结算。 | 静态字段表、原表分项测试及原版静态对照、整合版 Info & Art!B65:D65；第 146 条、专题 33、专题 33；迂回表第 146、285 条（技能镜头对照，不将 3 帧差外推至目标 FX）、Oni 术语表 |
| `.reset_target_stance` | 布尔值：`true` 或 `false` | 英雄特有。 | 释放技能后目标还原成战斗形态，不写默认为true | 静态字段表、Oni 术语表 |
| `.can_display_selection` | 布尔值：`true` 或 `false` | 英雄特有。 | Art 中是否显示目标选取光标。自灭、死亡变身或 set 变身的演出可隐藏该光标。与行动后保留施术者光标的 `.can_display_performer_selection_after_turn` 分开。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B67:E67、Oni 术语表 |
| `.hide_performer_health` | 布尔值：`true` 或 `false` | 英雄特有。 | 演出时隐藏施术者血量显示，不改变生命值。原版用例在怪物技能 Art。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B68:D68、Oni 术语表 |
| `.condensed_tooltip_effects` | 布尔值：`true` 或 `false` | 英雄特有。 | 2026-11-17字段函数证据：true写内部N=8，false／省略不清零旧N；显式per_line后应用可覆盖。type和stats为独立布尔。折叠按展开描述项、共享计数和分类重排，不保证减少字节；详见技能描述专题第8节，不据此概括所有Info/Art合并。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.condensed_tooltip_stats` | 布尔值：`true` 或 `false` | 英雄特有。 | 折叠技能描述的stats描述部分（基础精准 伤害修正 暴击修正等） | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.condensed_tooltip_type` | 布尔值：`true` 或 `false` | 英雄特有。 | 折叠技能描述的type描述部分（近战 远程） | 静态字段表、Oni 术语表 |
| `.condensed_tooltip_effects_per_line` | 一个整数；折叠规则见英雄 combat_skill: 与专题 100 | 英雄特有。 | 2026-11-17技能消费者研究：本字段独立设置每行项数N，后应用会覆盖effects true写入的8，无须额外依赖true。N=0用LF并可用Buff增益／减益专用桶；N非零改普通分类，按展开描述项共用计数器，非每N个Effect或最终物理行硬上限。追加非空桶才计数，N倍数用LF，其余用SPACE/SPACE。负数可写入不等于推荐，异常值安全性未保证；完整分类、39桶重排及公式见Mechanics/100-技能描述容量拼接排版与面板战斗可见性.md第8节。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.nil` | 布尔值：`true` 或 `false` | 英雄特有。 | true 隐藏技能基础统计（精准、伤害修正、暴击修正等）。不是所有说明的总开关；英雄实测无视潜行、无视守护等固有行仍在。见专题 32、100。 | 静态字段表、专题 32、100；第 116、247 条（英雄攻击对照）；整合版 Info & Art!B33:D33、B73:D73、Oni 术语表 |
| `.custom_target_anim` | 一个字符串，最多 64 字符 | 英雄特有。 | 强制目标播放指定名称的动画。 | 静态字段表、Oni 术语表 |
| `.has_crit_vo` | 布尔值：`true` 或 `false` | 英雄特有。 | 疑似控制暴击时的特殊旁白。`true`：启用；`false`：不启用；具体旁白行为尚未完全确认。 | 静态字段表、Oni 术语表 |
| `.custom_idle_anim_name` | 一个动画名（本 Header 长度上限未核实） | 资料未证明绝对专用；官方当前仅怪物技能有实例 | 指定技能后的临时待机动画名，持续轮数由 `.custom_idle_round_duration` 配置。官方用例在怪物 `skill:`，本 Header 仅有字段登记。 | 静态字段表、静态字段；运行边界未确认、整合表 Info & Art!B76:D77、Oni 校对表 B69:D70；viscount_A.art.darkest:2–4、Oni 术语表 |
| `.custom_idle_round_duration` | 一个数值（怪物技能例为 3） | 资料未证明绝对专用；官方当前仅怪物技能有实例 | 静态表收录此项。原版待机轮数的用例在怪物 `skill:` 的 Art，见庭院子爵；本 Header 未找到对应官方实例。 | 静态字段表、静态字段；运行边界未确认、整合表 Info & Art!B76:D77、Oni 校对表 B69:D70；viscount_A.art.darkest:2–4、Oni 术语表 |
| `.can_display_skill_name` | 布尔值：`true` 或 `false` | 怪物技能特有 | 是否显示怪物的技能名，原版实例在怪物技能 Art。与怪物面板是否记住已见技能的 `.is_knowledgeable` 不同。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B38:D38、B78:D78、Oni 术语表 |
| `.can_display_performer_selection_after_turn` | 布尔值：`true` 或 `false` | 英雄特有。 | `false`：行动后不保留施术者选择光标；`true`：保留。友方技能结束后有光标残留、错位时在 Art 写 `false`；没有该问题时不强制。 | 静态字段表、社区对照与原版静态字段、整合版 Info & Art!E79；第 105 条；知识库编写者 2026-11-04 澄清；专题 33、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.requires_burning` | 布尔值：`true` 或 `false` | 技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认 | true：仅燃烧目标可被选中；false：不启用该燃烧目标限制。 | 静态字段表、Fire's Edge 无夜译注表、游戏本体/官方 DLC 实例 |
| `.dmg_per_burn_stack` | 一个浮点数 | 技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认 | 目标每层燃烧增加对应比例伤害。例如 0.25 且目标有 10 层燃烧时，增加 250% 伤害。 | 静态字段表、Fire's Edge 无夜译注表、游戏本体/官方 DLC 实例 |
| `.copy_burn_behind` | 布尔值：`true` 或 `false` | 技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认 | true：把目标后方单位一并加入攻击，将第一目标燃烧复制给第二目标，并清除第一目标燃烧；false：不启用。 | 静态字段表、Fire's Edge 无夜译注表、游戏本体/官方 DLC 实例 |
| `.ai_valid` | 布尔值：true 或 false；文档未说明省略默认值 | 英雄特有。 | 所有带无动画切换的英雄技能及无限使用且不结束回合的英雄技能必须写 `.ai_valid false`，排除 Act-Out 与魅惑／心控选用。凡用英雄移动技能承载 `.battle_complete_combat_skill_id` 脱战返回，都必须设置 `.ai_valid false`，包括官方移动。岩姐核验（知识库编写者转述）：设置 `.ai_valid false` 的技能仍可由 `mode:` 的 `.battle_complete_combat_skill_id` 在脱战时自动调用，脱战返回正常。适用来源对话时最新的官方未修改 64 位在线版，未标数值构建号。 | 新版功能文档2026-11-05；新版增补 |
| `.counts_towards_skill_limit` | 布尔值：true 或 false；文档未说明省略默认值 | 英雄特有。 | false使该技能不占用英雄可装备技能数量上限。 | 新版功能文档2026-11-05；新版增补 |
| `.skill_visible` | 布尔值：true 或 false；文档未说明省略默认值 | 英雄特有。 | false隐藏角色面板与升级菜单中的该技能，仅在战斗中可。可用于特定状态下出现且无需升级的技能；需要升级效果时另行迂回。 | 新版功能文档2026-11-05；新版增补 |
| `.force_selection` | 布尔值：true 或 false；文档未说明省略默认值 | 英雄特有。 | true 使该技能始终解锁且不能取消选中，并占用 .number_of_random_combat_skills 配置的初始解锁名额（知识库编写者 2026-12-03 补充）。若必选数超过该名额但少于技能总数，招募结果尚未确认。这是技能级装备选择锁定，不是强制点击某个战斗目标或强制本回合施放，也不同于 .generation_guaranteed 的生成时保证解锁。 | 新版功能文档2026-11-05；新版增补 |

## 动态模式 Effect 字段

当本行包含 `.valid_modes` 时，可为对应模式写：

```darkest
.<mode_id>_effects "effect_id_1" "effect_id_2"
```

- `<mode_id>` 必须对应本行 `.valid_modes` 中的模式 ID；必须存在这个同行可用模式定义时，该模式差分才会生效。
- 如果同行没有 `.valid_modes`，或 `.valid_modes` 不包含该 `<mode_id>`，则 `.<mode_id>_effects` 视为未写入／不产生该模式差分，不要只因字段语法看起来合法就认为它会生效。
- 每个动态字段至多引用 6 个 Effect ID；每个 ID 的静态上限为 64，临界值见专题 75。
- 这是动态字段模板，不是字面量关键字 `.<mode_id>_effects`。
- 不要以技能关键字命名模式前缀。第 304 条实测 `.critical_effects` 等以 `.crit` 开头的差分使技能暴击修正失效，去掉后恢复 +9%。`.atk`、`.dmg` 有类似报告。检查器的前缀避让规则见专题 75。

## 单位侧差异

- 设计稿若以 `●`／`○` 标记站位，英雄侧通常从左到右按 `4321` 换算，怪物侧通常从左到右按 `1234` 换算；因此英雄启动 `●●●○` 为 `.launch 432`，英雄攻击技能的敌方目标 `●●●○` 为 `.target 123`。怪物设计稿的圆点方向不固定，必须先向当前用户确认。完整说明见 `Mechanics/20-站位参数表达式.md`。
- `.dmg` 必须按技能 Header 与单位侧解释，不能统一成一种参数格式。
- `.level` 不能绝对标为英雄专用：官方怪物 `riposte_skill:` 存在 `.level 0`。
- `.is_stall_invalidating` 是英雄侧特有字段；即使静态字段表将其列入怪物 `skill:` 文档，也不得用于怪物技能。默认值为 `true`，省略等同于 `true`；写 `false` 时不能拖延增援。友方技能无论写 `true`、写 `false` 或省略，都无法阻止增援。
- `.requires_burning`、`.dmg_per_burn_stack`、`.copy_burn_behind` 是 Fire's Edge 新技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认。


## 友方目标与增援

- 最终没有有效 `.target`（完全不写或参数为空）时，该英雄技能必定指向英雄自身，并按友方技能处理。
- `.target` 参数带 `@` 时指向友方；例如 `@12` 表示友方一、二号位为可选范围，不等同于 AOE。
- 友方技能无论怎样填写 `.is_stall_invalidating` 都无法阻止增援。

完整说明见：[友方技能目标与增援判定](../../Mechanics/38-友方技能目标与增援判定.md)。

## 同 ID 分行与无等级共用分行

同一技能 ID 可以先按 `.level` 分别定义各等级，再在这些等级行下方书写不带 `.level` 的同 ID `combat_skill:`，把所有等级相同的字段追加到每个等级定义中。这种写法称为“无等级共用分行”。

- 共用行必须放在该技能所有等级行之后。知识库编写者2026-11-08确认：若写在所有有等级行之前，其中 `.effect` 必定不会发生；整行疑似视为未写，但其他字段是否也失效尚未确认。夹在等级行之间的行为本条未确认。

- 同类单参数字段后写覆盖先写。
- `.effect` 等多值列表字段可以通过后续分行追加共用引用。
- `.target` 特殊：若目标不为自身，同一技能每个等级的第一条带 `.level` 的定义必须写参数非空的 `.target`；只在同等级后续分行或无等级共用行补写无效，会成为自身技能。其余分行不必重复写 `.target`；下方无等级行可用有效 `.target` 覆盖已建立的目标站位。
- 自身技能可省略空 `.target`。若模式名含数字，避免空 `.target` 紧邻 `.<mode_id>_effects`；把 `.valid_modes` 放在中间。见专题 75。
- 英雄定义了模式就要给各技能声明可用模式，单模式也不能漏。未定义模式则不必写。见专题 75、迂回表第 189 条。
- 英雄 `combat_skill:` 的各等级若允许相同模式，且没有必须逐级写入的模式差分，就把 `.valid_modes` 放到等级行下方的无等级共用行。**写 `.<mode_id>_effects` 的行必须同时写 `.valid_modes` 并包含对应模式**；即使各等级模式集合相同，也不能把这些行所需的模式声明全部抽走。


`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\heroes\runaway\runaway.info.darkest:43`

```darkest
combat_skill: .id "backdraft" .level 0 .type "ranged" .atk 95% .dmg -50% .crit 7% .launch 321 .target 12 .is_crit_valid True .ignore_guard true .requires_burning true .dmg_per_burn_stack 0.25 .copy_burn_behind true
```

## 官方实例

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.art.darkest:15`

```darkest
combat_skill: .id "aimed_shot" .icon "one" .anim "attack_rifle" .fx "aimed_shot" .targchestfx "aimed_shot_target" .area_pos_offset 100 0
```

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.info.darkest:13`

```darkest
combat_skill: .id "aimed_shot" .level 0 .type "ranged" .atk 95% .dmg 0% .crit 5% .launch 43 .target 234 .is_crit_valid True  .effect "Sniper Damage 1" .generation_guaranteed true
```

`DarkestDungeon\dlc\4964110_fires_edge\features\duelist\heroes\duelist\duelist.info.darkest:20`

```darkest
combat_skill: .id "touche" .level 0 .type "melee" .atk 90%  .dmg 0% .crit 1% .move 1 0 .launch 4321 .target 12 .is_crit_valid True  .effect "Duelist Touche Buff 1" .valid_modes stance_defensive
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
