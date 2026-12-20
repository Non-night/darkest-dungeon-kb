# 音效制作与 FMOD 事件、Bank 接入

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 证据入口与版本默认值

本专题根据 darkest_audio_framework 音效工程随附教程及配置对照整理。公开知识库提供使用说明，不附工程、Bank、WAV、原始 XML。实际操作须另行准备有权使用的音效工程与资源。

教程署名 Kevin Regamey / Power Up Audio，教程内容位于 MODDERS_READ_ME_FIRST 中各事件的 Properties Pane。这里记录该框架的配置方式，不保证任意第三方工程均与其一致。

**FMOD Studio 1.06.07 是默认参考版本，不是唯一可用版本。** 旧教程 `01_intro` 指定了这个版本；知识库编写者于 2026-11-08 澄清，现已不强制使用它。能否使用其他版本取决于 Bank 兼容性。下文菜单和输出位置按旧工程说明，Unity／Unreal 的接入步骤不适用于本游戏。

## 框架示例与部署边界

历史整理采用教学示例核对事件、素材引用与 Bank 成员关系。公开版不提供该工程或构建产物。另行准备框架后，应复制到独立工作目录，保留原框架的事件、Mixer、VCA、Snapshot 等依赖，只部署自己需要且有权分发的内容。静态引用闭合不等于已通过 FMOD 重建或游戏播放验证。


## 自制声音：新事件、Bank 与 Mixer 的制作顺序

