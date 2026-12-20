# Inui DD Mod Loader 第三方扩展

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

## 来源与适用范围

这里是 InuiDame 的 **DD Mod Loader 第三方扩展区**。以下用法以插件实际启用为前提，不改写原版 Info、Effect 或 Buff 规则。依据是上游发布说明与使用文档，检查器只做静态校验和启用检测，不代表本库实机验证了插件行为。

- [2026.12.19.1 发布说明](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases/tag/2026.12.19.1)与同一提交的[预制功能说明](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/blob/99e2f82077afccca6078b32913bbbb5d80fb4860/docs/12-built-in-features.md)（文档日期 2026-12-12）、[README](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/blob/99e2f82077afccca6078b32913bbbb5d80fb4860/README.md)。文档记载某插件和安装包实际包含、运行中启用该插件是三件事。
- [0.26（页面标题 0.26fix3）](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases/tag/0.26) 已加入英雄光环和升级 Buff，并修复一项高等级房间切换闪退。[标题 2026.12.12.1、标签 2026.12.5.17](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases/tag/2026.12.5.17) 说明移除了英雄等级上限扩展。2026.12.19.1 的发布说明新增 GUI 排序和风险、联网提示，不是上述两个字段首次出现的版本。
- 游戏版本另计。英雄光环文档给出的 Steam 64 位基准 SHA-1 前缀 `9db2d73b…` 与本库核对的 Win64 Build 28385 样本一致；不能把加载器的日期版号当成游戏 Build，也不能据此确认其他游戏构建或旧插件均兼容。

历史资料：`0.25` 发布页标题为 `0.25fix1`，以下两份固定文档来自后续 `0.25fix2` 修订。

