# `additional_effect:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：共用字段表中登记；下列饰品 Trigger 行为由怪物侧测试确认。
- **用途**：怪物作为攻击者或目标时，影响英雄饰品 Trigger 的资格。关闭 target 阻止击杀类，不是免疫所有饰品效果。
- **官方实例分布**：怪物 22 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.is_valid_trinket_target` | 布尔值：`true` 或 `false` | 共用字段表中登记；下列饰品 Trigger 行为由怪物侧测试确认。 | 第 297 条实测，怪物设为 `false` 时阻止三种饰品击杀 Trigger；攻击、近战、远程、攻击暴击、反击及两种佩戴者阵亡 Trigger 仍可执行。普通、大尸体 A–D 和水晶尸体 A–C 均设为 false，水晶 D 未写。击杀尸体曾有触发观察，原配置不明，原版普通尸体待测。不是 Buff 附魔开关。 | 静态字段表、历史实测、迂回表第 297 条 P5415–5434；专题 48、85 D297（12 份 Info）、游戏本体/官方 DLC 实例 |
| `.is_valid_trinket_attacker` | 布尔值：`true` 或 `false` | 共用字段表中登记；下列饰品 Trigger 行为由怪物侧测试确认。 | 怪物攻击英雄时，设为 `false` 仍可触发英雄的饰品受击效果，不能据此禁用受击 Trigger。原文总述与名单不一致，具体拦截对象未明。 普通、大尸体 A–D 及水晶尸体 A–C 同时关闭两项，不能用来单独判断本字段，水晶 D 未写。 | 静态字段表、历史实测、迂回表第 297 条 P5426–5434；专题 48 D297（12 份 Info）、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\735730_color_of_madness\monsters\corpse_crystal\corpse_crystal_A\corpse_crystal_A.info.darkest:14`

```darkest
additional_effect: .is_valid_trinket_target false .is_valid_trinket_attacker false
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