1. 在自制声音路线中，为新增或替换的素材创建新的 FMOD 事件。教程 `04_integration_intro` 明确指出，仅往既有 `event:/char/ally/vestal_divine_grace` 事件塞入新音频并构建，并不是此 Mod 接入方案；应新建事件，再配置游戏期望路径到新事件 GUID 的映射。单纯复用原版已有事件声音的路线见下方社区教程，不要求再造事件或Bank。
2. 按 `02_creating_sounds_in_fmod`，右键新事件，使用 `Assign to Bank` → `New Bank...`，将事件分配到自有 Bank。音频素材、事件、Bank 是不同对象；只导入 WAV 不等于完成事件和 Bank 接入。
3. 使用 Mixer（旧版快捷键 `Ctrl+2`），参照同类事件的 Mixer Routing 安置新事件。教程明确指出这关系到声音是否遵从游戏的各类音量滑块。不要为所有类型臆造一个通用总线名；以实际工程同类事件路由为证据。
4. 需要时在 Banks 页签选择 Bank，调整播放质量。教程没有规定所有地牢音频必须采用相同的采样率、声道或压缩格式。
5. 按 `05_bank_prep_and_placement` 执行 `File` → `Build...`，该旧工程的输出目录为 `Build\Desktop\`。应确认事件确已分配给本次构建的 Bank，并检查构建产物；XML 成员关系及 Bank 文件存在不等于实机播放已验证。

上述步骤依据框架随附的声音制作、事件接入与 Bank 构建教程整理，适用于该教程所述工程流程。

## 游戏期望路径与新事件 GUID 的映射

教程 `03_code_and_fmod_communication` 说明：新英雄、怪物或地牢会有引擎自动寻找的事件；新英雄 职业 ID 以 `example` 为例，示意前缀为 `/char/ally/example_*`，举例 `event:/char/ally/example_skill`。它没有定义所有技能、命中／未命中、脚步或动画时间轴的完整命名算法。不能由此断言任意 `.id` 或 `.anim` 都自动按某个公式播放。

教程 `04_integration_intro` 与 `06_guids` 明确：新事件可以放在与默认事件不同的层级位置，游戏通过默认路径到新事件 GUID 的覆盖关系接入。FMOD 自动给新建事件分配 GUID；右键**事件**执行 `Copy GUID`，不要把 Bank GUID 或音频素材 GUID 填入 `guid_override`。

`event_id` 是游戏原本期望调用的事件路径；`guid_override` 是实际要播放的新 FMOD 事件 GUID。同一事件可以包含多轨、随机或参数化内容，因此多个路径共享 GUID 只说明调用同一事件，不保证每次采样相同。不要把更改映射误解为新增游戏触发点或改变 Spine 触发时间。

## 不同模式使用不同技能音效

普通英雄技能按模式区分音效时，在基础 `event_id` 末尾追加 `_<模式ID>`，即 `event:/char/ally/<职业ID>_<技能ID>_<模式ID>`。模式 ID 取内部 ID，不取显示名。这个路径由普通英雄技能基础路径和知识库编写者在 2026-11-12 确认的模式后缀组成。

模式后缀追加到 JSON 中的 `event_id`，不追加到 `guid_override` 或 Bank 文件名。普通英雄技能的未命中路径为 `event:/char/ally/<职业ID>_<技能ID>_miss_<模式ID>`，即 `_miss` 在模式后缀之前。该顺序由知识库编写者于 2026-11-12 确认。缺少模式事件时的回退，以及这一后缀是否适用于扎营和道具，仍未确认。


## campaign 配置、文件位置与路径差异

教程 `07_json_explanation` 明确要求该接入方案提供两类文件，前缀可自定，但保留以下结尾：

| 文件结尾 | 顶层字段 | 教程明确的职责 |
|---|---|---|
| `.campaign.load_order.json` | `load_order`，路径字符串数组 | 在开始 campaign 时加载所列 Bank |
| `.campaign.guid_overrides.json` | `event_guid_overrides`，对象数组 | 通过 `event_id`、`guid_override` 将默认路径映射到新事件 |

配套文件可核对两份 JSON 的结构。教程 `08_json_prep_and_placement` 把配置放在 `DarkestDungeon\audio`，`05_bank_prep_and_placement` 把 Bank 放在其 `secondary_banks` 下。做独立 Mod 时，按目标 Mod 根目录下的 `audio` 布局部署；不需要改写游戏本体。另见专题 24、33。

**构建与部署（AUD-PATH-01）。** 工程的 `Build/Desktop/example_hero.bank` 是构建产物。接入游戏时，把 Bank 放到目标目录的 `audio/secondary_banks/<bank>.bank`，在 `load_order` 中填写相对音频目录的 `secondary_banks/<bank>.bank`。随附 JSON 的 `mod_banks/example_hero.bank` 只是原材料中的旧路径，不表示游戏支持任意子目录。依据：知识库编写者 2026-11-08 澄清。

本教程的自制 Bank 方案需要两类 campaign 配置。建议使用相同的 Mod 自有前缀，便于管理；教程没规定前缀必须相同，也没说明缺文件时的具体报错。不要据此要求所有作用域的配置一律成对，或在复用已加载的原版事件时重复声明 Bank。

## 覆盖同一音效与 heroes Bank 命名

**先查是否加载，再查谁覆盖谁。** `load_order` 让 Bank 可用，`guid_overrides` 才是把事件路径指到 GUID。前缀可自定，紧贴两种文件结尾的作用域中缀不能随意换。

| 问题 | 规则与例子 |
|---|---|
| 另一个 Mod 已映射同一 `event_id` | 第 183 条 P2701–2714：两个不同前缀的映射文件使用**同一中缀**，高优先级覆盖低优先级。低优先级文件为 `AAA.raid.guid_overrides.json` 时，高优先级用 `BBB.raid.guid_overrides.json` 可以覆盖，改成 `BBB.campaign.guid_overrides.json` 则不能替代那条 raid 映射。 |
| 多个场合都要改 | 分别检查各场合的作用域。九封建议重要音效在涉及的中缀各放一份，避免只覆盖其中一种。第 183 条 P2716–2723 列 `campaign`、`raid`、`heroes`、`app`。这是该条列过的用法，并非穷举或必须四份。其他作用域参见[专题 33](33-英雄美术资源部署与识别边界.md)。 |
| `*.heroes.load_order.json` 不加载 Bank | 第 256 条 P4773–4781：引用的文件名应为 `hero_<英雄职业ID>.bank`，例如 `secondary_banks/hero_vestal.bank`。不符合时原测未载入，后续事件映射找不到对应声音。此命名要求不适用于 `raid`、`campaign` 的加载列表，也不是对 `guid_overrides` 文件前缀的要求。 |

本体和官方单机 DLC 的 6 份 `heroes.load_order.json` 共引用 20 个 Bank，均按上述格式命名。另见 `dungeon`、`narration`、`system`、`town`、`wave_dungeon` 等加载列表中缀。加载列表中出现某中缀不等于已经证实对应的事件映射生效。跨 Mod 优先级与命名测试未记构建。

## 示例映射的核对方法

已核对的教学示例将六个普通技能事件及相应六个未命中事件映射到新事件，并确认这些事件属于对应的次级 Bank。默认调用路径与新事件名称可以不同。

制作时逐项核对默认路径、事件 GUID、Bank 成员关系、构建产物和加载路径。工程定义文件与构建后的 Bank 是不同对象。静态引用闭合不能证明实际播放、混音或版本兼容性。


## 反查原版事件、GUID 与 Bank

复用原声时，先查**要借用的源事件**，再填**要覆盖的调用路径**。用[原版音效速查](../Reference/vanilla_audio.md)或 `python tools/kb_query.py --audio "event:/char/ally/crusader_smite"`。按完整路径或 GUID 查对象及全部 Bank；按 Bank 查其中的具名对象和对应加载表。表里没有的自制路径不因此无效。

1. 区分对象。`event:/` 是事件，`snapshot:/` 是混音快照，`bank:/` 是 Bank。`guid_override` 填要复用的**事件** GUID，不能拿快照、Bank 或单条采样的 GUID 代替。`event_id` 仍写游戏要调用的路径。
2. 核对实际分支。正常、`_miss` 和模式差分分别查；同技能不同分支可能不在同一 Bank。一个事件也可能同时收在多个 Bank，列表不是要求全部加载。先查预期场合已有的 `*.load_order.json` 和前置依赖，再决定是否需要补载。加载表中的中缀是配置线索，不证明对应场合一定播放、只能在该场合播放，或多个 Bank 的先后优先级。
3. 区分源资源和覆盖入口。查原版怪物声音会遇到 `_vo_aggro`、`_vo_death` 资源；[专题 33](33-英雄美术资源部署与识别边界.md#怪物大类的召唤与死亡音效事件-id)记录的是怪物大类覆盖用的 `_aggro`、`_death`。不能仅按资源名改写覆盖入口，也不要与通用 `summon_enemy`、`death_enemy` 混用。旁白配置的 `audio_event` 可从 `/vo/…` 对照 `event:/vo/…`，原拼写有差异时保留两者。
4. 目录只能证明静态收录关系，不能凭名字断定循环、凭空白参数列断定无参数。例如随附工程的 `alchemy_table` 定义了 `item_index` 与 `result_category`，`darkest_hallway` 有 `LoopRegion`。工程的参数和循环区域也不等于游戏必然传入某值或按某种方式循环。

原版事件及 Bank 的收录关系见[原版音效速查](../Reference/vanilla_audio.md)。教学工程中的参数和循环区域仅用于说明编辑方式，不据此推断所有原版事件的运行表现。

## 接入排查与仍未知的边界

按依赖顺序检查：游戏是否真的会调用目标路径 → 映射是否使用正确的事件 GUID → 事件是否分配到本次构建的 Bank → 部署文件是否与 `load_order` 路径一致 → campaign 配置是否位于目标 Mod 的音频目录 → Mixer 路由是否符合相应音量控制。该顺序是由教程依赖整理的排查建议，不声称证明引擎内部加载顺序。教程将 campaign Bank 加载定位于开始 campaign 时，不能预设运行中热更新或重建 Bank 后无需重新加载。

普通英雄战斗技能（含模式与未命中）、扎营技能、普通物品的路径见本专题；怪物大类 `_aggro`／`_death` 和 size0 空白音效见专题 33。脚步声 `id_index: .index` 的职业对照见[原版速查](../RAG/vanilla_content.jsonl)，索引与轻重标签见[专题 31](31-英雄标签、同队限制、死门与技能选择.md)。尚未核清的是其余特殊调用及脚步的完整命名、Spine 时间轴绑定、各作用域的具体加载时机、同名配置文件是合并还是整份替换、同一文件内重复路径及 Bank 列表顺序、缺失或错误 GUID／Bank 的行为，以及全部兼容版本。

## 教程与配置对照的适用范围

| 条目 | 结论及定位 | 等级、状态及示例资格 |
|---|---|---|
| AUD-I01 | 历史1.06.07默认与非强制修正：教程 01 及版本补充 | 历史官方资料＋知识库编写者确认；已确认；不认证任意新版 |
| AUD-I02 | 新事件、分配Bank、Mixer和质量：教程02、04 | 官方随附资料；已确认教程流程；不等于实机实测 |
| AUD-I03 | Build及输出目录：教程05 | 官方随附资料；限该旧工程；具体产物存在已静态核对 |
| AUD-I04 | 自动GUID与Copy GUID：教程06，十二个Event对象 | 官方随附资料＋语法事实；已确认；不得填Bank GUID |
| AUD-I05 | 默认路径与新事件层级可分离：教程03、04、06 | 官方随附资料；已确认；这几段教程未定义所有技能命名规则 |
| AUD-I06 | campaign两份JSON、文件后缀及职责：教程07、08与配套JSON | 官方随附资料＋语法事实；已确认教程方案；不推广所有作用域 |
| AUD-I07 | 十二项技能事件映射及 Bank 归属：工程示例 | 工程静态案例；已确认XML引用；参考用途，非实机正确证明 |
| AUD-PATH-01 | 材料输出位置不等于部署位置：教程05、配套JSON和2026-11-08 补充 | 知识库编写者确认；已澄清；游戏接入Bank必须在audio/secondary_banks |

Nexus 和 FMOD 教程已于 2026-11-08 核对正文，详见下文。B 站视频仅登记页面及已见画面，未依据未经核对的旁白补充规则。

## 社区教程：复用原版声音与英雄技能事件命名

来源：Nexus `https://www.nexusmods.com/darkestdungeon/mods/593`，Seta nagato，2018-03-01，标题 `Tutorial - Implementing sounds to your skills (manually)`；2026-11-08 核对全文及 18 张正文原图（独立图库封面不在此范围）。证据等级为**社区资料**，不是新的游戏实测。它针对复用已有声音，区别于随附工程中新建事件／Bank的路线：已有事件仍需其所在Bank可用，然后将新职业技能期望路径映射到原有事件GUID。并非每次接入都要新建音频事件或复制原版Bank进Mod。

