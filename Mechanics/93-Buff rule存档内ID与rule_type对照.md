# Buff rule 存档内 ID 与 `rule_type` 对照

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 结论

存档里的 `rule` 是条件编号，**不能用术语表序号减一**。例如 `rule: 25` 是 `riposte`，`26` 是 `skill`，`27` 是 `in_mode`。写 Mod 仍填字符串 `rule_type`，不填下面的数字。

原打标存档片段有 64 个 Buff 实例。其中 55 个测试 Buff 的 `id` 末尾写明了被测规则名。逐个读取**同一实例**的 `rule` 和 `id` 后缀，得到 55 对不重复的编号与名称。测试序号是表格顺序；直接减一只会对上 0、33、34，另外 52 项均不符。这份打标存档的游戏 Build 未核实。另有[标记为 28385 的具名名册](#具名名册对照)支持 `skill = 26` 和 `always = 0`，不能给整张表补上该版本。跨版本读档尤其要留意下文的剧院实例。

## 对照表

末列是存档片段中的行号，先列 `rule`，再列 `id`。测试名来自编写测试时的标记，不是存档另存了一个 `rule_type` 字符串。55 项均为速度 +1（`stat_type: 2`、`stat_sub_type: speed_rating`、`amount: 1`），同为 `source: 1`、`duration_type: after_turn`、`duration: 2`，都不取反。下表用来识别条件，不代表 55 个条件都已触发。

| 存档内 `rule` ID | `rule_type` | 原件行号（`rule` / `id`） |
|---:|---|---:|
| `0` | `always` | 245 / 247 |
| `1` | `monsterSize` | 389 / 391 |
| `2` | `lightbelow` | 653 / 655 |
| `3` | `lightabove` | 677 / 679 |
| `4` | `hpbelow` | 605 / 607 |
| `5` | `hpabove` | 629 / 631 |
| `6` | `stress_below` | 725 / 727 |
| `7` | `stress_above` | 749 / 751 |
| `8` | `afflicted` | 797 / 799 |
| `9` | `virtued` | 773 / 775 |
| `10` | `meleeonly` | 341 / 343 |
| `11` | `rangedonly` | 317 / 319 |
| `12` | `firstroundonly` | 413 / 415 |
| `13` | `actorStatus` | 365 / 367 |
| `14` | `monsterType` | 821 / 823 |
| `15` | `at_deaths_door` | 557 / 559 |
| `16` | `in_rank` | 581 / 583 |
| `17` | `target_in_rank` | 1397 / 1399 |
| `18` | `has_buff` | 1517 / 1519 |
| `19` | `in_camp` | 437 / 439 |
| `20` | `in_dungeon` | 461 / 463 |
| `21` | `in_room` | 509 / 511 |
| `22` | `in_corridor` | 533 / 535 |
| `23` | `walking_backwards` | 965 / 967 |
| `24` | `in_activity` | 485 / 487 |
| `25` | `riposte` | 293 / 295 |
| `26` | `skill` | 269 / 271 |
| `27` | `in_mode` | 1013 / 1015 |
| `28` | `actor_base_class` | 989 / 991 |
| `29` | `is_vampire` | 893 / 895 |
| `30` | `target_is_vampire` | 917 / 919 |
| `31` | `has_quirk` | 941 / 943 |
| `32` | `monster_type_count_min` | 869 / 871 |
| `33` | `is_guarded` | 1037 / 1039 |
| `34` | `target_is_guarded` | 1061 / 1063 |
| `35` | `is_stealthed` | 1133 / 1135 |
| `36` | `target_is_stealthed` | 1157 / 1159 |
| `37` | `has_item_id` | 1181 / 1183 |
| `38` | `has_item_type` | 1205 / 1207 |
| `39` | `is_guarding` | 1085 / 1087 |
| `40` | `target_is_guarding` | 1109 / 1111 |
| `41` | `torch_setting` | 701 / 703 |
| `42` | `is_actor_status` | 1229 / 1231 |
| `43` | `target_hpbelow` | 1301 / 1303 |
| `44` | `target_hpabove` | 1277 / 1279 |
| `45` | `attacking_monster_type` | 845 / 847 |
| `46` | `no_trinkets` | 1253 / 1255 |
| `47` | `activated_first` | 1349 / 1351 |
| `48` | `activated_last` | 1325 / 1327 |
| `49` | `ondeathsdoorenter` | 1373 / 1375 |
| `50` | `negative_quirk_above` | 1469 / 1471 |
| `51` | `quest_uses_remaining_above` | 1493 / 1495 |
| `52` | `target_is_burning` | 1541 / 1543 |
| `53` | `any_is_burning` | 1445 / 1447 |
| `54` | `is_target_corpse` | 1421 / 1423 |

## 存档字段与证据边界

- `actor.buff_group.<实例键>.rule` 表示条件类型；`stat_type` 表示[修饰属性](../Buff/stat_type_amount_classification.md)，`source` 表示[来源](15-Buff源与真驱散.md#基础属性)。三个编号各自独立。比如同一个反击精准实例的 `stat_type: 2`、`source: 26`、`rule: 25` 分别是 `combat_stat_add`、`bsrc_district`、`riposte`。
- 本批导出中的 `duration_type` 直接是字符串，不用再套数字表。打标的 55 个实例均为 `after_turn`；同一片段另有 `before_turn`，专题 49 的扎营实例则有 `combat_end`。剩余时长看 `duration`，不要用它查条件编号。
- 是否取反另看 `is_false_rule`，参数另看 `ruledata_number` 和 `ruledata_string`。在这份导出文本中，把 `ruledata_number` 的 32 位按单精度浮点数**原位重读**，可还原 `hpbelow` 的 `1056964608 → 0.5`、`monster_type_count_min` 的 `1065353216 → 1`、`monsterSize` 的 `1073741824 → 2` 和 `lightabove` 的 `1112014848 → 50`。这是对导出格式的解读，写 Mod 的 `rule_data.float` 要填右侧的值。
- 同片段另有 5 个与官方建筑 Buff 同名的实例，条件与属性均相符。其中 `conservatory_riposte_acc`（101、103 行）保存 `25`，官方定义为 `riposte`。专题 49 的扎营实例另有 `in_mode` 对应 `27`。

## 具名名册对照

**一份版本标记为 28385 的含 Mod 名册中，小丑三种终曲增益的 19 个实例全部是 `rule: 26`。** 它们来自同一名英雄，不是 19 场独立战斗。另有两条 `always` 对照均为 0。名册读数来自社区提供的汇总，未取得原档。下表中的定义和行号已在本机 Steam Win64 Build 28385 的 `shared/buffs/base.buffs.json` 核对。

| Buff ID | 定义行 | `rule_type` | `stat_sub_type` | 规则字符串 | 名册 `rule` | 实例数 |
|---|---:|---|---|---|---:|---:|
| `build_to_finale_dmgL` | 50 | `skill` | `damage_low` | `heroic_end` | 26 | 7 |
| `build_to_finale_dmgH` | 65 | `skill` | `damage_high` | `heroic_end` | 26 | 7 |
| `build_to_finale_crit` | 107 | `skill` | `crit_chance` | `heroic_end` | 26 | 5 |
| `JESTTuneStressResistance1` | 8461 | `always` | 空 | 空 | 0 | 1 |
| `mortal_weakness_stress` | 34 | `always` | 空 | 空 | 0 | 1 |

五项 `is_false_rule` 均为 `false`。反馈方在名册所列 31 个工坊 Mod 的当前可读文件中未查到三种终曲增益或对应歌曲 Effect 的同名覆盖，但无法还原写档当日所有 Mod 的版本。这个样本支持改正 R7 把 `skill` 排在 1 的旧说，不支持简单互换 1 和 26 或整表平移。

**如何复核具名实例**：按版本分开，在同一条 `actor.buff_group` 实例内读完整 `id` 与整数 `rule`，只配对同版本唯一的有效同名定义。核对 `ruledata_string` 与 `rule_data.string`、属性子类型和取反标志。缺字段、重名、参数矛盾或一名多号、一号多名时单列复核。别把实例键当编号；导出时若合并了重名键，不能据剩余记录推算总数。

复核小丑时可用无相关覆盖的单机测试档，站 3 或 4 位施放一次 `battle_ballad`。在终曲尚未施放、战斗未结束且增益仍在时，对照名册副本。查找顺序：`heroes/jester/jester.info.darkest` 第 39–43 行 → `effects/base.effects.darkest` 第 1047 行 `Build to Finale Song`（`performer`、`apply_once true`）→ 表中前三项。要看的是编号，不要求复刻 7、7、5 的叠加数；这条路径也不能还原该存档当时的每次施放。

## 旧档反例：剧院的 24 和 26

[专题 49 的同一轮三阶段存档](49-扎营技能文件、通用专属分类与图标.md#配置与存档对照的边界)中，三名英雄各有 `districts_theatre_3`、`districts_theatre_4` 各一条。六条都是 `source: 26`、`ruledata_string: heroic_end`；其中一名英雄两条都是 `rule: 26`，另两名英雄四条都是 `rule: 24`。按英雄和实例键核对，三个阶段是同六条记录，不是三次独立复现。

**跨存档核对时要把英雄键也算进去。** 上述三阶段每份都有 55 名英雄的 251 个建筑 Buff（`source: 26`，15 种 ID）。若只看 `buff_group` 下的实例键，会错误地合并成 207 项；用「英雄键＋实例键」逐项核对，三个阶段的 251 项完全相同。按 ID 与同名官方配置比对属性、数额、条件和条件参数等，247 项相符，只有上述 4 项的条件编号与当前定义不符。

另一组社区反馈来自四份较早名册（版本标记 27760、26186、25721、25721）。两种剧院 Buff **合计 24 条实例**，各自均为 `rule: 24`、`ruledata_string: heroic_end`。这是用反馈时的建筑定义回查，缺少写档时的完整定义。这四份名册既不是上面的三阶段存档，也不是 28385 名册里的三个终曲 Buff，不能据此断定编号在哪一版发生变化。

官方配置把这两个 Buff 都写成 `skill`。打标样本里 `skill` 是 26，而 24 是 `in_activity`。旧实例为何不同尚未确定；不能见到 24 就一律改成 26，也不能仅凭旧档的数字断定这两条剧院 Buff 检查城镇活动。

## 来源

1. 知识库编写者提供的存档片段。取同一对象中测试 ID 末尾的规则名，例如 `02_skill` 的 02 是测试序号，`rule` 实际为 26。字段页、对照表与检索记录由同一批实例生成。
2. 规则名以 `Buff Rules` 与 Fire’s Edge Modding Features 译注的 `Buffs` 页为词表，不按这两张表的行号分配存档编号。反例见专题 49 的三份连续存档。
3. 反击与剧院的定义：`dlc/4964110_fires_edge/features/fires_edge/shared/buffs/runaway_duelist_districts.buffs.json` 第 5–10 行；`dlc/580100_crimson_court/features/districts/shared/buffs/districts.buffs.json` 第 83–105 行。配置取自 Steam Win64 Build 28385 同一安装，静态核对；历史存档的游戏 Build 未核实。
4. 社区对知识库 2026-12-12-r7 的反馈。名册版本标记、现时官方配置和打标存档分开记录。

## 证据等级

编号与测试名配对来自存档实值；按名称解释条件有打标信息支持，个别项还可与官方配置或其他存档互证。这张表只解读编号，不证明每个条件在何时、对谁成立，也不改变各 [Rule 词条](../Buff/README.md)的判断规则。
