# `crit:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄/怪物通用 Header；具体限制见各字段。
- **用途**：定义攻击技能暴击时附加调用的 Effect。
- **官方实例分布**：英雄 20 次字段出现、怪物 11 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.effects` | Effect ID；至多 4 个字符串，每个最多 64 字符 | 英雄/怪物通用；具体限制见各字段。 | 单位使用攻击技能并造成暴击时调用所列 Effect。普通攻击中，先按 AWR、普通 queue false、queue true 分层；同层技能和攻击类饰品 Trigger 先于暴击特效。第 305 条直接对照的是饰品攻击 Trigger，并未逐项测试近战、远程、击杀等入口。英雄反击暴击时，Info 暴击特效的 AWR 也有效；两层普通 queue 各自晚于同层反击技能本体（迂回表第 305 条）。英雄调用时默认 target 是当前技能目标，可以正常指向敌方；迂回表 P800 的自身目标及不能指向敌方说法已由知识库编写者2026-11-03纠正。本次目标结论不推广到饰品 Trigger、怪物同名 Header 或全部特殊 target 参数。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.is_valid_effects_target` | 布尔值：`true` 或 `false` | 英雄/怪物通用；具体限制见各字段。 | 暴击附加 Effect 的目标资格。水晶尸体设为 `false`；它与技能能否暴击、暴击能否减压是不同的配置。尚不清楚逐个 Effect 的筛选范围。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.info.darkest:2`

```darkest
crit: .effects "on_crit_dmgmarked"
```

`DarkestDungeon\dlc\735730_color_of_madness\monsters\corpse_crystal\corpse_crystal_A\corpse_crystal_A.info.darkest:15`

```darkest
crit: .is_valid_effects_target false
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
