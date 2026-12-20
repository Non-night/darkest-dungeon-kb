# 原版音效速查 · FMOD · Build 28385

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


Steam Win64，2026-12-20 核对。本体及官方单机 DLC，按 23 份原版加载表定位 58 个次级 Bank；另核对系统主 Bank。排除独立 PvP、Mod 和示例工程。

[完整明细（TSV）](vanilla_audio.tsv) · [逐条索引（JSONL）](../RAG/vanilla_audio.jsonl) · [接入与覆盖规则](../Mechanics/97-音效制作与FMOD事件Bank接入.md) · [原版内容索引](../RAG/vanilla_content.jsonl)

**2,941 个事件，19 个混音快照。** 58 个次级 Bank 内有 2,940 个具名事件；另有一个事件仅见于主 Bank。快照单独计数，不作普通音效。有 35 个事件、4 个快照分别见于多个次级 Bank；表中列出全部位置，不是要求全部加载。

范围按文件归属划分。本体 `voiceover.bank` 收录的两条 `town_event_arena_*` 城镇旁白也由本体 `audio/narration.json:6718、6731、6939` 引用，仍保留；不收独立 PvP 的 Bank 或配置。

## 怎么查

按完整路径、带或不带花括号的 GUID、Bank 文件名反查。名称检索只用于定位原有路径，不补造缺失的分支。

```text
python tools/kb_query.py --audio "event:/char/ally/crusader_smite"
python tools/kb_query.py --audio "{4DB31FA5-C968-40A4-9C00-2D3A61DA9285}"
python tools/kb_query.py --audio "hero_crusader.bank" --max-records 20
python tools/kb_query.py --audio "十字军 扎营"
python tools/kb_query.py --audio "旁白 kill_monster"
python tools/kb_query.py --query "十字军 惩戒 未命中音效"
```

目录查询以斜杠结尾，如 `event:/camp/skill/`。大结果可以按提示用 `--offset` 续查；加 `--json` 读结构化信息。用 `--record audio:event:/char/ally/crusader_smite --related` 查原始记录及各 Bank 的加载表。

- 按职业搜扎营时，汇集同一技能 ID 各份原版定义的 `hero_classes`，不判定具体 DLC 组合下的可用技能或实际播放。`perimeter_alarms` 有事件但没找到同 ID 的扎营技能定义，不补职业。
- 搜“十字军 脚步”只匹配 `foot_assets_heroes/` 下末段与职业 ID 相同的路径。这不证明按职业或 `id_index` 自动调用，也不能据缺少同名路径断定该职业没有脚步声。
- 按“旁白 + 配置 ID”查的是去重后的路径，多个配置引用可用 `--json` 展开。

## 容易查错的几项

- `event:/char/enemy/_shared/shared_move` 在本体的 7 个次级 Bank 中都有，计入单机 DLC 后共 11 个。猪人骑士的「碎步撤场」`swinetaur_trot_retreat` 在 `en_warrens.bank`，而它的 `_miss` 在 `props_warrens.bank`，不要按前者补全后者。
- 扎营 `encourage` 在 `general.bank`，`sanctuary` 在 `hero_vestal.bank`。物品使用 `event:/general/items/holy_water` 与奇物交互的 `itm_holy_water` 是不同路径。`holy_water`、`antivenom` 的检索名取普通补给，不能据同 ID 认定任务物品也在相同场合播放。
- `event:/temp_beep`（`9BFCAF3A-10C4-454B-A3C8-96C5BD7DFFA5`）只列在 `master_bank.bank`。随附教学工程的 `01_intro` 与它同 GUID、不同路径，不能把教学工程当作本版目录，亦未确认游戏中何时播放。
- `ambience.bank` 另有两个对象 GUID 未在名称目录配到路径，仅在该 Bank 记录留作核对，不计入具名条目。`master_bank.strings.bank` 是名称目录，不作为音效所在 Bank。
- 旁白 `audio_event` 在配置中省略 `event:`。庭院 `crimson_court.narration.json:481` 写 `/vo/crimson_court/town_CCQ_01_return`，目录写 `event:/vo/crimson_court/town_ccq_01_return`。检索对照保留原拼写，不据此推断引擎忽略大小写。

## Bank 与加载表

数量为各 Bank 在本表范围内的具名对象数，跨 Bank 重复计入，不能逐列相加当作去重总数。系统主 Bank 为共享资源；另有 5 个快照只在独立 PvP 的次级 Bank 中找到对应归属，已排除。路径相对游戏根目录。文件列是实际位置，右列是引用它的配置；农庄的 `wave_dungeon` 列表还引用本体地区 Bank。

