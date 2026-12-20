# `controller:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义控制者的每回合压力代价及解除控制时的 Effect。
- **官方实例分布**：怪物 3 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.stress_per_controlled_turn` | 一个数字，支持小数及百分号 | 怪物特有。 | 控制持续期间每个受控回合的压力数值。海妖 A 写 `10`，不要当成控制成功率。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |
| `.uncontrol_effects` | Effect ID；至多 4 个字符串，每个最多 64 字符 | 怪物特有。 | 解除控制时调用的 Effect 列表。与捕获释放 `captor_full: .release_effects` 分开；官方示例未见具体目标映射。 | 静态字段表、静态字段；运行边界未确认、局外人 Info 词条表 Sheet2 对应字段行 |

## 官方实例

`DarkestDungeon\monsters\siren\siren_A\siren_A.info.darkest:14`

```darkest
controller: .stress_per_controlled_turn 10
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
