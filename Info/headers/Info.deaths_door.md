# `deaths_door:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：英雄特有。
- **用途**：定义英雄进入死门、离开死门及心脏病恢复时的 Buff/Effect。
- **官方实例分布**：英雄 62 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.buffs` | Buff ID；至多 8 个字符串，每个最多 64 字符 | 英雄特有。 | 正常进入死门时获得的 Buff，不是进入 Effect。最大生命减益把当前生命压到 0 时不给此项，见专题 53。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.recovery_buffs` | Buff ID；至多 8 个字符串，每个最多 64 字符 | 英雄特有。 | 通常从普通死门恢复到正生命时获得，取代进入时的 Buff。未清除心衰恢复减益时优先使用心衰恢复项；扣生命上限归零另有异常叠加，见专题 53、67。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.recovery_heart_attack_buffs` | Buff ID；至多 8 个字符串，每个最多 64 字符 | 英雄特有。 | 心衰后从死门恢复到正生命时获得。未清除时即使随后因普通伤害进死门，恢复时仍优先用本项；常规流程不叠层，扣上限归零例外，见专题 53、67。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.enter_effects` | Effect ID；至多 8 个字符串，每个最多 64 字符 | 英雄特有。 | 通常进死门时调用的 Effect 列表。苦修者用 `flagellant_death_door_enter`。因扣减最大生命直接归零不触发；持续的死门 Buff 写在 `.buffs`。 | 静态字段表、配置释义、专题 31、53；整合版 Effects!D65、Buff Rules!E84:F84。游戏本体/官方 DLC 实例 |
| `.enter_effect_round_cooldown` | 一个数字 | 英雄特有。 | 再次触发进死门 Effect 的轮次冷却。苦修者设为 1，约束的是 `.enter_effects`，不是死门状态的持续时间。 | 静态字段表、据字段和实例推断、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\445700_musketeer\heroes\musketeer\musketeer.info.darkest:52`

```darkest
deaths_door: .buffs deathsdoorACCDebuff deathsdoorDMGLowDebuff deathsdoorDMGHighDebuff deathsdoorSPDDebuff deathsdoorSRDebuff .recovery_buffs mortalityACCDebuff mortalityDMGLowDebuff mortalityDMGHighDebuff mortalitySPDDebuff mortalitySRDebuff .recovery_heart_attack_buffs heartattackACCDebuff heartattackDMGLowDebuff heartattackDMGHighDebuff heartattackSPDDebuff heartattackSRDebuff
```

`DarkestDungeon\dlc\580100_crimson_court\features\flagellant\heroes\flagellant\flagellant.info.darkest:53`

```darkest
deaths_door: .buffs FdeathsdoorACCbuff FdeathsdoorDMGLowBuff FdeathsdoorDMGHighBuff FdeathsdoorSPDBuff FdeathsdoorSTUNRESISTBuff FdeathsdoorBLIGHTRESISTBuff FdeathsdoorBLEEDRESISTBuff FdeathsdoorDEBUFFRESISTBuff .recovery_buffs .recovery_heart_attack_buffs heartattackACCDebuff heartattackDMGLowDebuff heartattackDMGHighDebuff heartattackSPDDebuff heartattackSRDebuff .enter_effects flagellant_death_door_enter .enter_effect_round_cooldown 1
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
