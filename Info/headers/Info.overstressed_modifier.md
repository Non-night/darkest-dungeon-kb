# `overstressed_modifier:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄特有。
- **用途**：覆盖英雄爆压时可抽取的美德/折磨及概率。
- **官方实例分布**：英雄 2 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.override_trait_type_ids` | 美德或折磨类型 ID；至多 8 个字符串，每个最多 64 字符 | 英雄特有。 | 美德或折磨类型的名称，支持自定义类型。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.override_trait_type_chances` | 至多 8 个数值，支持小数；与对应列表逐项配对 | 英雄特有。 | 与 `.override_trait_type_ids` 顺序配对的爆压结果权重。苦修者仅列 `berserk` 和 `1.0`；不是必须填八项。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\heroes\flagellant\flagellant.info.darkest:57`

```darkest
overstressed_modifier: .override_trait_type_ids berserk .override_trait_type_chances 1.0
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
