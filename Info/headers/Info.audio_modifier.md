# `audio_modifier:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物战斗音频强度、变体和环境音参数。
- **官方实例分布**：怪物 29 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.intensity` | 一个数字，支持小数及百分号 | 怪物特有。 | 本场战斗的音频强度参数。`ancestor_big_D` 写 `2`，不直接等于音量倍数。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |
| `.variation_count` | 一个数字 | 怪物特有。 | 音频变体数。庭院 `body_average_A` 写 `3`；各变体的选取规则未注明。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |
| `.ambience_parameter_ids` | 环境音参数 ID；至多 4 个字符串，每个最多 64 字符 | 怪物特有。 | 环境音参数名列表，与 `.ambience_parameter_values` 按顺序对应。男爵示例为 `crowd`。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.ambience_parameter_values` | 至多 4 个数值，支持小数；与对应列表逐项配对 | 怪物特有。 | 环境音参数值列表。男爵给 `crowd` 配 `1.0`，一个参数就只写一项。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\monsters\ancestor_big\ancestor_big_D\ancestor_big_D.art.darkest:8`

```darkest
audio_modifier: .intensity 2
```

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\body_average\body_average_A\body_average_A.art.darkest:2`

```darkest
audio_modifier: .variation_count 3
```

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\baron\baron_A\baron_A.art.darkest:10`

```darkest
audio_modifier: .ambience_parameter_ids crowd .ambience_parameter_values 1.0
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