- 在 `Starting with loading the sound of the skill Dank Meme` 中，先用原版 `base.heroes.load_order.json` 查所需英雄Bank；示例复用 `secondary_banks/hero_vestal.bank`。不要凭显示名猜Bank归属。
- 在 `Adding the sound for the skill Dank Meme` 中，作者按职业ID与 `combat_skill` 的技能ID组成普通英雄技能事件路径 `event:/char/ally/<职业ID>_<技能ID>`，未命中分支追加 `_miss`。例子是 `event:/char/ally/meme_lord_dank_meme`。这是普通英雄技能接入的社区规则；模式后缀另由知识库编写者补充，见“不同模式使用不同技能音效”；反击、脚步、ActorDot与Spine时间轴等特殊调用不由本教程证明。
- 查得已有事件GUID后，用它覆盖新技能的期望事件；正常分支与 `_miss` 分别核对。作者在一条 `_miss` 说明里漏写示例后缀，不能复制该笔误，也不将其“治疗不会失败”的旁述升级为通用引擎规则。
- 在 `Doing the same for Mlg trick shot but with enemies sounds` 中，作者提醒：应取技能ID，不取 `.fx` 动画名；示例恰好同名只是偶合。怪物声音可能在共享Bank，不能由出现场景推定归属。作者曾用加载一批Bank兜底，本库不将它推荐为默认做法；只加载已定位的必要依赖，不采纳其加载成本可忽略的泛化说法。