| Bank 文件 | 事件 | 快照 | 加载表：行 |
| --- | ---: | ---: | --- |
| `audio/master_banks/master_bank.bank` | 1 | 19 | `audio/base.system.load_order.json:5` |
| `audio/secondary_banks/ambience.bank` | 23 | 9 | `audio/base.app.load_order.json:9` |
| `audio/secondary_banks/en_cove.bank` | 118 | 1 | `audio/base.dungeon.load_order.json:4`、`dlc/735730_color_of_madness/audio/color_of_madness.wave_dungeon.load_order.json:4` |
| `audio/secondary_banks/en_crypts.bank` | 113 | 0 | `audio/base.dungeon.load_order.json:6`、`dlc/735730_color_of_madness/audio/color_of_madness.wave_dungeon.load_order.json:6` |
| `audio/secondary_banks/en_darkestdungeon.bank` | 233 | 0 | `audio/base.dungeon.load_order.json:5`、`dlc/735730_color_of_madness/audio/color_of_madness.wave_dungeon.load_order.json:5` |
| `audio/secondary_banks/en_shared.bank` | 233 | 0 | `audio/base.raid.load_order.json:6` |
| `audio/secondary_banks/en_town.bank` | 22 | 0 | `audio/base.dungeon.load_order.json:7`、`dlc/735730_color_of_madness/audio/color_of_madness.wave_dungeon.load_order.json:7` |
| `audio/secondary_banks/en_warrens.bank` | 118 | 0 | `audio/base.dungeon.load_order.json:8`、`dlc/735730_color_of_madness/audio/color_of_madness.wave_dungeon.load_order.json:8` |
| `audio/secondary_banks/en_weald.bank` | 140 | 4 | `audio/base.dungeon.load_order.json:9`、`dlc/735730_color_of_madness/audio/color_of_madness.wave_dungeon.load_order.json:9` |
| `audio/secondary_banks/general.bank` | 170 | 0 | `audio/base.app.load_order.json:6` |
| `audio/secondary_banks/hero_abomination.bank` | 20 | 0 | `audio/base.heroes.load_order.json:4` |
| `audio/secondary_banks/hero_antiquarian.bank` | 14 | 0 | `audio/base.heroes.load_order.json:5` |
| `audio/secondary_banks/hero_arbalest.bank` | 15 | 0 | `audio/base.heroes.load_order.json:6` |
| `audio/secondary_banks/hero_bounty_hunter.bank` | 18 | 0 | `audio/base.heroes.load_order.json:7` |
| `audio/secondary_banks/hero_crusader.bank` | 18 | 0 | `audio/base.heroes.load_order.json:8` |
| `audio/secondary_banks/hero_grave_robber.bank` | 17 | 0 | `audio/base.heroes.load_order.json:9` |
| `audio/secondary_banks/hero_hellion.bank` | 18 | 0 | `audio/base.heroes.load_order.json:10` |
| `audio/secondary_banks/hero_highwayman.bank` | 19 | 0 | `audio/base.heroes.load_order.json:11` |
| `audio/secondary_banks/hero_houndmaster.bank` | 18 | 0 | `audio/base.heroes.load_order.json:12` |
| `audio/secondary_banks/hero_jester.bank` | 18 | 0 | `audio/base.heroes.load_order.json:13` |
| `audio/secondary_banks/hero_leper.bank` | 18 | 0 | `audio/base.heroes.load_order.json:14` |
| `audio/secondary_banks/hero_man_at_arms.bank` | 20 | 0 | `audio/base.heroes.load_order.json:15` |
| `audio/secondary_banks/hero_occultist.bank` | 18 | 0 | `audio/base.heroes.load_order.json:16` |
| `audio/secondary_banks/hero_plague_doctor.bank` | 18 | 0 | `audio/base.heroes.load_order.json:17` |
| `audio/secondary_banks/hero_vestal.bank` | 18 | 0 | `audio/base.heroes.load_order.json:18` |
| `audio/secondary_banks/music.bank` | 24 | 4 | `audio/base.app.load_order.json:5` |
| `audio/secondary_banks/props_cove.bank` | 28 | 0 | `audio/base.dungeon.load_order.json:10` |
| `audio/secondary_banks/props_crypts.bank` | 32 | 0 | `audio/base.dungeon.load_order.json:12` |
| `audio/secondary_banks/props_darkestdungeon.bank` | 7 | 0 | `audio/base.dungeon.load_order.json:11` |
| `audio/secondary_banks/props_shared.bank` | 85 | 0 | `audio/base.raid.load_order.json:5` |
| `audio/secondary_banks/props_warrens.bank` | 29 | 0 | `audio/base.dungeon.load_order.json:13` |
| `audio/secondary_banks/props_weald.bank` | 26 | 0 | `audio/base.dungeon.load_order.json:14` |
| `audio/secondary_banks/raid_screen.bank` | 14 | 0 | `audio/base.campaign.load_order.json:4` |
| `audio/secondary_banks/title_screen.bank` | 10 | 0 | `audio/base.app.load_order.json:4` |
| `audio/secondary_banks/town.bank` | 39 | 0 | `audio/base.town.load_order.json:4` |
| `audio/secondary_banks/ui_dungeon.bank` | 7 | 0 | `audio/base.raid.load_order.json:4` |
| `audio/secondary_banks/ui_shared.bank` | 50 | 1 | `audio/base.app.load_order.json:7` |
| `audio/secondary_banks/ui_town.bank` | 29 | 0 | `audio/base.town.load_order.json:5` |
| `audio/secondary_banks/voiceover.bank` | 396 | 0 | `audio/base.app.load_order.json:8` |
| `audio/secondary_banks/voiceover_shared_courtyard.bank` | 36 | 0 | `audio/base.narration.load_order.json:4` |
| `dlc/445700_musketeer/audio/secondary_banks/hero_musketeer.bank` | 15 | 0 | `dlc/445700_musketeer/audio/musketeer.heroes.load_order.json:4` |
| `dlc/4964110_fires_edge/features/duelist/audio/secondary_banks/hero_duelist.bank` | 24 | 0 | `dlc/4964110_fires_edge/features/duelist/audio/duelist.heroes.load_order.json:4` |
| `dlc/4964110_fires_edge/features/runaway/audio/secondary_banks/hero_runaway.bank` | 17 | 0 | `dlc/4964110_fires_edge/features/runaway/audio/runaway.heroes.load_order.json:4` |
| `dlc/580100_crimson_court/audio/secondary_banks/ambience_courtyard.bank` | 1 | 0 | `dlc/580100_crimson_court/audio/crimson_court.campaign.load_order.json:5` |
| `dlc/580100_crimson_court/audio/secondary_banks/en_courtyard.bank` | 182 | 0 | `dlc/580100_crimson_court/audio/crimson_court.dungeon.load_order.json:4` |
| `dlc/580100_crimson_court/audio/secondary_banks/en_shared_courtyard.bank` | 73 | 0 | `dlc/580100_crimson_court/audio/crimson_court.raid.load_order.json:4` |
| `dlc/580100_crimson_court/audio/secondary_banks/hero_flagellant.bank` | 14 | 0 | `dlc/580100_crimson_court/audio/crimson_court.heroes.load_order.json:4` |
| `dlc/580100_crimson_court/audio/secondary_banks/music_courtyard.bank` | 2 | 0 | `dlc/580100_crimson_court/audio/crimson_court.campaign.load_order.json:4` |
| `dlc/580100_crimson_court/audio/secondary_banks/props_courtyard.bank` | 38 | 1 | `dlc/580100_crimson_court/audio/crimson_court.dungeon.load_order.json:5` |
| `dlc/580100_crimson_court/audio/secondary_banks/voiceover_courtyard.bank` | 32 | 0 | `dlc/580100_crimson_court/audio/crimson_court.narration.load_order.json:4` |
| `dlc/702540_shieldbreaker/audio/secondary_banks/en_shieldbreaker.bank` | 34 | 0 | `dlc/702540_shieldbreaker/audio/shieldbreaker.raid.load_order.json:4` |
| `dlc/702540_shieldbreaker/audio/secondary_banks/hero_shieldbreaker.bank` | 19 | 1 | `dlc/702540_shieldbreaker/audio/shieldbreaker.heroes.load_order.json:4` |
| `dlc/702540_shieldbreaker/audio/secondary_banks/voiceover_shieldbreaker.bank` | 10 | 0 | `dlc/702540_shieldbreaker/audio/shieldbreaker.narration.load_order.json:4` |
| `dlc/735730_color_of_madness/audio/secondary_banks/ambience_farm.bank` | 1 | 2 | `dlc/735730_color_of_madness/audio/color_of_madness.dungeon.load_order.json:5` |
| `dlc/735730_color_of_madness/audio/secondary_banks/en_farm.bank` | 179 | 0 | `dlc/735730_color_of_madness/audio/color_of_madness.dungeon.load_order.json:6` |
| `dlc/735730_color_of_madness/audio/secondary_banks/en_shared_farm.bank` | 52 | 0 | `dlc/735730_color_of_madness/audio/color_of_madness.raid.load_order.json:4` |
| `dlc/735730_color_of_madness/audio/secondary_banks/music_farm.bank` | 5 | 0 | `dlc/735730_color_of_madness/audio/color_of_madness.dungeon.load_order.json:4` |
| `dlc/735730_color_of_madness/audio/secondary_banks/props_farm.bank` | 22 | 0 | `dlc/735730_color_of_madness/audio/color_of_madness.dungeon.load_order.json:7` |
| `dlc/735730_color_of_madness/audio/secondary_banks/voiceover_farm.bank` | 45 | 0 | `dlc/735730_color_of_madness/audio/color_of_madness.narration.load_order.json:4` |

## 依据与范围

按本机原版文件的名称目录与各 Bank 对象清单交叉核对；用加载表和旁白配置定位引用。文件名以游戏目录为根，行号从 1 起。静态资源关系不等于实机播放。

表中加载关系按原版文件核对。检索名按英雄、技能、怪物、奇物及物品 ID 对照本地化，只供定位；怪物同一 ID 前缀可对应多个难度名称。例如 `locked_strongbox` 的本体和庭院译名分别是“锁上的保险箱”和“锁上的箱子”，保留两者，不裁定覆盖顺序。名称相符不表示存在相应的触发点。没有收录音频素材，也未对循环、参数、音量、加载时机或实际播放逐条测试。
