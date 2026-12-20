# `battle_backdrop:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物参与战斗时使用的战斗背景。
- **官方实例分布**：怪物 33 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.background_name` | 一个字符串，最多 64 字符 | 怪物特有。 | 战斗背景资源名。狂信者用 `fanatic`，另以 `.animation` 选择其动画。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.animation` | 一个字符串，最多 64 字符 | 怪物特有。 | 该战斗背景播放的动画名。如 `fanatic` 对应 `fanatical_animation`，不是怪物技能动画。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.isFlat` | 布尔值：`true` 或 `false` | 怪物特有。 | 背景的平面显示开关，注意字段中的大写 F。狂信者的动画背景设为 `False`，两种值的透视与层次差异未核实。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\fanatic\fanatic_A\fanatic_A.info.darkest:18`

```darkest
battle_backdrop: .background_name "fanatic" .animation "fanatical_animation" .isFlat False
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