社区教程展示了路径数组、`secondary_banks/hero_vestal.bank` 和普通／未命中两条映射。全零 GUID 只是待填写占位，不能作为可运行的静音配置。教程另展示从 `skeleton_arbalist_A.art.darkest` 的技能 `.id "crossbow_shot"` 查到目录中的 `event:/char/enemy/skeleton_arbalist_crossbow_shot` 及 `_miss`，用于给英雄复用怪物声音。这只证明该教程的来源查找案例，不把英雄侧 `ally` 目标路径改成 `enemy`，也不推广为所有怪物事件的命名规则。

教程末尾关于任填 `PublishedFileId` 的旧建议与现有知识库规则不一致，未采纳。音频资料只用于其覆盖到的音频机制，不覆盖专题24及本地化规则。原版Bank查表实例已在维护时读取 `DarkestDungeon\audio\base.heroes.load_order.json`，证实 `hero_vestal.bank` 路径；未凭文中对骷髅弩手的叙述认证当前所有版本的敌人Bank分配。

## FMOD 官方教程：制作概念、构建产物与游戏部署

来源：FMOD Studio User Manual **2.03.15（2026-09-21）**，2026-11-08 核对 Quick Start 和 Getting Events into Your Game 两章全文。这是FMOD版本限定的官方资料，不自动认证地牢的新版支持范围。

