# 原版副本数据速查表

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

数值来自本体和官方 DLC 游戏文件，清丽静《地牢大学习》系列的运行观察另行标注。原版配置路径与数值在下文各表中列出。字段用法见[副本机制专题](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md)。

## 制图师营地的亮度规则覆盖问题

适用于原版常规火把地图。下表是同难度、同亮度下从未建到已建的变化，`+X%` 表示相对无亮度加成时的金钱加成。字段和定义路径见[区域建筑专题](../Mechanics/29-区域建筑与英雄标签.md#制图师营地的亮度规则覆盖问题)。

| 问题 | 亮度 | 难度 | 未建 → 已建 |
| --- | --- | --- | --- |
| 金钱加成下降 | 影绰（26–50） | 全难度 | +10% → +3%，少 7 个百分点 |
| 金钱加成下降 | 黑暗（1–25） | 明耀、极暗 | +15% → +4%，少 11 个百分点 |
| 金钱加成下降 | 黑暗（1–25） | 狱火、血月 | +20% → +4%，少 16 个百分点 |
| 金钱加成下降 | 漆黑（0） | 全难度 | +30% → +5%，少 25 个百分点 |
| 英雄闪避加成下降 | 暗淡（51–75） | 明耀 | +4 → +2.5，少 1.5 点 |
| 英雄闪避加成消失 | 暗淡（51–75） | 极暗 | +2.5 → 0，少 2.5 点 |

**疑似问题。** 全难度的 `loot_increase_treasure_draws` 在影绰、黑暗、漆黑档的配置值分别由 `4 → 3`、`8 → 4`、`12 → 5`。目前只有原版文件差异，实际用途及是否降低有效掉落待测。视频表里加算的战斗、奇物额外掉落对应另一组 `loot_darkness_bonus` 数据。

**证据。** 本机原版各难度 `shared/rules.json` 与官方 DLC 对应 `districts_districts.json` 对读，金钱、闪避差值与清丽静《地牢大学习》的「制图师营地实际效果」表一致。视频还在血月、无光、学徒副本用麻袋做了对照，每组 60 次，金钱总量未建 21,125、已建 17,125。未建／已建比值为 123.36%，接近配置预期 `130% / 105% = 123.81%`。覆盖是否属于有意设计尚无证据。

## 四个常规地区的随机任务生成门槛

| 地区 | `id` | `required_number_of_quests_finished` |
|---|---|---:|
| 遗迹 | `crypts` | 1 |
| 旷野 | `weald` | 3 |
| 兽窟 | `warrens` | 4 |
| 海湾 | `cove` | 4 |

原版遗迹教学本 `plot_tutorial_crypts` 是固定剧情任务，使用地图 `tutorial_crypts`。文件路径与格式见[随机任务生成机制](../Mechanics/99-原版随机副本等级分布与刷新.md#新档地区开放与随机任务生成门槛)。默认值与教学本定义来自上述原版配置。

## 随机任务长度权重

遗迹、旷野、兽窟、海湾的原版候选构成相同。每条 `chance` 都是 `1`。掌控 0 级只有短战斗本。掌控 1 级起加入短探索本和中型探索、战斗本。掌控 2 级起增加两个中型任务候选 `inventory_activate` 和 `gather`。掌控 3 级起加入长探索、长战斗本。

| 地区掌控等级 | 短本总权重 | 中本总权重 | 长本总权重 | 全档候选均参与单次抽选时的短／中／长概率 |
|---|---:|---:|---:|---|
| 0 | 1 | 0 | 0 | 100%／0%／0% |
| 1 | 2 | 2 | 0 | 50%／50%／0% |
| 2 | 2 | 4 | 0 | 1/3／2/3／0% |
| 3–7 | 2 | 4 | 2 | 25%／50%／25% |

概率由候选权重折算，整周实际刷新比例待核验。[字段与表结构](../Mechanics/99-原版随机副本等级分布与刷新.md#随机任务类型与长度权重)

## 地区任务刷新上限与全图数量表

本体 `generated_quests_max_threshold` 默认 **4**，是常规地区共用的单区任务额度。Boss 本、固定本与事件本优先占额。字段路径和占额规则见[随机任务刷新机制](../Mechanics/99-原版随机副本等级分布与刷新.md#单地区任务刷新上限与占额优先级)。

| 配置来源 | 数量表 | 数量修正表 |
|---|---|---|
| 本体 | `[2, 6, 8, 9, 10, 11, 12, 13]` | — |
| 猩红庭院 DLC | `[2, 6, 9, 10, 11, 12, 13, 14]` | `[0, 0, 1, 1, 1, 1, 1, 1]` |
| 疯狂之色 DLC | — | `[1, 1, 2, 2, 3, 3, 3, 3]` |

以上为文件原值。DLC 数量表与修正表的实际合并顺序待核实。

## 陷阱解除与误踩闪避门槛

四种难度的 `trap_scout_disarm_bonus` 均为 40%。下表给的是英雄需要达到的**陷阱抗性**，已计入侦查奖励，不要再加一次。格内依次为 **陷阱难度 / 主动必解 / 未发现时必闪**。

| 副本等级 | 明耀、极暗 | 狱火、血月 |
|---|---|---|
| 0、1、2 | 0% / 60% / 100% | 0% / 60% / 100% |
| 3、4 | 20% / 80% / 120% | 25% / 85% / 125% |
| 5 | 40% / 100% / 140% | 45% / 105% / 145% |
| 6 | 50% / 110% / 150% | 55% / 115% / 155% |

`difficulty_trap_base` 的数组下标是副本等级。表列出全部七档配置，不代表随机本会生成全部等级。基础文件 `shared/rules.json:456,489`，明耀 `modes/radiant/shared/rules.json:457,490`，狱火 `modes/new_game_plus/shared/rules.json:456,489`，血月 `dlc/580100_crimson_court/features/crimson_court/modes/bloodmoon/shared/rules.json:456,489`。[判定与换算](../Mechanics/50-侦查与陷阱.md#与陷阱的关系) ·。

## 四地区走廊陷阱与障碍数量

本体 `scripts/map_generator.darkest` 中四地区的 `explore` 与 `cleanse` 在同大小下采用相同的 `.hallway_trap` 和 `.hallway_obstacle` 区间。下表按短／中／长排列，与证据图 03 对应列逐项一致。

| 地区 | 走廊陷阱数量 | 障碍数量 | 陷阱种类 | 障碍种类 |
|---|---|---|---|---|
| 遗迹 `crypts` | 2–3／3–5／4–6 | 0–2／0–3／0–4 | `spikes` | `rubble` |
| 海湾 `cove` | 2–3／3–5／4–6 | 0–2／0–3／0–4 | `lurker` | `shipwreck` |
| 旷野 `weald` | 1–2／2–4／3–5 | 1–3／1–4／1–5 | `poison_cloud` | `thorny_thicket` |
| 兽窟 `warrens` | 3–4／4–6／5–7 | 0–2／0–2／0–3 | `blade_wheel` | `rubble` |

同一文件中，本体四地区已有的 `kill_boss`、`gather`、`activate`、`inventory_activate` 地图段也与同地区同大小的这两列一致。种类列来自各地区的 `.props.darkest`。

## 四地区探索本与战斗本的其他地图参数

下表按短／中／长排列。房间目标数、走廊战、饥饿、奇物和密门的表值与证据图 03 一致。房间战同时保留配置值和视频列出的结果区间，两者差异的原因待查。

| 项目 | 探索本 `explore` | 战斗本 `cleanse` |
|---|---|---|
| 房间目标数 `.goal_room_number` | 9／14／19 | 7／11／14 |
| 房间战 `.total_room_battles` | 1–3／3–4／7 | 2–4／4–5／8 |
| 房间战（视频结果区间） | 1–3／2–4／5–7 | 1–4／3–6／7–8 |
| 走廊战 `.hallway_battle` | 2–4／3–4／7 | 2–4／4–5／8 |
| 走廊饥饿 `.hallway_hunger` | 1–3／2–5／2–6 | 1–3／2–5／2–6 |
| 走廊奇物 `.hallway_curio` | 9／14／19 | 9／14／19 |
| 密门 `.secret_rooms` | 0／0–1／0–1 | 0／0–1／0–1 |

原版四地区探索本与战斗本的 `.spacing` 在同一地区的短／中／长三档相同。遗迹、旷野、海湾为 `4`，兽窟为 `3`。基础走廊条数 `.base_corridor_number` 按短／中／长排列，探索本为 `10／15／20`，战斗本为 `8／11／15`。基础房间数与上表的目标房间数在这组配置中相同。[字段说明](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#随机地图的走廊长度房间内容与战斗落点)

## 随机地图的房间战与守卫房

下表按地图段的 `quest_type` 和 `size` 查，不按目标名字猜。四个常规地区和 DLC 中的庭院模板，所列各列在同任务类型、同大小下相同。基础房间数与目标房间数也相同。表里的数是配置，不是生成后逐格统计。

| 地图段 | 大小 | 房间 | 基础走廊条数 | 房间战总量 | 有守卫奇物房 | 有守卫财宝房 | 走廊战 | 走廊奇物 | 饥饿 | 最小终点距离参数 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `explore` | 短 | 9 | 10 | 1–3 | 0–1 | 1 | 2–4 | 9 | 1–3 | 3 |
| `explore` | 中 | 14 | 15 | 3–4 | 1–2 | 1–2 | 3–4 | 14 | 2–5 | 7 |
| `explore` | 长 | 19 | 20 | 7 | 2–3 | 2–3 | 7 | 19 | 2–6 | 10 |
| `kill_boss` | 中 | 11 | 11 | 4–5 | 1–3 | 1–3 | 4–5 | 14 | 2–5 | 3 |
| `kill_boss` | 长 | 14 | 11 | 8 | 3–4 | 3–4 | 8 | 19 | 2–6 | 7 |
| `cleanse` | 短 | 7 | 8 | 2–4 | 1 | 1 | 2–4 | 9 | 1–3 | 3 |
| `cleanse` | 中 | 11 | 11 | 4–5 | 1–3 | 1–3 | 4–5 | 14 | 2–5 | 3 |
| `cleanse` | 长 | 14 | 15 | 8 | 2–4 | 2–4 | 8 | 19 | 2–6 | 7 |
| `gather`、`activate`、`inventory_activate` | 中 | 13 | 11 | 4–5 | 1–2 | 1–2 | 4–5 | 14 | 2–5 | 4 |

本体 44 段、猩红庭院和疯狂之色各 55 段，`.room_battle`、`.room_curio` 和 `.room_treasure` 均为 `0 0`。这不表示没有房间战。房间战总量中包括守卫战，不要再把守卫房数量加一遍。各列上下限也不能随意组合。例如探索短本的房间战总量写 1–3，两个守卫房上限合起来只有 2，仅凭表值推不出每种房间最终有几间。[数量、候选池与实测边界](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#如何区分奇物房财宝房和守卫房)

## 随机地图的网格和布局参数

下表是 `.gridsize` 的两个参数，按文件原顺序列出。同样的两个数不表示地图内容相同，两个数的乘积也不是房间数。

| 地图段 | 大小 | 遗迹、庭院 | 旷野、海湾 | 兽窟 |
|---|---|---|---|---|
| `explore` | 短／中／长 | 4×3／5×4／5×5 | 4×4／5×5／6×5 | 4×3／6×3／5×4 |
| `kill_boss` | 中／长 | 5×4／6×3 | 6×3／6×4 | 4×3／4×4 |
| `cleanse` | 短／中／长 | 4×3／5×3／5×4 | 5×3／6×3／5×5 | 3×3／4×4／4×4 |
| `gather`、`activate`、`inventory_activate` | 中 | 5×4 | 6×4 | 5×3 |

以下五项在各自地区的 11 个模板中不变。海湾与庭院这五项相同，但上表的网格并不相同。

| 地区 | `spacing` | `connectivity` | `nudge_span` | `nudge_neighbour_bias` | `nudge_map_centre_bias` |
|---|---:|---:|---|---:|---:|
| 遗迹 | 4 | 0.9 | `0 1` | 0.5 | 0.5 |
| 旷野 | 4 | 0.85 | `1 2` | 1 | -1 |
| 兽窟 | 3 | 0.95 | `0 0` | 0 | 1 |
| 海湾、庭院 | 4 | 0.9 | `2 2` | -1 | 2 |

按 Steam Win64 Build 28385 同一安装的地图段核对。[字段与实际长度的区别](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#随机地图的走廊长度房间内容与战斗落点) ·

## 庭院囚徒房和地区宝箱池

- 本体 44 个地图段未写 `.prisoner_room_chance`。两个 DLC 同名生成文件内容相同：各自 11 个 `courtyard` 段都写 `0.33`，四个常规地区共 44 段写 `0`。例如庭院探索短本同时写 `.secret_rooms 0 0` 与 `.prisoner_room_chance 0.33`。这是两种配置，不是“短本有 33% 的秘门”。
- 这 11 段是模板，不能按段数推算可刷任务。庭院生成表的 8 组均列 `farm_bloodcrate`（长度 1，完成 `plot_crimson_court_0` 且未完成 `plot_crimson_court_3`）和 `kill_statue`（长度 2，完成 `plot_crimson_court_3`，难度覆盖 5）。两种任务均用 `bloodlight` 和 `cc`。`gather_bloodcrate` 是激活 3 个 `cc_wine_crate_quest`，`kill_statue_C` 是击杀 1 个 `statue_head_C`。剧情四本各指定地图，并非以上随机模板的四次抽取。
- 庭院模板按短／中／长，走廊陷阱数量为 2–3／3–5／4–6，障碍为 0–2／0–3／0–4。区间和遗迹相同，种类却不同：陷阱为 `blood_puddle`、`slumbering_vampire`，障碍为 `mist`、`pillar`，各条 `.chance` 均为 1。
- 常规四区的 `room_treasures:` 均列普通未锁箱、上锁箱和祖产箱（`unlocked_strongbox`、`locked_strongbox`、`heirloom_chest`），`.chance` 依次为 2、3、3。庭院改列 `cc_shrew_hooded`、`cc_shrew_elder`、未锁箱、上锁箱与 `cc_treasure_chest`，依次为 2、2、2、3、3。这些不是每局出现百分比。本次核对的庭院地区文件未单列 `room_curios:`。五区的 `secret_room_treasures:` 都只列 `secret_stash`。是否还有其他来源补池应另查，不能凭一份文件认定庭院绝无房间奇物。

房间战和庭院相关表值均按 Steam Win64 Build 28385 同一安装的官方配置核对。庭院随机任务如何选段、囚徒房实际出现率均未核定。 · [门、囚徒与秘门的配置区别](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#庭院囚徒房与秘门不是同一项)

## 随机地图的秘门生成量

| 地图大小 | `.secret_rooms` 原版写法 | 生成数量 |
|---|---|---|
| 短本 `short` | `.secret_rooms 0 0` | 0 个 |
| 中本 `medium` | `.secret_rooms 0 1` | 0–1 个 |
| 长本 `long` | `.secret_rooms 0 1` | 0–1 个 |

本体、猩红庭院和疯狂之色的 `scripts/map_generator.darkest` 中，已写 `.secret_rooms` 的随机地图配置块均符合上表。中本与长本的字段值相同。知识库编写者印象中两者各有 50% 概率生成 1 个秘门，待核实。适用范围为随机地图。[字段与侦查机制](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#侦查暴击密门与走廊格)

知识库编写者于 2026-11-28 确认，原版探索任务中，首次进入尚未探索的秘门会增加已探索房间数。秘门的生成是否也会增加任务采用的总房间数，仍待确认。

## 地区随机本的任务完成奖励

遗迹、海湾、旷野和兽窟的常规随机任务按下表配置。每格按短／中／长（`length` 1／2／3）排列。

| 难度 | 金币 | 雕像或画像数量 | 地契或纹章数量 | 饰品稀有度 | 砺炼值 |
|---|---:|---:|---:|---|---:|
| 学徒（1） | 3,000／4,500／7,500 | 2／2／4 | 3／5／9 | 普通／优良／稀有 | 2／3／4 |
| 精英（3） | 4,500／6,750／11,250 | 2／3／6 | 4／6／12 | 优良／稀有／非常稀有 | 4／6／8 |
| 冠军（5） | 6,000／9,000／15,000 | 3／5／9 | 6／9／18 | 稀有／非常稀有／先祖 | 8／12／16 |

- 四地区的传家宝候选顺序相同，均为 `bust`（雕像）、`portrait`（画像）、`deed`（地契）、`crest`（纹章）。九种常规难度和长度组合各只有表中对应的稀有度为 `1`。稀有度 ID 依次为 `common`、`uncommon`、`rare`、`very_rare`、`ancestral`。
- `item_table` 的难度 6 行金币表值为 9,000／13,500／22,500。
- 猩红庭院的随机任务传家宝候选只列 `crest`，带 `dungeon` 为 `courtyard` 的 `crimson_court` 稀有度行组在难度 5 和 6、长度 2 和 3 的四格写 `100000`，其余为 `0`。
- 冠军死灵法师固定任务在 `quest.plot_quests.json:363` 写了 15,000 金币、30 纹章及 `boss_necromancer` 饰品。

## 无尽农庄的终极游戏条件

原版在 `plot_color_of_madness_2` 外层列出 4 个候选。内层 `quest.completion_threshold` 写 2，和这些修正的门槛不是同一个字段。四项都是 `condition_type: wave_kill_count`、`condition_number_data: 200`，不是 300。这里只能确定配置门槛，不能凭它判定第 200 杀当下还是下次刷新时首次生效。下表为选中的修正本身，不含火炬 Buff 和亮度规则。

| 候选 ID | 简中名称 | 英雄侧 | 怪物侧 |
|---|---|---|---|
| `endlight_a` | 难受版 | 受到的压力 +33%，施加的减压量 −33% | 速度 +4 |
| `endlight_b` | 衰变版 | 施加的治疗量 −50% | 防御 +15 个百分点，眩晕、减益抗性各 +25 个百分点 |
| `endlight_c` | 乐观版 | 死亡一击抗性 −8 个百分点 | 暴击率 +7.5 个百分点，速度 +3 |
| `endlight_d` | 黑暗版 | 受到的压力 −20%，施加的治疗量 −20% | 防御 +10 个百分点，伤害下限和上限各 +25% |

15 个引用的 Buff 均写未取反的 `rule_type: always`；这并不取消外层击杀条件。对照：初始 `wave_farm` 火炬另给英雄**受到的治疗量 −10%**、受到的压力 +10%，怪物 Buff 列表为空。`wave` 的亮度覆盖表另列 `stress_chance_increase: 10`、`stress_damage_increase: 10`，不能把三处数值都算成任务修正。`plot_color_of_madness_0` 和 `plot_color_of_madness_1` 也用 `wave_farm`，但没有这份候选列表。

Steam Win64 Build 28385 同一安装，按任务、修正、Buff 和简中条目逐一核对，不是游戏测试。[字段层级与显示资源](../Mechanics/52-压力伤害计算与精准加压.md#任务修正与火炬设置的引用关系) ·

## 原版火炬设置与初始组件

Steam Win64 Build 28385。本体和官方 DLC 的 5 份 `scripts/raid_settings.json` 共 11 个 `key`，实际出现 21 个不同的 `data` 字段（未写 `name`）。表中是设置**文件里的数组**，仅在任务初始槽才据此创建组件；例如蛇梦覆盖不因数组为空而清空原 HUD。

| 来源与 `key` | `overlays`（原顺序） | `burn_down_enabled` | 备注 |
|---|---|---|---|
| 本体 `default` | `battle_round`、`light_torch` | true | 轮次与普通火炬 |
| 本体 `dd4` | 空 | false | 没有列火炬组件 |
| 马戏团 `arena` | `battle_round`、`burndown_timer` | false | 回合计时器 |
| 庭院 `bloodlight` | `battle_round`、`blood_torch` | false | 英雄常驻流血抗性 −10 个百分点；使用火把另给精准 +3 |
| 破盾 `flashback` | 空 | false | `is_dynamic: true`，7 条噩梦均写 `torch_settings: "flashback"` |
| 农庄 6 项 | 仅 `comet_glow_torch` | false | 全部显式写 `data.id`，值与各自 `key` 相同；上面 5 项不写 `id` |

庭院生成表 16 处、剧情表 4 处均显式写 `torch_setting: "bloodlight"`、`raid_rules_override: "cc"`。常驻 `courtyard_bloodtorch_bleedresist_debuff` 和使用 `supply/torch` 的 `courtyard_torch_acc_buff` 是两个 Buff；后者写 `stat_sub_type: attack_rating`、`amount: 0.03`、`duration_type: combat_end`、`duration: 1`。血光提示另有“血光”“+压力”“-流血抗性”三条文本，不能从提示把压力算进该抗性 Buff。

[火炬的四槽优先级](../Mechanics/52-压力伤害计算与精准加压.md#火炬优先级与界面初始化) ·

## 农庄六种火炬设置与转场效果

这里查的是**火炬自身列出的 Buff**，不是上表的四项任务修正。按两侧引用列表逐项查得 19 个不同的 Buff ID。下表列配置加成，不含基础值、其他修正和最终上限。

| 设置 ID | 颜色或循环动画 | 英雄侧 | 怪物侧 |
|---|---|---|---|
| `wave_farm`、`wave_pre_time_and_space` | 同为 `radiant_loop` | 受到的治疗量 −10%，受到的压力 +10% | 空列表 |
| `wave_transition_a` | 红 | 流血施加率 +15 个百分点，施加的治疗量 +15% | 流血施加率 +15 个百分点，攻击暴击率 +5 个百分点 |
| `wave_transition_b` | 蓝 | 对被标记目标的伤害下限和上限各 +20%；减益施加率 +20 个百分点，不要求标记 | 速度 +3，防御 +10 个百分点 |
| `wave_transition_c` | 绿 | 腐蚀施加率 +15 个百分点，受到的压力 +10% | 腐蚀施加率 +15 个百分点，闪避 +10（[文件值 `0.1`](../Buff/stat_type/combat_stat_add.md)） |
| `wave_transition_d` | 黄 | 美德率 +5 个百分点，施加的减压量 +20% | 腐蚀、流血抗性各 −10 个百分点 |

蓝光的两项增伤是 `actorStatus` 配 `tagged`，判定[技能目标](../Buff/rule_type/actorStatus.md)，不是英雄自身被标记。其余 17 项均为未取反的 `always`。四种过渡还各列同一条英雄 Effect（基础压力 11），地点列表均为 `cove`、`crypts`、`warrens`、`weald`、`darkestdungeon`、`town`。这些列表不说明地点等概率，也不能由颜色反推抽到哪项任务修正。

Steam Win64 Build 28385 同一安装，静态核对。[转场、常驻与使用道具的区别](../Mechanics/52-压力伤害计算与精准加压.md#农庄转场的效果常驻-buff-和使用道具) · 六组引用及数值

## 农庄火炬的音乐与提示

Steam Win64 Build 28385。`wave_farm` 和 `wave_pre_time_and_space` 的环境音参数都是 `{"id":"space","value":0.0}`，未写音乐覆盖。下表四项的转场开场音均为 `/general/map/com_test`；六项 `torch_music_parameters` 全为空数组。

| 设置 | 循环动画 | `transition_id` | 转场结果音 | `torch_music_override` | 环境音 `space` | 简中标题 |
|---|---|---|---|---|---:|---|
| `wave_transition_a` | `red_loop` | `red` | `/general/map/com_mix` | `space_red` | 1.0 | 闪烁 |
| `wave_transition_b` | `blue_loop` | `blue` | `/general/map/com_bad` | `space_blue` | 2.0 | 炽烈 |
| `wave_transition_c` | `green_loop` | `green` | `/general/map/com_mix` | `space_green` | 3.0 | 阴森 |
| `wave_transition_d` | `yellow_loop` | `yellow` | `/general/map/com_good` | `space_yellow` | 4.0 | 华丽 |

[原版音效速查](vanilla_audio.md)中，四条开场／结果音路径加 `event:` 后均能查到 `general.bank`。四个音乐覆盖名也各有对应的 `event:/music/mus_battle_space_<颜色>_room`（`music_farm.bank`）；`torch_music_override` 实际写上表的短名，不从名称对应推断任意自定义曲目的查找规则。

例：红色转场用 `str_wave_transition_a_torch_tooltip_title` 显示火炬标题，`torch_settings_transition_announcement_result_red` 显示转场结果。农庄 XML 同时有 `str_wave_form_torch_tooltip_title`（农场的环境）和 `str_wave_farm_torch_tooltip_title`（农庄的瘴气）；不要把 `form` 和 `farm` 当成同一个键。所核 27 份官方本地化 XML 未找到 `str_wave_pre_time_and_space_torch_tooltip_title`；不据此断定游戏中一定出现缺文。

[转场与音频字段](../Mechanics/52-压力伤害计算与精准加压.md#火炬波次转场与音频) ·

## 原版火炬图集与界面布局

Steam Win64 Build 28385，原版资源静态核对，不是所有 Mod 的固定尺寸。

- 农庄 `comet_glow.sprite.skel` 为 Spine 2.1.27，12 根骨骼、34 个插槽，`scale_offset` 是索引 2 的骨骼。索引 0 的 `background` 插槽初始附件为空，其余 33 个初始附件均能匹配图集区域。图集 954×595，共 33 个区域，19 个带旋转，按实际占地都在图内。
- 本体 `overlays/torch.png` 为 900×188，农庄 `overlays/comet_glow_torch.png` 为 62×182。`torch_layout:` 的 `.pos_y 28` 加 `.gauge_offset 26 89` 的纵向偏移得到 117，另列 `.flamepos 960 100`，两者不要混用。`.gauge_size 400 4` 不是悬停区；`torch_info:` 写中央 200×130、条形 860×24、条形偏移 0 70。

[合并火炬动画](../Mechanics/33-英雄美术资源部署与识别边界.md#自定义火炬动画的合并) · [双提示排版](../Mechanics/52-压力伤害计算与精准加压.md#双火炬提示重叠与空标题) ·

## 四地区 Boss 本与特殊任务砺炼值

清丽静视频列出的四地区 Boss 本砺炼值按学徒／精英／冠军分别为 4／8／16。

证据图 63 的原版额外任务表列出老路 2，尖叫魔按难度 1／2／4，头狼 16，DD1–4 各 16，血酿本按难度 2／4／8，CC1–4 分别 4／8／12／16，花园守卫 12，学徒／精英农庄 2／6。无尽农庄任务定义按波次里程碑配置 8／12／16／20。

老路的 2 点历练值见原版 `scripts/starting_save/persist.raid.json:15`，字段为 `data.raid_instance.completion_reward.resolve_xp`。

## 英雄历练值升级阈值

英雄历练值即原版简中所说的“砺炼值”（`resolve_xp`）。下表是原版 `resolve_level_thresholds` 在英雄等级 0–6 各档的累计历练值。

| 配置 | 0 级 | 1 级 | 2 级 | 3 级 | 4 级 | 5 级 | 6 级 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 基础 | 0 | 2 | 8 | 14 | 24 | 36 | 48 |
| 明耀 | 0 | 2 | 7 | 13 | 21 | 29 | 40 |

原版配置见 `campaign/roster/roster.variables.json:4` 和 `modes/radiant/campaign/roster/roster.variables.json:4`，详见[英雄等级阈值的配置入口](../Mechanics/26-英雄升级树、初始补给与名册容量.md#英雄历练值升级阈值)。

## 英雄装备与战斗技能的升级要求

原版 20 个职业的四组配置一致采用下列档位。金额是节点中的金币原价，未计建筑、怪癖、事件等折扣。**英雄决心等级是购买条件，不是装备或技能的代码等级。**

| 内容 | 按购买顺序的 `code` | 英雄决心等级要求 | 明耀 | 极暗 | 狱火／血月 |
|---|---|---|---|---|---|
| 武器或护甲，初始档之后的四次升级 | 0 / 1 / 2 / 3 | 1 / 2 / 3 / 5 | 750 / 1500 / 2500 / 4000 | 750 / 1750 / 3000 / 6000 | 750 / 2000 / 4000 / 8000 |
| 战斗技能，包括取得技能 | 0 / 1 / 2 / 3 / 4 | 0 / 1 / 2 / 3 / 5 | 1000 / 250 / 750 / 1250 / 2500 | 同明耀 | 同明耀 |

取得一个尚未解锁的技能不要求先升级工会。后四次分别引用工会 `guild.skill_levels` 的 `a`～`d`，装备四档分别引用铁匠铺 `blacksmith.weapon` 或 `blacksmith.armour` 的 `a`～`d`。初始武器、护甲不占购买节点。以十字军为例：`upgrades/heroes/crusader.upgrades.json:5–59,123–190`、`heroes/crusader/crusader.info.darkest:3–17`。见[专题 26](../Mechanics/26-英雄升级树、初始补给与名册容量.md#英雄升级树)。

## 低等级英雄进本的一次性压力惩罚

进本时按每名英雄各自的等级差加压。下表的等级差为副本难度等级减去英雄决心等级，数值单位为压力点。

| 难度 | 差 0 | 差 1 | 差 2 | 差 3 | 差 4 | 差 5 | 差 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 明耀／极暗 | 0 | 20 | 30 | 40 | 50 | 60 | 70 |
| 血月／狱火 | 0 | 25 | 35 | 45 | 55 | 65 | 75 |

例如 1 级英雄进入 3 级精英本，极暗进本加 30 点压力，血月／狱火加 35 点。表中各档是原版配置值，实际能否形成某一等级差取决于可用任务和准入条件。

**等级差带来的一次性进本压力不会触发美德／折磨判定。** 即使进本后正好是 100 压力，也要等到下一次实际加压才触发判定。已折磨英雄即使因此达到 200 也不触发心衰。修改全局规则后，加压或减压的最终量被压到 0 时是否会触发判定，分别待测。

折磨英雄因这项进本压力达到 200 时，也不会触发心衰。详见[心衰判定](../Mechanics/21-美德与压力机制.md#折磨达到-200-压力时的心力衰竭)。

字段为 `effectiveDifficultyDungeonStartingStress`，见本体 `shared/rules.json:55`、明耀 `modes/radiant/shared/rules.json:55`、狱火 `modes/new_game_plus/shared/rules.json:55`、血月 `dlc/580100_crimson_court/features/crimson_court/modes/bloodmoon/shared/rules.json:55`，等级差对应关系见《全局规则整理》“全局规则”第 36 行。进本后的受压倍率另由 `effectiveDifficultyStressDmgModifiers` 配置，见[压力伤害机制](../Mechanics/52-压力伤害计算与精准加压.md#等级差的全局修正与旧数值更正)。

## 黑暗之心转阶段进场血量

极暗地牢第四关由 `ancestor_pod_D` 转为黑暗之心 `ancestor_heart_D` 时，前一阶段的 `death_class:` 写有 `.carry_over_hp_min_percent 0.75`，因此黑暗之心进场时的血量至少为其最大生命的 75%。原版黑暗之心定义的基础最大生命为 252，按此最大生命计算，下限为 189 HP。

原版配置见 `monsters/ancestor_pod/ancestor_pod_D/ancestor_pod_D.info.darkest:12` 和 `monsters/ancestor_heart/ancestor_heart_D/ancestor_heart_D.info.darkest:3`。换算出现小数时的取整规则未知。知识库编写者推测为四舍五入，待实测。

## 遭遇惊慌与普通夜袭

| 战斗场合 | 英雄方基础值（party） | 怪物方基础值（monsters） |
|---|---:|---:|
| 未发现的走廊战、房间战 | 0.10 | 0.10 |
| 已发现的走廊战、房间战 | −1.00 | 0.25 |
| 普通夜袭（仅列配置值） | 1.00 | 0.00 |

- 原版已发现的战斗中英雄不会受惊，包括已侦查、已走过路线上的可见战斗；普通夜袭中英雄必定受惊。表中的 −1.00 是配置值，不是负的实际概率。普通惊慌上限两侧均写 0.65，不能据此把普通夜袭开场的英雄受惊率改判为 65%。
- 扎营时是否遇到夜袭另算，`ambush_camping_base_chance` 为 0.33。夜袭行两个 `surprise_ambush_*` 字段，《全局规则整理》第三版第 118、119 行分别标为疑似无效、已确认无效。上述开场结果来自知识库编写者的原版经验，不以改值生效为前提。
- 四套配置相同：本体、狱火、血月 `shared/rules.json:443–455`，明耀 `:444–456`。文件、工作簿及怪物实例 · [怪物禁止和强制惊慌](../Mechanics/49-扎营技能文件、通用专属分类与图标.md#战斗开始时的惊慌判定与-can_surprise)

## 扎营地点

只能在房间内扎营，走廊无法扎营。官方主程序及仅应用主程序修复的环境中，普通数据 Mod 也受此限制。[机制与适用范围](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#扎营木柴与用餐)

## 出本疾病判定与圣水

出本前给英雄喝圣水，若疾病抗性 Buff 在出本结算判定时仍生效，可降低该英雄获得疾病的概率。原版 `holy_water` Effect（`effects/base.effects.darkest` 第 1938 行）写 `.duration 3`，其中 `holy_water_disease_resist`（`shared/buffs/base.buffs.json` 第 8383 行）使疾病抗性增加 33 个百分点。

**返镇闪退风险（Steam Win64 Build 28385）**：出本前喝圣水后，返回小镇时可能闪退。已确认这类闪退由动画残留引起，尚不清楚什么条件会触发残留。知识库编写者反馈风险较高，未提供具体发生率。

**以下规避办法均未验证**：不在即将返镇时喝圣水；如果已经喝了，可尝试多等一会儿、做几次其他操作，或再过一回合后返镇。不能把一回合当作安全间隔。延后出本时，仍要看结算时疾病抗性 Buff 是否还生效。

| `shared/rules.json` 字段 | 原版表值 |
|---|---:|
| `disease_after_quest_min_chance` | `0.05` |
| `disease_max_chance` | `0.32` |
| `disease_hero_disease_resist_weight` | `0.33` |

明耀、极暗、狱火和血月的对应表值一致。见[出本疾病判定机制](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md#出本疾病判定读取当前疾病抗性)。

## 教堂与酒馆的失踪时长和酒吧附加结果

- 教堂（冥想、祈祷、鞭笞）和酒馆（酒吧、赌博、妓院）的六个活动都写 `side_effects.chance: 0.375`。抽到 `go_missing` 后，时长候选都是 `duration: 1`（`chance: 0.75`）和 `duration: 2`（`0.25`），即有一周、两周两档。**这不是任一活动有 75% 概率失踪。**
- 酒吧 `bar` 的 `apply_buff` 有两组：`0.33` 同时给精准 −10、闪避 −5；`0.67` 给最大生命 +20%。不能一概当作负面结果。

依据：`abbey.building.json` 的 32–37、170–175、305–310 行，`tavern.building.json` 的 32–37、57–63、162–167、307–312 行，`base.buffs.json` 的 6080、6093、6184 行。 · [设施活动匹配与概率修正](../Mechanics/14-Effect数值参数与简写Buff.md#activity_side_effect_chance-的设施活动副作用)。

## 疗养院医疗室治病

在疗养院医疗室选择一种疾病治疗时，有概率一次治愈该英雄所有可由医疗室治疗的疾病。原版 `disease_quirk_cure_all_chance_upgrades` 的三档如下。

| 医疗室升级进度 | 一次治愈全部可治疗疾病的概率 |
|---|---:|
| 初始 | 33% |
| 解锁节点 `b` | 67% |
| 解锁节点 `d` | 100% |

数值见 `campaign/town/buildings/sanitarium/sanitarium.building.json:57,67–70`。节点见 `upgrades/building/sanitarium.upgrades.json:67` 下的 `sanitarium.disease_quirk_cost` 升级树。原版中文升级提示见 `localization/miscellaneous.string_table.xml:44763`。血病四种状态的 `can_modify_in_activity` 均为 `false`。[配置与适用范围](../Mechanics/46-怪癖描述显示与奇物手贱提示.md#疗养院医疗室一次治愈全部疾病的配置)

## 移除负面特质概率的原版模板

[高度可信] Win64 Build 28385：`remove_negative_quirk_chance` 不改变移除红癖的概率。本体及官方单机 DLC 未引用这 9 条定义。

| Buff ID | `amount` |
|---|---|
| `SANITARIUMTREATMENTCHANCE10`、`SANITARIUMTREATMENTCHANCE20`、`SANITARIUMTREATMENTCHANCE30` | 0.1、0.2、0.3 |
| `TRINKET_SANITARIUMTREATMENTCHANCE_B1`、`TRINKET_SANITARIUMTREATMENTCHANCE_B2`、`TRINKET_SANITARIUMTREATMENTCHANCE_B3` | 0.05、0.1、0.15 |
| `TRINKET_SANITARIUMTREATMENTCHANCE_D1`、`TRINKET_SANITARIUMTREATMENTCHANCE_D2`、`TRINKET_SANITARIUMTREATMENTCHANCE_D3` | −0.03、−0.05、−0.1 |

`shared/buffs/base.buffs.json:4774–4812、12596–12673`。

## DoT 致死、暴击击杀与尸体

原版常规怪物因 DoT 致死或被暴击直接击杀时，均会跳过尸体变身。小尸体 `corpse`（Size 1）和大尸体 `corpse_large`（Size 2）都适用。暴击击杀受 `death_class:` 中的 `.is_valid_on_crit False` 控制。[死亡变身机制与原版实例](../Mechanics/19-Effect性质不够确定.md#声明类型的真伤尸体生成与死亡变身)

## 常规拖延与增援

仅原版及官方 DLC。以下实战时序来自清丽静《地牢大学习》系列 。可改字段及作用域见[增援判定专题](../Mechanics/38-友方技能目标与增援判定.md#增援的基础时间条件与加速)。

**怎么防增援（图 01–07、18）：** 在常见的 Size 1 阵容里，敌方存活单位少于 3 时开始计时；英雄少于 3 时不再触发拖延压力或召怪。都是原版门槛，英雄「人数」不等同于所有阵容的存活体积。同一整轮内全队使用两次合格技能即可重置计时；打尸体、打空，或英雄因血病／折磨自行放出合格技能，也可以计数。原版例子：小丑「独奏」`solo` 无伤害但能计入，未确认是唯一例外；学者 `disruptive_curse` 有伤害但不计入。不能以命中、造成伤害或伤害修正来判断技能是否计入。

**Boss 战。** 原版及官方 DLC 的 Boss 不会触发常规拖延增援。四地区任务 Boss 三个难度的本体均写 `.disable_stall_penalty True`。Boss 技能召唤按技能自身结算。庭院 `castellan` 若归入小 Boss，需单独看阵容，其三个差分的该字段均为 `False`。

**尸体与敌方门槛。** 原版小尸体 `corpse`（Size 1）和大尸体 `corpse_large`（Size 2）各自的 A–D 差分都在 `battle_modifier:` 写了 `.does_count_towards_stall_penalty False`，因此均不计入拖延增援的敌方门槛。场上有两个尸体和一只计入判定的普通 Size 1 怪物时，敌方计数为 1，其余条件满足时仍会开始计时。配置见 `monsters/corpse/corpse_A/corpse_A.info.darkest:8` 与 `monsters/corpse_large/corpse_large_A/corpse_large_A.info.darkest:8`。

| 视频称谓 | 从开始计时后的常规流程 | 视频中的原版例子（图 09–13） |
|---|---|---|
| 二回合增援 | 第 1 轮可刷状态，第 2 轮需防增援，否则第 3 轮召怪 | 骷髅弩手、鱿鱼哥、投矛猪 |
| 三回合增援 | 前 2 轮可刷状态，第 3 轮需防增援，否则第 4 轮压力惩罚、第 5 轮召怪 | 盾牌骷髅、蘑菇人、狂喜教众 |
| 无增援 | 没有常规拖延压力或召怪 | 二体型怪物、Boss、威尔伯、小爬、死疽真菌、蛇梦 |

混编取较慢的一档：无增援优先于三回合，三回合优先于二回合。这里的「二回合／三回合」指防增援的时机，不是实际召怪轮，也不是从任意战斗开场算起的绝对轮号。常见压力警告意味着下一轮可能召怪，不能视同已经召怪（图 02）。

- **致死 DOT 延时（图 14–17）：** 视频说明怪物下次行动的 DOT 足以致死时，可避免拖延压力或召怪。单怪演示在第 4 轮出现英雄警告、只有瘟疫打了一次，第 5 轮未按原计划召怪。不能外推成多怪场景中只要有一只会死就能阻止整场增援。
- **开场就只有两怪（图 19–20）：** 庭院双结网蛛、DD1 双狂喜的首次增援计时提前一轮，之后恢复通常时序。
- **教学关（图 21）：** 原版老路与遗迹教学本均无拖延压力或召怪。遗迹教学本有明确任务开关；老路默认两名英雄，低于原版门槛，尚未定位任务专属开关或实测改法。

防增援次数由 `stall_number_of_invalidating_skills_threshold` 定义。以下为从游戏根目录开始的相对路径，四份原版文件中该字段均为 `2`。

- 本体 `shared/rules.json`
- Radiant `modes/radiant/shared/rules.json`
- New Game Plus `modes/new_game_plus/shared/rules.json`
- Bloodmoon `dlc/580100_crimson_court/features/crimson_court/modes/bloodmoon/shared/rules.json`

下表列出本体及原版难度规则中一致的配置值。实际召怪轮次见上表。

| 字段 | 默认值 |
|---|---:|
| `stall_party_size_threshold` / `stall_enemy_size_threshold` | `3` / `2` |
| `stall_number_of_invalidating_skills_threshold` | `2` |
| `stall_round_stress_effect_threshold` / `stall_round_summon_effect_threshold` | `3` / `4` |
| `stall_round_reset_threshold` | `4` |
| `stall_extra_round_size_threshold` / `stall_extra_round_size_amount` | `2` / `1` |
| `stall_round_accelerated_only_consecutive_increment` / `stall_round_accelerated_only_increment` | `5` / `1` |
| `stall_stress_effect_name` | `stall_stress` |

## 同名战利品表与条件怪组

| 查什么 | 原版配置例子 |
|---|---|
| 同一张表的难度差分 | `loot/loot.json` 中 `C`、`G`、`T` 分别写难度 1、3、5、6，地区为空。`T` 的学徒行在 `loot_tables[33]`，白色 `very_common` 项权重 45。 |
| 同档按地区细分 | 同文件 `H` 的 1、3、5 档分别有 `crypts`、`weald`、`warrens`、`cove` 四行，6 档地区为空。 |
| 走廊条件替换 | `dungeons/crypts/crypts.conditional.1.mash.darkest:1–2`：`shambler_A` 的亮度区间 0–0，`chance` 为 0.01；`collector_A` 的 `inventory_valid_item_percent_range` 为 0.79–1.0，`chance` 为 0.03。两条均写 `limit 1`、`can_be_ambush false`。 |
| 房间条件替换 | 庭院 DLC 的 `features/crimson_court/dungeons/cove/cc.cove.conditional.1.mash.darkest:10` 是 `room:`，条件 `infestation_activity_level low`，`chance` 为 0.03。 |
| 固定地图点名与 Boss | `maps/tutorial_crypts.dm` 中有 `tutorial_mash_03`，对应 `dungeons/crypts/crypts.1.mash.darkest:46` 的 `named:`；同一怪组文件 36–37 行另有 `boss:`。`maps/crow_map1.dm` 中的 `crow_1` 对应 `dungeons/weald/weald.1.mash.darkest:43` 的 `named:`。 |

这里是文件值，不把单行 `chance` 当作考虑所有前提后的遭遇率。详见[掉落表](../Mechanics/45-Loot表结构、权重与筛选条件.md)、[条件替换与任务目标](../Mechanics/101-原版副本探索、扎营夜袭与出本结算.md)。

## 星空怪的两种重返星空

`dlc/735730_color_of_madness/` 下，`monsters/thing/` 的 `thing_A`、`thing_B`、`thing_C` 都用 `thing_A` 这个 brain。各自的 `consume_self_once` 和 `consume_self` 都指向 `~1234`；依次按 A、B、C 分别调用 `Summon Kyle 1`、`Summon Kyle 3`、`Summon Kyle 5`，召唤 `corpse_crystal_A/B/C`。三条召唤 Effect 都写 `.summon_does_roll_initiatives 1`。

`raid/ai/color_of_madness.monster_brains.json` 的这两条额外行动均写 `is_round_start`、`is_pre_turn` 为真。`consume_self_once` 为 `guaranteed`、`round_min: 2`，冷却 9999；`consume_self` 为 `hp_ratio_threshold`、`round_min: 3`。这里列的是定义，不是实战必按顺序各施放一次。见[单刷连续重返星空](../Mechanics/09-initiative行动点.md#怪物-ai-回合外行动与无限重返星空)。

## 星空怪的出本奖励怪癖

原版《疯狂的色彩》星空怪 `thing_A`、`thing_B`、`thing_C` 的 `loot: .raid_finish_quirk_class_id` 列表相同。以下是 **Info 的书写顺序**，不是领取顺序。12 项都写了 `random_chance: 0.0` 和名册限一标签 `singleton`。同一怪癖库中的 `twilight_dreamer` 也限一，但不在这张奖励表里。

| Info 行 | 怪癖 ID | 原版简中名 |
|---:|---|---|
| 15 | `scythemaster` | 用刀大师 |
| 16 | `husk_slayer` | 瘪壳杀手 |
| 17 | `alien_eye` | 棱镜之眼 |
| 18 | `alien_precision` | 棱镜准度 |
| 19 | `alien_speed` | 棱镜速度 |
| 20 | `alien_force` | 棱镜力量 |
| 21 | `alien_calm` | 棱镜镇定 |
| 22 | `alien_purity` | 棱镜纯度 |
| 23 | `alien_healing` | 棱镜凝固 |
| 24 | `alien_solidity` | 棱镜坚固 |
| 25 | `alien_stability` | 棱镜稳定 |
| 26 | `alien_isolation` | 棱镜隔离 |

按[专题 46](../Mechanics/46-怪癖描述显示与奇物手贱提示.md)的全零权重规则推得：若 12 项都可发，选末项「棱镜隔离」；若仅它已被名册中的英雄持有，末个可发项就是「棱镜稳定」。这是按配置推导的例子，不是逐项实测的固定发放表。

文件核对（Win64 Build 28385）：`dlc/735730_color_of_madness/` 下的 `monsters/thing/thing_{A,B,C}/thing_{A,B,C}.info.darkest:15–26`、`shared/quirk/com.quirk_library.json` 和 `localization/CoM.string_table.xml:6121–6132`。见[候选及版本对照](../Mechanics/46-怪癖描述显示与奇物手贱提示.md)。

## 任务奇物目标类型与地图落点

| 任务或目标 | 实际定义 |
|---|---|
| 庭院首图 | `plot_crimson_court_0` 的任务类型为 `inventory_activate`，地图 `cc_map_intro`，目标 `inventory_activate_hive` 的 **type 为 `activate`**。开局给 3 个 `torch_quest`，要激活 3 个 `cc_hive_quest`。`cc_map_intro.csv` 第 4 行第 27 列写 `c;quest_curio`，第 8 行第 5 列和第 19 行第 30 列写 `room;quest_curio`。行列从 1 起。 |
| 庭院血酿箱 | `farm_bloodcrate` 引用 `gather_bloodcrate`。虽叫“收集”，**目标 type 也是 `activate`**，奇物为 `cc_wine_crate_quest`，额外掉落表 `BLOOD_CRATE`，数量 3。不能当作 `type: gather` 的例证。 |
| 遗迹收集圣物 | `gather_holy_relic` 才是 `type: gather`，`curio_name` 为 `reliquary`，`data.item` 是 `quest_item` 下的 `holy_relic`，数量 3。 |
| 铁处女同名 | `activate_iron_maiden` 的 `curio_name` 是 `iron_maiden`，也见于 `curios/curio_props.csv:14` 和 `curios/curio_type_library.csv:117`。本体随机任务生成表可见 `inventory_activate`，未见直接选 `activate`，不能拿这个同名项证明任务刷新时无冲突。 |

庭院文件位于 `dlc/580100_crimson_court/features/crimson_court/` 下的 `campaign/quest/` 和 `maps/`。任务奇物是否能在走廊正常结算不能只看 CSV，参见[专题 50](../Mechanics/50-侦查与陷阱.md)。

## 原版闲置升级事件覆盖哪些职业

**9 个事件，10 个职业，每项升 1 级。** 本体 8 个事件，火之边缘决斗家另 1 个。弩手的同一事件同时列出弩手和火枪手，不是每个职业各有一个事件。

| 事件表 | `idle_resolve_level` 指定的职业 ID |
|---|---|
| `base.town_events.events.json`，各自独立 | `plague_doctor`、`jester`、`highwayman`、`grave_robber`、`man_at_arms`、`houndmaster`、`abomination` |
| 同表 `idle_resolve_level_arbalest` | `arbalest`、`musketeer` |
| `duelist.town_events.events.json` | `duelist` |

19 份本体与官方 DLC 事件表及具体行号。统计的是定义，不是每个存档都能遇到的事件数。职业、活动和结算条件见[专题 30](../Mechanics/30-城镇事件与马车刷新门槛.md)。

## 自主撤退与三种未触发的反馈

本体、庭院和疯狂之色三份 Trait 表共 15 条特质定义（含 `test`）。**每条都有 `retreat_from_combat`，但都是权重 0、`raid_limit: 1`。** 原版没有把它从文件中删除，也不是上限 1 就能发动。382 份单机怪物 Info 中，另有 76 份禁用这一自主行为。

| 第 254 条未能触发的反馈 | 15 条中 `chance > 0` 的定义数 |
|---|---:|
| `block_item` | 5 |
| `block_combat_retreat` | 5 |
| `comment_move` | 9 |

这些是定义数，不是触发率。另有 `color_madness` 对 `block_heal` 和 `block_buff` 都写 `BarkStress`，各为 0.33。[行为与目标](../Mechanics/21-美德与压力机制.md#自主撤退和拒绝撤退)。

## 饰品来源地区与普通马车

10 份本体与官方单机 DLC 饰品表共 615 条：`origin_dungeon` 为空 548 条，`courtyard` 38、`warrens` 11、`crypts` 10、`weald` 8。统计的是**定义条数**，不是掉落概率。

普通饰品马车的基础 `rarity_generation_table` 在 `campaign/town/buildings/nomad_wagon/nomad_wagon.building.json:41`。`very_common / common / uncommon / rare / very_rare` 五项 `chance` 依次为 6、5、4、2、1，原表没有庭院专属稀有度。第 264 条说的是允许该稀有度进店时，来源地区本身不能禁售，并非原版可在普通马车买到所有庭院饰品。见和[专题 47](../Mechanics/47-饰品条目定义与装备Buff.md#origin_dungeon来源地区限制)。

## 怪物每整轮的天然行动数

本体和官方 DLC 共 382 份怪物 Info，按 `initiative: .number_of_turns_per_round` 统计，0／1／2／3／4 动分别为 **79／264／27／11／1** 份。按文件计数，包含同一怪物的不同难度，不是遇敌概率。

巫婆的锅：`monsters/cauldron_empty/cauldron_empty_A/cauldron_empty_A.info.darkest:6` 写 0，B、C 档及 `cauldron_full` 三档亦然。锅不靠天然行动跳 DOT，整轮变化仍会结算。见[专题 17](../Mechanics/17-Buff持续时间类型与实际清除.md)。

## 怪物难度加血与五档亮度压力

**常规火把地图**，列内依次是额外受压量，不是受压概率。正常火把一次基础增亮 25；庭院的物品 Buff 和特殊地图覆盖另算。表中生命一列是 `new_game_plus_monster_max_hp_modifier` 的**配置值**，极暗和明耀写 0.15 不意味着普通难度也加 15% 生命。

| 版本 | 生命键 | 76 以上 | 51–75 | 26–50 | 1–25 | 0 | rules.json：生命键／darkness 起始行 |
|---|---:|---:|---:|---:|---:|---:|---|
| 本体 | 0.15 | 0% | 10% | 20% | 30% | 40% | `shared/rules.json` 486／288 |
| 明耀 | 0.15 | 0% | 10% | 20% | 30% | 40% | `modes/radiant/shared/rules.json` 487／289 |
| 狱火 | 0.20 | 0% | 10% | 25% | 35% | 50% | `modes/new_game_plus/shared/rules.json` 486／288 |
| 血月 | 0.20 | 0% | 10% | 25% | 35% | 50% | `dlc/580100_crimson_court/features/crimson_court/modes/bloodmoon/shared/rules.json` 486／288 |

这四份 `darkness.lowest_excluded` 都是 `true`，所以亮度正好 50 属于 26–50。制图师营地四套配置中的 `stress_damage_increase` 与对应难度相同，不要借此推断金钱、闪避等其他列也一样。见文件与算例、[环境压力计算](../Mechanics/52-压力伤害计算与精准加压.md)和[怪物生命计算](../Mechanics/53-最大生命值变化、当前生命与死门边界.md)。

## 城镇事件边框与场景动画

19 份官方事件文件共 79 条，含空文件、DLC 和不同难度的覆盖文件，按文件统计，不是某个存档可抽到的事件数。`tone` 分别为 `good` 37 条、`neutral` 30 条、`bad` 12 条。三张默认边框与两张定制框都是 **596 × 645** 像素。指定 `custom_frame_id` 的事件中，`crimson_court` 9 条、`shard_priced` 3 条，已包含在以上色调数量内。

39 条带场景动画，共用 32 个 `sprite` ID，都能对应到同名目录和 `.sprite.skel/.atlas/.png` 三件套。按 `sprite_attachment` 计：雕像 19、墓地 5、酒馆 4、驿站马车 3、商人马车 3、疗养院 3、铁匠铺 2。其余 40 条的两个字段都为空字符串。只有 `free_all_activities` 的 `town_ambience_paramater_ids` 非空，写 `["town_event"]`。

见[城镇事件与资源路径](../Mechanics/30-城镇事件与马车刷新门槛.md)和事件、动画与边框逐项对照。

## 英雄头像、面板和图标尺寸

含本体、DLC 单机 20 个职业。按 PNG 文件头读取，均为每通道 8 位、非隔行。以下是原版实例，不是模型贴图的大小限制。

| 图片 | 宽 × 高（像素） | RGB | RGBA | 合计 |
|---|---:|---:|---:|---:|
| 名册头像 `portrait_roster`（各职业 A–D） | 85 × 85 | 60 | 20 | 80 |
| 职业面板 `guild_header` | 715 × 630 | 0 | 20 | 20 |
| 技能图标 `ability` | 72 × 72 | 123 | 17 | 140 |
| 装备图标 `icons_equip` | 72 × 144 | 180 | 20 | 200 |

20 个职业共 269 个本体骨架，都有同名 Atlas；另有 191 个职业 FX 骨架。见[命名和目录](../Mechanics/33-英雄美术资源部署与识别边界.md)及各职业计数和图片文件头。

## 生存大师的扎营技能基础费用

本体和 DLC 的 6 份扎营技能文件共 150 条，均为等级 0，一条购买要求，单项金币基础费用 **1750**，未计折扣。购买节点代码是字符串 `"0"`，前置条件为空数组。见[购买要求与配置格式](../Mechanics/49-扎营技能文件、通用专属分类与图标.md)及费用统计。

扎营图标共 84 张 72 × 72 PNG（RGB 74、RGBA 10），上述 150 条有 80 个不同技能 ID，均有同名图标。`wrap`、`perimeter_alarms`、`bear_traps`、`bandage` 另有图标、未在这些文件找到同名技能，不能只看图标认定有可用技能。

## 扎营技能的同组与不同组

按文件中的单条技能分组，不合并不同文件的同 ID。150 条技能共 366 项效果、362 组。347 组只有一个候选且 `chance.amount` 为 1；11 组单项不到 1（0.25 两组，0.5 五组，0.75 四组）；4 组有两项，合计都是 1。本体与破盾 DLC 各有一份 `default.camping_skills.json`，同例重复出现不算独立实测。

| 技能 | 配置举例 |
|---|---|
| `gallows_humor` | `party_other` 同为 b 组，0.75 减压 20，0.25 加压 10，两者互斥。 |
| `quarantine` | `party_other` 同为 b 组，两个 0.5 分别减压 20、15。 |
| `field_dressing` | `individual` 的 0.75 回复 35% 与 0.25 回复 50% 分属 a、b，清流血用 c。不能按同组二选一解读。 |
| `abandon_hope` | `party_other` 的两项 0.5 加压 10 和 5 分属 b、c。 |
| `weapons_practice`、`ruthless_instruction` | 分别有单项组 c 的 0.75 暴击加成、单项组 d 的 0.5 加压 5；这里 0.75 和 0.5 是 `chance.amount`，不是加成数值。 |

见[扎营分组与存档对照](../Mechanics/49-扎营技能文件、通用专属分类与图标.md)及按文件、数组索引与候选统计。

## 饰品基础价格与水晶价格

本体和 DLC 的 10 份 `*.entries.trinkets.json` 文件共 615 个不同 ID。582 条用金币 `price`、33 条用水晶 `shard`，没有同时写两者或两者都省略的条目。下表按实际 `rarity`，不是 `visual_rarity`。这是定义值，不表示商店一定会出售。

| 稀有度 | 字段 | 值（该值的条目数） |
|---|---|---|
| `very_common` | `price` | 5000（16） |
| `common` | `price` | 7500（51） |
| `uncommon` | `price` | 10000（54） |
| `rare` | `price` | 15000（41） |
| `very_rare` | `price` | 25000（41） |
| `ancestral` | `price` | 50000（9） |
| `ancestral_shambler` | `price` | 50000（5） |
| `crimson_court` | `price` | 50000（38） |
| `collector` | `price` | 15000（3） |
| `madman` | `price` | 15000（3） |
| `crow` | `price` | 1（4） |
| `darkest_dungeon` | `price` | 1（1） |
| `trophy` | `price` | 0（12） |
| `shieldbreaker` | `price` | 0（7） |
| `courtier` | `price` | 0（1） |
| `kickstarter` | `price` | 0（1）、1（293） |
| `runaway` | `price` | 6（1）、15000（1） |
| `comet` | `shard` | 0（3）、25（3）、30（1）、45（2）、60（1）、65（3）、70（2）、75（2）、80（2）、90（1）、100（1）、120（1）、150（1）、170（1）、180（2）、200（2） |
| `mildred` | `shard` | 0（1） |
| `thing` | `shard` | 0（4） |

`kickstarter` 的零价例外是 `crest_of_1100`；`runaway` 中 `pile_of_ash` 为 6、`waking_pendant` 为 15000。`comet` 三件零水晶的饰品都是下文太阳石的后续形态。见[饰品价格用法](../Mechanics/47-饰品条目定义与装备Buff.md)与统计及例外 ID。

## 饰品任务次数与成功转化

8 件有 `quest_uses`：1 次 `criers_bell`；3 次 `nullifying_contract`、`lifestyle_guide`、`sunset_ring`；5 次 `offering_pendant`、`focus_talisman`、`tinker_box`；12 次 `crumbling_timekeeper`。另有 `dark_catalyst` 写 `blocks_other_slot_quest_uses_expend: true`。扣次条件见[饰品任务次数](../Mechanics/47-饰品条目定义与装备Buff.md#quest_uses饰品可用任务次数)。

5 条 `transform_on_quest_complete` 均能找到目标 ID。`slumber_pendant` 和 `waking_pendant` 互指，均省略概率。另一条链共四个状态，均带 `rw_sunstone_` 前缀：

| 起始形态 | 任务成功转化为 | `transform_on_quest_complete_chance` | 佩戴者被击杀时转化为 | `shard` |
|---|---|---|---|---:|
| `inert` | `heated` | 省略，默认 1 | 未写 | 25 |
| `heated` | `scorching` | 0.5 | `inert` | 0 |
| `scorching` | `searing` | 0.2 | `inert` | 0 |
| `searing` | 未写 | — | `inert` | 0 |

见[饰品转化条件](../Mechanics/44-饰品任务完成转化与成功率.md)和字段与来源。