- [0.25 发布说明](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/releases/tag/0.25)
- [预制功能说明固定快照](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/blob/52e8e67856a4fb93cfda08f04b0f3de588785d57/%E9%A2%84%E5%88%B6%E5%8A%9F%E8%83%BD%E8%AF%B4%E6%98%8E%20Built-in%20Features.txt)
- [加载器 README 固定快照](https://github.com/InuiDame/Darkest-Dungeon-DLL-Mod-Loader/blob/52e8e67856a4fb93cfda08f04b0f3de588785d57/README.md)

## 扩展语法与启用检测

| 预制插件 | 本知识库 Python 检查器适配的字段 |
|---|---|
| `buff_icon` | Buff 的字符串 `buff_icon`。 |
| `dd_immune` | 英雄或怪物 Info 的 `immune:`。Buff 的 `immune_kill`、`immune_control`、`immune_capture` 布尔字段。 |
| `custom_type_effects` | Buff 和饰品接受 `<type>_type_additional_effect_ids` 或 `<type>_type_additional_effects`，值为 Effect ID 字符串或其数组。实际触发还受该插件配置的 `blocked_types` 影响。 |
| `level_up_buff` | 英雄职业 Info 顶层 `level_up_buff:`；精确等级、补足份数和升级叠加见下节。不是提升等级上限。 |
| `hero_aura` | 英雄职业 Info 的 `battle_modifier:` 下仅两个光环参数，默认目标都在英雄侧。怪物的原版光环不依赖它。 |
| `hero_level_cap`（历史兼容） | 旧插件独立生效时才识别英雄 Info 的 `level_cap:`，支持裸整数、`.max`、`.cap`，该插件把值夹到 1～20。新版 `level_up_buff` 不替代它。 |

Python 检查器按插件独立判断。仅在目标安装对应的运行中游戏进程已加载同目录代理 DLL、对应预制插件 DLL，并取得本次启动的有效成功记录时，才开放该插件的扩展语法。无法确认时保留原版规则，明确依赖该插件的写法报错。具体日志判据与覆盖范围见[检查器说明](../tools/local_mod_syntax_checker/README.md#inui-ddmodloader-扩展)。

预制目录 `mods/DD Mod Lib` 优先加载，其中同名 DLL 加载成功后，其他目录的副本才会被排除。普通 DLL 的 GUI 勾选、安装目录、主菜单版本号及其他插件的成功日志均不能替代对应插件的启用证据。静态校验通过也不证明某条规则已经触发。DDCore 的新协议仍属上游开发中的接口，不把它的服务名或动态注册项列入原版语法。

## level_up_buff：英雄升级与刷新补足

英雄职业文件 `heroes/<职业>/<职业>.info.darkest` 顶层直接写 `level_up_buff:`。职业名取目录名，比较时不区分大小写。Buff 先在 `shared/buffs/*.buffs.json` 中定义；改完要重启。下列只是引用示例，须另备对应 Buff：

```darkest
level_up_buff: .id "example_a" "example_b" .level 2 .level 4 .source bsrc_town_event .stack false
level_up_buff: .id "example_c" .level 3 .stack true .id "example_d" .level 6
```

- `.id` 后可以跟多个 ID，共享本组选项；再遇 `.id` 开下一组。单项也可裸写 `level_up_buff: example_a`。同一文件同 ID 多次出现是多条规则，不是后行覆盖前行。跨来源同职业同 ID 按本地 Mod、工坊 Mod、本体的顺序优先，同一来源内保留重复。
- `.level` 可重复，1～20 **精确匹配**；例中 A、B 在 2 或 4 级匹配，不是从 2 级起每级匹配。省略则不按等级筛选。允许写 7 不代表英雄能升到 7 级。匹配说明何时添加，不表示离开该等级就移除已有 Buff。
- `.stack` 省略或写 `false` 时，刷新技能（如读档、进城、任务结束、部分界面操作）按当前等级命中的同 ID 规则条数计算目标份数，按 Buff ID 哈希核对已有份数并补齐缺额。已满级也可补；反复刷新不无限叠层。写 `true` 只在真正升级且匹配时追加。显式值只能是 `true` / `false`。
- 插件施加时把持续时间设为 `-1`；`.source` 默认 `bsrc_town_event`，接受来源枚举名（可省 `bsrc_`，不分大小写）或 0～33；`.sourcedata` 为整数，默认 0。未知选项或数值越界会使整行被跳过。永久持续与来源清理是两件事：上游说明 `bsrc_town_event`、`bsrc_district`、`bsrc_vampire` 随存档且回城不清；默认事件源无状态栏图标。`bsrc_town` 可显示图标，但回城会清，补足模式需等下次刷新。
- `DDModLoader/log/level_up_buff.log` 中没有规则、安装成功并列出规则和职业数量、实际添加了 Buff 是不同阶段。先确认安装，再核对等级、来源和添加记录，不靠有无图标推断。

## hero_aura：英雄职业光环

只在 `hero_aura` 生效时把下列两个参数用于英雄职业 Info。两项可同写，或各自带 `battle_modifier:` 分行。每项 1～8 个 Buff ID，带空格的 ID 用双引号。文件位置、职业名、Buff 定义和重启要求同上。下例不是完整 Buff 定义：

```darkest
battle_modifier: .living_other_enemy_buffs "example_others" .living_hero_buff_instance_ids "example_all"
```

| 英雄发起的字段 | 默认作用对象 | `DDModLoader/cfg/hero_aura.cfg` |
|---|---|---|
| `.living_other_enemy_buffs` | 其他存活英雄，不含本人 | `friendly_target=heroes`；`include_self=1` 时也包含本人，默认 0 |
| `.living_hero_buff_instance_ids` | 全部存活英雄，包含本人 | `hostile_target=heroes`；不能仅凭名称或敌我镜像推成怪物 |

两个目标配置可分别改为 `monsters`。战斗内以 `battle_modifier` 来源施加，按 Buff ID 哈希与来源 25 去重；每回合刷新不会凭空多叠一层。`enabled=0` 或无英雄光环参数时不上线；`tray_icons=0` 只关图标。更改配置需重启。`hero_aura.log` 中读到职业配置不等于安装成功，安装成功也不等于已对某个目标施加。

在 `heroes/<职业>/ui/` 下放 24×24 的 `<职业>.tray_battle_modifier_buff.png`、`<职业>.tray_battle_modifier_debuff.png` 和 `<职业>.skill_overlay_battle_modifier.png`。缺图影响对应显示，不等于 Buff 失效。

## 其他预制功能的使用边界

- `buff_icon` 扫描 `shared/buffs/` 及子目录的 `*.buffs.json`。对有字符串 ID 的 Buff 单独换图，空字符串视为未配置，不改提示模板。`overlays/` 下默认先找带 `tray_` 前缀的图，再找原名；子目录写完整相对名称。它不能替换守护、潜行、死门等独立状态图标。
- `custom_type_effects` 的类型名匹配忽略大小写及首尾空白，Effect ID 区分大小写。Buff 路径要求当前 Buff 实际生效，饰品路径按已装备的饰品 ID 匹配，两个装备位分别计算。
- `custom_type_effects` 按技能 `.type` 而非是否攻击筛选；同字段重复的 Effect ID 只追加一次，之后仍走命中、暴击和队列。`DDModLoader/cfg/CustomTypeEffects.cfg` 的 `blocked_types` 默认屏蔽 `teleport`、`melee`、`ranged`、`move`。显式写键会替换默认集合，重复行取并集，空值可取消屏蔽。静态引用可解析不保证本次会追加。
- `dd_immune` 的 Info 规则支持裸写 `kill`、`control`、`capture`，或使用点前缀配合 `true`、`false`、`1`、`0`。旧写法 `// DD_IMMUNE: kill` 仍可被插件识别，不能当普通注释忽略。同一文件按行顺序更新，显式关闭可清除先前设置。职业与 Buff 免疫取并集，Buff 路径默认看条目存在，不等同于普通 Rule 已生效。三类分别拦截击杀（包括 `.kill_enemy_types`）、控制、捕获（含移出队伍）；不连带取消同一 Effect 的其他字段。控制免疫只针对 `.control`，不阻止 `.uncontrol`、眩晕、迟缓或定身。它不改变敌方选目标或重复施放条件。
- `DeathBlowCap.cfg` 和 `ProtectionCap.cfg` 是整份安装共用的配置，不随单个 Mod 切换。上游区分安装默认值（死抗 0.87、保护 0.80）与删除保护配置后重新生成的 0.95；查实际配置，不将其写为原版数值变更。

## 0.25 英雄等级上限与配套资源

以下为 `0.25` 系列的历史兼容资料。后续上游已移除英雄等级上限预制功能；只有旧 `hero_level_cap` 插件独立确认生效时，才按其规则识别 `level_cap:`。`level_up_buff` 不提供该功能。

`hero_level_cap` 从英雄的 `heroes/<英雄>/<英雄>.info.darkest` 读取 `level_cap:`。部署说明称安装包提供 7～10 级的名册图标及中英称号。英雄详情页通过 `str_resolve_<等级>` 查找称号，使用 `.loc2` 的语言需要相应编译资源。等级、XP 和显示资源应分别核对。

文档说明安装器将 `campaign/roster/roster.variables.json` 的 `resolve_level_thresholds` 补到 8 项，末项 `60` 对应 7 级。插件可按最后一段经验步长继续外推，UI 可计算到的最高等级受阈值表长度限制。若 7 级以上面板显示仍有问题，同时检查阈值表和 `res<N>` 名册底图。修改职业配置后需要重启游戏。

## 0.25 等级上限与 max_resource_entries 兼容性

上游报告，大量 Mod 环境中调高 `shared/resource_manager.setup` 的 `max_resource_entries`，曾可能与旧实现的启动阶段 Mod 扫描冲突。典型表现是启动约一秒后闪退，`app.log` 停在 `Post-crash check saved timestamp`。0.25 将等级上限插件的扫描与补丁工作移到工作线程，据上游说明修复了此冲突。该修复属于 `hero_level_cap` 的版本变更。

## 0.25 实验性 SpineFix

SpineFix 处理当前 Sprite 的 Spine 2.1 `.skel`，支持 `attachment` 时间线切片显隐、`drawOrder` 时间线层级变更和按 slot 切换混合模式。部分资源的 `drawOrder` 效果仍可能与编辑器不同。slot 末尾 `additive` 字节的插件约定为 `0` 正常、`1` 加法、`2` 正片叠底、`3` 滤色。

配置位于游戏根目录的 `DDModLoader/cfg/SpineFix.cfg`，修改后需重启。`repair_timelines` 可设 `0` 关闭、`1` 修补（默认）、`2` 只记录差异。`blend_modes` 控制混合模式。上游说明 SpineFix 和 SpineCompat 使用同一渲染 Hook，两者不要同时安装。功能限于插件适配的游戏构建。