`Quick Start Tutorial` 的第5～16步演示创建事件、导入素材、建立音轨与multi instrument、加入播放列表及试听；multi instrument可以从列表随机选择素材。因此“多个路径映射同一事件GUID”不等于每次播放同一个采样。第17～29步演示参数和音高自动化；参数存在不代表地牢会为自定义参数赋值。第30～32步演示分配Bank、Build与默认 `Build/Desktop` 输出。这是通用教学示例，不能据其分配Master Bank的简化步骤要求地牢Mod替换主Bank。

`Getting Events into Your Game` 第8.1节明确：普通事件未分配Bank就不会因一次Build自动进入产物；8.1.1另有referenced event的默认随父事件入Bank规则，不把普通事件结论误写成没有例外。8.3区分当前平台Build、所有平台Build和单个Bank构建。

第 8.4 节：可自定构建输出目录，运行时用的是 `.bank` 而非工程文件。启用拆分构建还可能生成 `.assets.bank`／`.streams.bank`，只复制一份 `.bank` 可能缺资源。未核实地牢能否加载拆分产物，交付时先用已验证的构建方式。

同节区分主Bank的工程路由数据与 `.strings.bank` 的名称／路径／GUID查询信息；缺strings时可按GUID查找是FMOD通用说明，不等于地牢Mod要复制或覆盖自己的 `Master.bank`、`Master.strings.bank`。原版运行时已有的主Bank依赖不能随意替换。

同节说明Bank兼容性取决于Studio与Engine版本关系。地牢实际内置Engine版本及支持组合本次未查明，因此仍保留“1.06.07默认、非强制；不能保证任意新版兼容”的边界。FMOD可配置的构建输出路径与地牢游戏接入目录是两层规则：后者按知识库编写者确认必须使用 `audio\secondary_banks`。

## 单条音效混音与游戏音量总控的操作

**调单条声音：**在 Mixer 的 Routing 页选择自己的事件；若 Mixing Desk 未显示该事件，切换到 `Selected Buses` 视图，显示所选事件的通道条。确认推子当前控制的是 Volume，再调整该事件的音量并试听；0 dB 表示该级不增减音量。修改原版共享Group Bus会同时影响其下其他事件，调整自己这一条声音时应选择自己的事件。FMOD官方操作依据：`AUD-OP01`，Mixing 9.1.2、9.5。

**调整音色：**选择要处理的轨道或总线，在下方 Deck 查看其信号链，调整链中已有的EQ等效果参数并试听。信号从左向右经过效果，先后次序会改变结果；需要比较处理前后时，右键效果切换 `Bypass`。修改轨道影响该轨道，修改整个事件输出或共享总线会扩大处理范围。不要为地牢工程臆造固定EQ、压缩或响度数值。依据：`AUD-OP01`，Mixing 9.8。

**让声音跟随游戏音量设置：**

