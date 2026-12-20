# `life_link:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：被绑定怪物死亡时让本怪物连带死亡；不等于共享生命。连带死亡例外和板凳掉落见专题 10。
- **官方实例分布**：怪物 186 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.base_class` | 一个字符串，最多 64 字符 | 怪物特有。 | 指定被绑定怪物的大类。该对象正常死亡时，写有 `life_link` 的怪物连带死亡；`.kill`、`.kill_enemy_types`、最大生命降至零后经治疗复位致死不触发联动。 | 静态字段表、历史实测、迂回表第 161、162 条；专题 10、游戏本体/官方 DLC 实例 |
| `.class` | 一个字符串，最多 64 字符 | 怪物特有。 | 按具体怪物小类指定绑定对象的候选字段。原版已核实的生命联动用 `.base_class`；两者同时写的优先级未明。 | 静态字段表、静态字段；运行边界未确认、局外人 Info 词条表 Sheet2 第 75 行 |
| `.does_spawn_loot` | 布尔值：`true` 或 `false` | 怪物特有。 | 是否在连带死亡时生成掉落。先知板凳写 `false`：先杀先知时不掉板凳战利品，单独先杀板凳仍可掉 `PEW`。 | 静态字段表、原版配置与知识库编写者观察推导、专题 10、游戏本体/官方 DLC 实例 |
| `.is_death_class_valid` | 布尔值：`true` 或 `false` | 怪物特有。 | 连带死亡与 `death_class` 的关联开关。未找到官方实例，不能据名称决定连带死亡时是否变身或是否留尸。 | 静态字段表、静态字段；运行边界未确认、局外人 Info 词条表中该字段行 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\body_average\body_average_A\body_average_A.info.darkest:9`

```darkest
life_link: .base_class "viscount"
```

`DarkestDungeon\monsters\pew_large\pew_large_A\pew_large_A.info.darkest:9`

```darkest
life_link: .base_class "prophet".does_spawn_loot false
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
