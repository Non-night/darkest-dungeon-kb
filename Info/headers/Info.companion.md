# `companion:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物伴生单位、每回合治疗和常驻 Buff。
- **官方实例分布**：怪物 18 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.monster_class` | 一个字符串，最多 64 字符 | 怪物特有。 | 指定伴生关系关联的怪物。`drowned_anchor_A` 用 `drowned_captain`，另配 `.buffs` 和 `.heal_per_turn_percent`。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.heal_per_turn_percent` | 一个数字，支持小数及百分号 | 怪物特有。 | 伴生机制的每回合治疗比例。空锚示例为 0；单凭这一行不能确认非零治疗的时点或计算基数。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |
| `.buffs` | Buff ID；至多 8 个字符串，每个最多 64 字符 | 怪物特有。 | 伴生关系使用的 Buff ID 列表。船锚为 `drowned_captain` 列出防御和多种抗性 Buff。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\monsters\drowned_anchor\drowned_anchor_A\drowned_anchor_A.info.darkest:13`

```darkest
companion: .monster_class drowned_captain .buffs drowned_captain_buff_PROT drowned_captain_buff_stun_resist drowned_captain_buff_blight_resist drowned_captain_buff_bleed_resist .heal_per_turn_percent 0.00
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