1. 在地牢随附工程中按 `Ctrl+2` 打开 Mixer（旧版快捷键），进入 Routing 页。
2. 找到一个原版同类事件，查看它所在的Group Bus及上级路由；制作英雄技能音效就参照同类英雄技能事件。
3. 在Routing树中，将自己的新事件拖到同一个既有Group Bus下面。不要只在Events浏览器移动文件夹；也不要只将事件加入某个Mixer View，后者只是视图组织，不改变游戏内行为。
4. 保留原版的上级控制关系。若检查发现相关总线使用VCA，还应参照原版既有归属；FMOD中可右键选择 `Assign to VCA`，或在VCAs页拖入已有VCA。这里只说明检查和操作方法，地牢各滑块实际控制的总线／VCA名称尚无完整核对表，不能自己新建同名对象就认定已接上游戏控制。
5. 保存后重新构建自有Bank，按前述流程部署到 `audio/secondary_banks` 并核对加载表。该步骤沿用地牢随附教程的接入方式，不要求替换游戏Master Bank。

地牢随附教程02直接说明Mixer位置关系到声音是否服从游戏音量滑块；`AUD-OP01`的Mixing 9.1.1、9.1.2、9.2、9.6补充拖动路由、视图与VCA操作。不要把FMOD里的Master Bus、单个事件的音量推子、游戏设置中的总音量滑块混为同一对象；调低单个事件不会自动建立游戏控制关系。新建Group Bus／VCA也不会自行让地牢代码控制它。

**接入排查建议：**以同一条音效比较游戏音效分类滑块及总音量滑块调低、调到零和恢复后的变化；若只有原声变化，优先比对自制事件与原版同类事件的路由及既有VCA归属。若带混响Send，还要检查Return Bus的去向，避免复制信号走到受控分组之外。FMOD的Send会复制信号，前级Send可能不受后级推子／Mute影响；只看主路径不足以排除尾音残留。依据：`AUD-OP01`，Mixing 9.3、9.7。这是排查步骤，不是实测结果。

本节现代界面操作参考 FMOD Studio 2.04.00，不据此认证该版本构建的 Bank 与游戏兼容。旧工程仍以 1.06.07 为参考版本，实际兼容范围待核。


## 扎营技能与道具使用音效的事件路径（AUD-CAMP-ITEM-01）

本节记录扎营技能与道具使用音效的事件路径及适用边界。原版音频工程的事件文件夹链与技能／物品 ID 可作配置对照；本轮未进行实机播放验证。

| 调用对象 | `event_id` 格式 | ID 来源与原版对应 |
|---|---|---|
| 扎营技能 | `event:/camp/skill/<扎营技能ID>` | `raid\camping\*.camping_skills.json` 的技能 `id`；`encourage`、`pep_talk`、`sanctuary` 与工程事件逐一对应 |
| 道具使用 | `event:/general/items/<物品ID>` | `inventory\*.inventory.items.darkest` 的 `.id`；`bandage`、`holy_water`、`antivenom` 与工程事件逐一对应 |

FMOD 映射配置使用完整事件路径：扎营技能为 `event:/camp/skill/<扎营技能ID>`，道具使用为 `event:/general/items/<物品ID>`。扎营路径不额外拼英雄职业 ID，道具路径不额外拼 `supply` 等物品类型；不要套用战斗技能的 `event:/char/ally/<职业ID>_<技能ID>` 结构，也不要以 Effect ID 或 `.fx` 名替代技能／物品 ID。上述路径规则不单独确定精确播放时机或所有特殊道具分支。

接入仍使用 `audio\<自有前缀>.campaign.guid_overrides.json` 的 `event_guid_overrides`，每项填写游戏期望的 `event_id` 和真实新事件 `guid_override`；新事件自身在 FMOD 中的文件夹可以不同。Bank 放 `audio\secondary_banks`，由配套 `.campaign.load_order.json` 加载；不要改原版事件或部署自制 Master Bank。继续沿用专题前述已确认的 GUID／Bank 构建与部署规则。

已核对的三个扎营事件共用一条既有输出总线，三个物品事件共用另一条。制作时应参照原工程同类事件的既有路由。新建同名总线不能证明已经接入游戏音量控制。

**边界：**静态核对不涵盖实际播放、声音重叠、音量调节或事件缺失时的行为，也未覆盖所有物品类型、奇物交互、消耗失败和治疗派生事件。普通物品路径不能推导 `_miss` 等后缀。
