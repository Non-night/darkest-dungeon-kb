# `life_time:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。
- **用途**：定义怪物实体的存活轮次限制和掉落检查；英雄职业 Mod 中仅用于 corpse 等特殊怪物实体。
- **官方实例分布**：怪物 24 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.alive_round_limit` | 一个数字 | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 存活轮数上限。表中还记录：只剩带此限制的同种怪物时会立即死亡并结束战斗；未设此项的单位可以继续维持战斗。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B24:D26、游戏本体/官方 DLC 实例 |
| `.does_check_for_loot` | 布尔值：`true` 或 `false` | 怪物定义专用；英雄职业 Mod 中仅用于 `corpse` 等特殊怪物实体，不属于普通英雄字段。 | 由 `life_time` 到期死亡时是否检查战利品。水晶尸体写 `false`。这不是 `life_link` 连带死亡掉落开关；省略时的默认值未确认。 | 静态字段表、原表释义及原版对照、整合表 Death Class & Life Time!B27:D27、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\735730_color_of_madness\monsters\corpse_crystal\corpse_crystal_A\corpse_crystal_A.info.darkest:12`

```darkest
life_time: .alive_round_limit 3 .does_check_for_loot false
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
