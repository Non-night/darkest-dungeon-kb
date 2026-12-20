# `spawn:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物生成时或波次生成时调用的 Effect。
- **官方实例分布**：怪物 27 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.effects` | 每行理论上限 4 个 ID，通常写 1–2 个以减少截断。单个名称至多 31 字符，空格计入、语法外侧引号不计。见专题 65。 | 怪物特有。 | 怪物生成时调用 Effect；多个 spawn Header 按从上到下执行，同一列表按从左到右执行。怪物是施术者；即使怪物在序列中死亡，后续普通 Effect 仍会继续被调用。死亡不等于后续列表项未调用：例如自灭 a 后，召唤/set 的 b 仍被调用。若 .target 映射到死而不僵的单位，须显式写 .can_apply_on_death true 和 .can_apply_on_corpse true 才通过检查。后续对正常存活单位的治疗 c 仍可生效。详见专题 28。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.wave_effects` | Effect ID；至多 4 个字符串，每个最多 64 字符 | 怪物特有。 | 波次生成时调用的 Effect 列表。农场怪物示例引用 `farmer_spawn_speed_buff_A`；不要把它与普通生成的 `.effects` 当作同一列表。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\702540_shieldbreaker\monsters\snake_cobra\snake_cobra_A\snake_cobra_A.info.darkest:13`

```darkest
spawn: .effects Stealth2 StealthedCrit
```

`DarkestDungeon\dlc\735730_color_of_madness\monsters\farmer\farmer_A\farmer_A.info.darkest:16`

```darkest
spawn: .wave_effects farmer_spawn_speed_buff_A
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
