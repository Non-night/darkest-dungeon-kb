# `skill:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物主动技能。
- **官方实例分布**：怪物 12509 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.id` | 一个字符串，最多 64 字符 | 怪物特有。 | 技能代码名 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.dmg` | 两个数字：最小伤害 最大伤害 | 怪物特有。 | 怪物技能直伤范围：先下限，后上限。普通伤害区间倒置的对照见专题 32；不要写成英雄技能的单个百分比。 | 静态字段表、专题 32、100；第 116、247 条（英雄攻击对照）；整合版 Info & Art!B33:D33、B73:D73、第 286 条 P5239–5250：一般伤害区间倒置的计算区别，未给端点形成方式、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.atk` | 一个数字，支持小数及百分号 | 怪物特有。 | 精准修正(一个数字，支持小数及百分号) | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.def` | 一个数字，支持小数及百分号 | 怪物特有。 | 闪避修正(一个数字，支持小数及百分号) | 静态字段表、Oni 术语表 |
| `.move` | 两个数字 | 怪物特有。 | 技能造成的施术者自身位移，参数为后退量、前进量；不进行位移抗性判定。官方移动技能中可表示可选位移范围。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.crit` | 一个数字，支持小数及百分号 | 怪物特有。 | 暴击修正(一个数字，支持小数及百分号) | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.level` | 一个数字 | 按 Header 区分；`riposte_skill:` 的官方英雄与怪物实例均可出现 | 普通怪物 skill 官方配置不使用该字段。不要仅因字段表收录就假定怪物主动技能需要等级。 | 静态字段表、Oni 术语表 |
| `.type` | 固定候选：`melee`、`ranged`、`move`、`teleport`；一个字符串，最多 64 字符 | 怪物特有。 | 怪物技能类型。合法值为 melee、ranged、move、teleport。传送技能写 `.type "teleport"`，须对敌。命中生效时战斗立即结束，先执行的 Effect 用 `.apply_with_result true .queue false`，见专题 82。 | 静态字段表、专题 82；迂回表第 66、137 条、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.starting_cooldown` | 一个整数 | 怪物技能特有 | 战斗开始时的技能冷却剩余回合（只对怪物侧有用） | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.per_battle_limit` | 一个数字 | 怪物特有。 | 本技能每场战斗允许使用的次数上限。原版样本在英雄普通技能，本 Header 未见相同对照。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B15:D16、Oni 术语表 |
| `.per_turn_limit` | 一个数字 | 怪物特有。 | 本技能每个回合允许使用的次数上限。原版样本在英雄普通技能，本 Header 未见相同对照。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B15:D16、Oni 术语表 |
| `.is_continue_turn` | 布尔值：`true` 或 `false` | 怪物特有。 | 使用技能后继续行动（不结束回合） | 静态字段表、Oni 术语表 |
| `.launch` | 支持‘~’及数字 | 怪物特有。 | 允许怪物施放本技能的站位；技能可选目标站位另看 .target。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.target` | 支持‘~’，‘@’，‘？’及数字 | 怪物特有。 | 目标站位表达式：数字表示可选站位，`~` 表示群体，`?` 表示随机，`@` 表示友方；未填写目标时通常指向自身。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.self_target_valid` | 布尔值：`true` 或 `false` | 怪物特有。 | 友方目标技能是否允许选择施术者自身。true：允许；false：不允许。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.extra_targets_chance` | 一个数字，支持小数及百分号 | 怪物技能特有 | 怪物技能额外选取目标的概率，最大为 1。与 `.extra_targets_count` 配套，原版 67 条技能行均成对写出。AI 的偏好例外见专题 94。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B21:E22、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.extra_targets_count` | 一个数字 | 怪物技能特有 | 怪物技能的额外目标数量；与 `.extra_targets_chance` 配对。有额外目标时，AI 的 `target_selection_desires` 只识别第一条 `is_exclusive_desire: true`，后续偏好不再对该技能生效。见专题 94。 | 静态字段表、原版配置与社区测试、迂回表第 184 条 P2726–2733/X3615–3623；慢陀螺测试，未标构建号。Oni 术语表、游戏本体/官方 DLC 实例 |
| `.is_crit_valid` | 布尔值：`true` 或 `false` | 怪物特有。 | 控制技能直伤是否允许暴击。`true`：允许；`false`：不允许。知识库编写者测试确认友方技能不可暴击，至少不会获得暴击带来的20% Effect概率加成；不能将该字段或技能暴击与治疗暴击混同。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.effect` | Effect ID；至多 8 个字符串；静态表每个至多 64 字符，整合版的写法可能排除 64。兼容写法用 ≤63 个 ASCII 字符 | 怪物特有。 | 技能公共 Effect 列表，不区分模式。单个字段至多 8 个 Effect ID；每个 ID 静态上限 64，临界值见专题 75；模式专用 Effect 使用动态的 `.<mode_id>_effects`。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.valid_modes` | 每行至多 4 个模式 ID，分开传参；静态字段表每个最多 64 字符。模式定义本身的 .id 上限另看 mode:。 | 怪物特有。 | 怪物主动技能的可用模式。写 `.<mode_id>_effects` 时须在同一行列出相应模式。不要照抄英雄的等级定义；原版普通怪物 skill 不用 .level。 | 静态字段表、原版与官方 DLC 静态实例、迂回表第 37／180／240 条及专题 37、61、75 分场景核对、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.ignore_stealth` | 布尔值：`true` 或 `false` | 怪物特有。 | `true`：选取目标时忽略潜行，不等于解除目标潜行。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B27:D27、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.ignore_guard` | 布尔值：`true` 或 `false` | 怪物特有。 | `true`：本技能无视守护，不是解除目标已有的守护关系。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B28:D28；守护关系见专题 03、Oni 术语表 |
| `.can_miss` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否允许被闪避。`false` 不会让原本不可被命中的怪物变得可命中，见 `battle_modifier: .can_be_hit`。 | 静态字段表、迂回表第 140 条；英雄普通攻击的 .atk 条件见专题 38（知识库编写者 2026-10-10 确认）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_be_riposted` | 布尔值：`true` 或 `false` | 怪物特有。 | 控制技能能否被反击。`true`：可以被反击；`false`：不可被反击，即无视反击。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.ignore_protection` | 布尔值：`true` 或 `false` | 怪物特有。 | 技能写 `true` 时直伤绝对穿甲，跳过目标防御和施术者正负穿甲 Buff。不等同于叠加 100% 的 `ignore_protection` Buff。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B31:D31；专题 32、69、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.required_performer_hp_range` | 两个数字，支持小数及百分号 | 怪物特有。 | 当前生命值在某个范围内才可以使用这个技能 | 静态字段表、Oni 术语表 |
| `.rank_damage_modifiers` | 最多四个数字，支持小数 | 怪物特有。 | 按目标所在位置追加伤害修正，四个值依次对应 4、3、2、1 号位。字段本身不生成伤害修正说明。怪物 .dmg 给的是伤害上下限，不是可直接相加的百分比。例：男爵 crowd_pleaser。 | 静态字段表、专题 32、100；第 116、247 条（英雄攻击对照）；整合版 Info & Art!B33:D33、B73:D73、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.heal` | 最小治疗量 最大治疗量 | 怪物特有。 | 友方技能本体的区间治疗；攻击技能写此项无效。上下限倒置时取第一个数，例如 `.heal 30 20` 基础值固定为 30。Effect 的 `.heal` 只跟一个值。 | 静态字段表、工作簿示例与原版用例范围、整合版 Info & Art!B34:E34；专题 27、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_crit_heal` | 布尔值：`true` 或 `false` | 怪物特有。 | 控制技能本体治疗能否暴击，省略时允许。怪物单目标与多目标基础均为 2.5%。普通攻击暴击率不修饰治疗。2026-11-05 起可用 `heal_crit_chance_add`、`heal_crit_chance_multiply`。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B35:E35；专题 27、96；不沿用 E23/E35 排除专用 Buff 的概括。Oni 术语表 |
| `.generation_guaranteed` | 布尔值：`true` 或 `false` | 静态登记；招募保底见 combat_skill: | 英雄普通战斗技能招募时保证解锁的参数，见 combat_skill:。本 Header 只有静态字段登记，不据此套用马车保底行为。 | 静态字段表、Oni 术语表 |
| `.is_user_selected_targets` | 布尔值：`true` 或 `false` | 怪物技能特有 | 目标可以选择技能承受者（参考老祖的回归造物主技能） | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.is_knowledgeable` | 布尔值：`true` 或 `false` | 怪物技能特有 | 是否可被玩家知晓怪物技能(玩家见过怪物技能第一次被使用后，是否显示该技能名称在怪物面板上) | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.is_monster_rerank_valid_on_attack` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物侧布尔字段。按原表推测，控制攻击时是否允许重排怪物站位；尚无对照说明实际移动结果。 | 静态字段表、原表推测；区分字段与运行效果、整合版 Info & Art!B39:E41、Oni 术语表 |
| `.is_monster_rerank_valid_on_friendly_presentation_end` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物侧布尔字段。按原表推测，控制友方技能演出结束时是否允许重排怪物站位；尚无对照说明实际移动结果。原版 `kill_self` 等两条 Info、`pod_die` 与 `xform_to_galaxy` 两条 Art 均写 false。 | 静态字段表、原表推测；区分字段与运行效果、整合版 Info & Art!B39:E41、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.is_monster_rerank_valid_on_friendly_post_result` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物侧布尔字段。按原表推测，控制友方技能结果结算后是否允许重排怪物站位；尚无对照说明实际移动结果。 | 静态字段表、原表推测；区分字段与运行效果、整合版 Info & Art!B39:E41、Oni 术语表 |
| `.is_stall_invalidating` | 布尔值：`true` 或 `false` | 仅英雄侧；不用于怪物技能 | 怪物技能不计英雄防增援次数；该标志用于英雄侧，怪物的增援修正见 battle_modifier:。 | 静态字段表、Oni 术语表 |
| `.refresh_after_each_wave` | 布尔值：`true` 或 `false` | 怪物特有。 | 每波后刷新（农场无尽本的波次） | 静态字段表、Oni 术语表 |
| `.damage_heal_base_class_ids` | 英雄或怪物大类 ID；至多 4 个字符串，每个最多 64 字符 | 怪物特有。 | 启用真吸血并列出获得回复的英雄或怪物 base class ID。基础回复等于最终直伤跳字，计算过量伤害和尸体直伤，不计算技能附带真伤；多个 ID 可同时回血。每位获得回复的单位自己发起治疗，不能把进攻者的治疗量修正统一乘给同职业其他单位；极大固定值导致跳字为负或 0 仍可回血（第 298 条、专题 27）。相同真吸血代码重复分行会导致翻倍，按每个技能等级最终合并后的定义避免重复；可各等级分别写一次，正确的无等级共用分行则共用部分整体写一次，不要两处重复。依据第88条P1422及知识库编写者2026-11-04确认。AOE 合并方式尚未确认。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.ignore_deathsdoor` | 布尔值：`true` 或 `false` | 怪物技能特有 | 怪物技能是否跳过英雄死门判定。`true`：跳过；`false`：不跳过。 | 静态字段表、Oni 术语表 |
| `.icon` | 图标标识（字符串）；未见此 Header 的官方配置 | 怪物特有。 | 技能图标标识。英雄主动技能的 one、two 图标约定不代表本 Header 也按该路径加载。 | 静态字段表、Oni 术语表 |
| `.anim` | 一个字符串，最多 64 字符 | 怪物特有。 | 填写基础动画名，不是 `.skel/.atlas/.png` 文件名。Skeleton 可提供 `<动画名>_<mode_id>` 作为模式专用变体，调用时仍只写基础动画名；无模式后缀的基础动画可由多个模式共用。三大基础动画 `idle`、`combat`、`walk` 无需在 Art 中指定，名称与资源路径正确时由游戏自动识别。默认技能动作第 56 帧截断，延后回切见专题 33。 | 静态字段表、专题 33；迂回表第 146、285 条（技能镜头对照，不将 3 帧差外推至目标 FX）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.fx` | 一个字符串，最多 64 字符 | 怪物特有。 | 填施术者侧 FX 调用名，不填路径或扩展名。自定义资源查 `heroes/<职业>/fx/` 或 `monsters/<怪物大类>/fx/`，用中缀核对文件组，再查内部动画。常规技能演出比角色 .anim 晚 3 帧出现，不受同一 56 帧截断。 | 静态字段表、专题 33；迂回表第 146、285 条（技能镜头对照，不将 3 帧差外推至目标 FX）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.targfx` | 一个字符串，最多 64 字符 | 怪物特有。 | 命中时在目标 `fxskill` 锚点播放特效。职业自身的调用名对应 FX 文件中缀；另有游戏共用 FX。按模式区分时要保留无模式后缀的默认动画 ID，不能只放差分。 | 静态字段表、专题 33；迂回表第 228 条 P3967–3971、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.targheadfx` | 一个字符串，最多 64 字符 | 怪物特有。 | 命中时目标身上出现的特效，特效的起点为目标的fxhead骨骼处 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.targchestfx` | 一个字符串，最多 64 字符 | 怪物特有。 | 命中时在目标 `fxchest` 锚点播放指定 FX 动画名；`blood_splatter`、`mark_target` 等可来自游戏全局共用 FX。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.misstargfx` | 一个字符串，最多 64 字符 | 怪物特有。 | 未命中时在目标 `fxskill` 锚点播放指定 FX 动画名。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.misstargheadfx` | 一个字符串，最多 64 字符 | 怪物特有。 | 未命中时目标身上出现的特效，特效的起点为目标的fxhead骨骼处 | 静态字段表、Oni 术语表 |
| `.misstargchestfx` | 一个字符串，最多 64 字符 | 怪物特有。 | 未命中时在目标 `fxchest` 锚点播放指定 FX 动画名。 | 静态字段表、Oni 术语表 |
| `.area_pos_offset` | X Y 两个数，可用小数 | 怪物特有。 | 技能镜头缩放时偏移施术者的演出位置，不改变实际站位或结算。Y 正上负下。英雄进攻时两侧向前都用负 X，友方用正 X；左右方向见专题 33 的英雄对照，不直接套用到其他朝向。 | 静态字段表、社区对照与原版静态字段、整合版 Info & Art!B63:E64；第 103、104 条及专题 33、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.target_area_pos_offset` | X Y 两个数，可用小数 | 怪物特有。 | 技能镜头缩放时偏移目标的演出位置，不改变实际站位或结算。Y 正上负下。英雄进攻时两侧向前都用负 X，友方用正 X；左右方向见专题 33 的英雄对照，不直接套用到其他朝向。 | 静态字段表、社区对照与原版静态字段、整合版 Info & Art!B63:E64；第 103、104 条及专题 33、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.reset_source_stance` | 布尔值：`true` / `false` | 怪物特有。 | 是否按通常时点让施术者从技能动画回到 `combat`。省略按 `true`。怪物 Art 写 `false` 可让技能动画在镜头缩放结束后继续，回合结束再切回战斗待机。原版例：尖叫魔逃离。 | 静态字段表、原表分项测试及原版静态对照、整合版 Info & Art!B65:D65；第 146 条、专题 33、专题 33；迂回表第 146、285 条（技能镜头对照，不将 3 帧差外推至目标 FX）、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.reset_target_stance` | 布尔值：`true` 或 `false` | 怪物特有。 | 释放技能后目标还原成战斗形态，不写默认为true | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_display_selection` | 布尔值：`true` 或 `false` | 怪物特有。 | Art 中是否显示目标选取光标。自灭、死亡变身或 set 变身的演出可隐藏该光标。与行动后保留施术者光标的 `.can_display_performer_selection_after_turn` 分开。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B67:E67、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.hide_performer_health` | 布尔值：`true` 或 `false` | 怪物特有。 | 演出时隐藏施术者血量显示，不改变生命值。原版用例在怪物技能 Art。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B68:D68、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.condensed_tooltip_effects` | 布尔值：`true` 或 `false` | 怪物特有。 | 折叠技能描述的effect描述部分 | 静态字段表、Oni 术语表 |
| `.condensed_tooltip_stats` | 布尔值：`true` 或 `false` | 怪物特有。 | 折叠技能描述的stats描述部分（基础精准 伤害修正 暴击修正等） | 静态字段表、Oni 术语表 |
| `.condensed_tooltip_type` | 布尔值：`true` 或 `false` | 怪物特有。 | 折叠技能描述的type描述部分（近战 远程） | 静态字段表、Oni 术语表 |
| `.condensed_tooltip_effects_per_line` | 一个整数；折叠规则见英雄 combat_skill: 与专题 100 | 怪物特有。 | 折叠技能描述的effect描述部分时，每行折叠几个effect描述 | 静态字段表、Oni 术语表 |
| `.nil` | 布尔值：`true` 或 `false` | 怪物特有。 | true 隐藏技能基础统计（精准、伤害修正、暴击修正等）。不是所有说明的总开关；英雄实测无视潜行、无视守护等固有行仍在。见专题 32、100。 | 静态字段表、专题 32、100；第 116、247 条（英雄攻击对照）；整合版 Info & Art!B33:D33、B73:D73、Oni 术语表 |
| `.custom_target_anim` | 一个字符串，最多 64 字符 | 怪物特有。 | 强制目标播放指定名称的动画。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.has_crit_vo` | 布尔值：`true` 或 `false` | 怪物特有。 | 疑似控制暴击时的特殊旁白。`true`：启用；`false`：不启用；具体旁白行为尚未完全确认。 | 静态字段表、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.custom_idle_anim_name` | 一个动画名，最长 64 字符 | 资料未证明绝对专用；官方当前仅怪物技能有实例 | 指定技能后的临时待机动画名，持续轮数由 `.custom_idle_round_duration` 配置。原版使用者是庭院子爵 `viscount`，不是原表写的男爵。 | 静态字段表、原表释义及原版对照、整合表 Info & Art!B76:D77、Oni 校对表 B69:D70；viscount_A.art.darkest:2–4、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.custom_idle_round_duration` | 一个数字 | 资料未证明绝对专用；官方当前仅怪物技能有实例 | 自定义待机动画持续的轮数。原版庭院子爵的进食技能与 `.custom_idle_anim_name` 同行写 `3`，这是 Art 中的动画设置，不是技能冷却。 | 静态字段表、原表释义及原版对照、整合表 Info & Art!B76:D77、Oni 校对表 B69:D70；viscount_A.art.darkest:2–4、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_display_skill_name` | 布尔值：`true` 或 `false` | 怪物技能特有 | 是否显示怪物的技能名，原版实例在怪物技能 Art。与怪物面板是否记住已见技能的 `.is_knowledgeable` 不同。 | 静态字段表、字段释义及适用范围、整合版 Info & Art!B38:D38、B78:D78、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.can_display_performer_selection_after_turn` | 布尔值：`true` 或 `false` | 怪物特有。 | `false`：行动后不保留施术者选择光标；`true`：保留。友方技能结束后有光标残留、错位时在 Art 写 `false`；没有该问题时不强制。 | 静态字段表、社区对照与原版静态字段、整合版 Info & Art!E79；第 105 条；知识库编写者 2026-11-04 澄清；专题 33、Oni 术语表、游戏本体/官方 DLC 实例 |
| `.requires_burning` | 布尔值：`true` 或 `false` | 技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认 | true：仅燃烧目标可被选中；false：不启用该燃烧目标限制。 | 静态字段表、Fire's Edge 无夜译注表 |
| `.dmg_per_burn_stack` | 一个浮点数 | 技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认 | 目标每层燃烧增加对应比例伤害。例如 0.25 且目标有 10 层燃烧时，增加 250% 伤害。 | 静态字段表、Fire's Edge 无夜译注表 |
| `.copy_burn_behind` | 布尔值：`true` 或 `false` | 技能字段；官方当前仅英雄 `combat_skill:` 有实例，怪物侧行为尚未确认 | true：把目标后方单位一并加入攻击，将第一目标燃烧复制给第二目标，并清除第一目标燃烧；false：不启用。 | 静态字段表、Fire's Edge 无夜译注表 |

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

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\modes\bloodmoon\monsters\brigand_sapper\brigand_sapper_D\brigand_sapper_D.info.darkest:4`

```darkest
skill: .id "sapper_throw" .type "ranged" .atk 112.5% .dmg 0 0 .crit 0%  .launch 4321 .target 1234 .effect "Rank Target Enemy 1" .is_crit_valid False .ignore_stealth true
```

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\baron\baron_B\baron_B.info.darkest:4`

```darkest
skill: .id "necessary_discipline" .type "melee" .atk 103.75% .dmg 5 11 .crit 12%  .effect "Baron Whip Stress" "Baron Bleed" "Baron Pull" "Baron Whip Horror" .launch 4321 .target 234 .move 2 0
```

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\countess\countess_D\countess_D.info.darkest:4`

```darkest
skill: .id "transform_to_weak" .type "" .atk 0% .dmg 0 0 .crit 0%  .effect "To Countess E" "countess_flushed_debuff" "Cure Self" .launch 4321 .target  .is_crit_valid False .starting_cooldown 3
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
