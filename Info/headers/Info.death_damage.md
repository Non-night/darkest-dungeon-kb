# `death_damage:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物死亡时对指定基础 class 造成的伤害。
- **官方实例分布**：怪物 2 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.target_base_class_id` | 一个字符串，最多 64 字符 | 怪物特有。 | 本怪物死亡时承受联动伤害的怪物大类。原版有缺陷的复制体指定 `ancestor_small`，不是把伤害施加给击杀者。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |
| `.target_damage` | 一个数字，支持小数及百分号 | 怪物特有。 | 按 `.target_base_class_id` 指定对象的死亡联动伤害量。`ancestor_flawed_D` 示例每次为 1。 | 静态字段表、配置释义、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\monsters\ancestor_flawed\ancestor_flawed_D\ancestor_flawed_D.info.darkest:13`

```darkest
death_damage: .target_base_class_id ancestor_small .target_damage 1
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
