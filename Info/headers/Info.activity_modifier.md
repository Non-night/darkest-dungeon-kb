# `activity_modifier:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄特有。
- **用途**：覆盖英雄可参与的城镇活动和减压量。
- **官方实例分布**：英雄 3 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.override_valid_activity_ids` | 城镇活动 ID；至多 10 个字符串，每个最多 64 字符 | 英雄特有。 | 城镇活动名称，如祈祷、喝酒，也包括怪癖锁定、怪癖移除和疾病治疗。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.override_stress_removal_amount_low` | 一个数值（苦修者例为 100） | 英雄特有。 | 覆盖城镇活动的减压下限。苦修者的上下限都写 `100`；可用活动另见 `.override_valid_activity_ids`。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.override_stress_removal_amount_high` | 怪异存储方式，与.override_stress_removal_amount_low覆盖相同存储单元 | 英雄特有。 | 覆盖城镇活动的减压上限，与 `.override_stress_removal_amount_low` 一起使用。苦修者上下限均为 100。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\heroes\flagellant\flagellant.info.darkest:58`

```darkest
activity_modifier: .override_valid_activity_ids flagellation treatment disease_treatment .override_stress_removal_amount_low 100 .override_stress_removal_amount_high 100
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
