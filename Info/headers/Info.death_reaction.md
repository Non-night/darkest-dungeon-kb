# `death_reaction:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄/怪物通用 Header；具体限制见各字段。
- **用途**：定义死亡时对友方、敌方触发的 Effect。
- **官方实例分布**：英雄 6 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.target_allies` | 布尔值：`true` 或 `false` | 英雄/怪物通用；具体限制见各字段。 | 死亡反馈是否以友方为目标。苦修者写 `true`，配合 `.target_enemies false` 调用 `Flag Last Gift`。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.target_enemies` | 布尔值：`true` 或 `false` | 英雄/怪物通用；具体限制见各字段。 | 死亡反馈是否以敌方为目标。与 `.target_allies` 分别配置；最终作用单位还取决于 Effect 的 `.target`。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.effects` | Effect ID；至多 4 个字符串，每个最多 64 字符 | 英雄/怪物通用；具体限制见各字段。 | 单位死亡时调用的 Effect ID 列表。先看同一 Header 的友敌开关，再看 Effect 的目标。与怪物 skill_reaction: 的 .was_killed_ 系列分开，后者可指定击杀英雄、全体英雄或其他怪物。开场延后输出的案例见专题 28。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\heroes\flagellant\flagellant.info.darkest:60`

```darkest
death_reaction: .target_allies true .target_enemies false .effects "Flag Last Gift"
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
