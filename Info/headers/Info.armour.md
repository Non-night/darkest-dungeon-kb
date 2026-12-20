# `armour:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄特有。
- **用途**：定义英雄各级护甲数据。
- **官方实例分布**：英雄 880 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.name` | 一个字符串，最多 64 字符 | 英雄特有。 | 知识库编写者2026-10-28明确：英雄武器／护甲名称的本地化Entry ID直接取Info中对应weapon:／armour:的.name字符串，必须完全一致，不固定拼接职业ID。weapon: .name "example_weapon_0" 对应Entry ID就是example_weapon_0；example 在该例不是职业ID，不得替换为真实职业ID_weapon_0。原版 `<hero_id>_weapon_<level>` 或 `<hero_id>_armour_<level>` 只是.name常用命名，不是引擎强制拼接规则。通用格式应写 `<weapon.name>`／`<armour.name>`；不改变图标路径或升级等级规则。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.def` | 一个数字，支持小数及百分号 | 英雄特有。 | 本级护甲提供的闪避，不是防御减伤。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.prot` | 一个数字，支持小数及百分号 | 英雄特有。 | 本级护甲提供的防御（PROT）。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.hp` | 一个数字，支持小数及百分号 | 英雄特有。 | 本级护甲提供的最大生命，不是英雄当前剩余生命。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.spd` | 一个数字，支持小数及百分号 | 英雄特有。 | 本级护甲提供的速度。即便此处为 0，武器仍可提供速度。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.icon` | 一个字符串，最多 64 字符 | 英雄特有。 | 直接填写装备 PNG 文件名；对应英雄职业目录 `heroes/<hero_id>/icons_equip/<文件名>`。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.upgradeRequirementCode` | 一个字符 | 英雄特有。 | 对应 `<英雄ID>.armour` 升级树的节点 `code`。原版初始护甲不写本字段；其后四档依次写 `0`、`1`、`2`、`3`。这里用的是购买节点编号，不是技能的 `.level`。 | 静态字段表、原版及官方 DLC 20 个职业的 Info 与对应树逐档一致、专题 26、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.art.darkest:9`

```darkest
armour: .name "musketeer_armour_0" .icon "eqp_armour_0.png"
```

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.info.darkest:8`

```darkest
armour: .name "musketeer_armour_0" .def 0% .prot 0 .hp 27 .spd 0
```

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.info.darkest:9`

```darkest
armour: .name "musketeer_armour_1" .def 5% .prot 0 .hp 32 .spd 0 .upgradeRequirementCode 0
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
