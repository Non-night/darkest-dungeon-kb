# `colour_grade:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：指定怪物战斗使用的调色名称。
- **官方实例分布**：怪物 2 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.name` | 一个字符串，最多 64 字符 | 怪物特有。 | 怪物独立调色图的资源名。`galaxy_D` 写 `colour_grade`，同一小类目录下文件名为 `colour_grade.png`。 | 静态字段表、配置释义、dlc/735730_color_of_madness/monsters/galaxy/galaxy_D/colour_grade.png、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\735730_color_of_madness\monsters\galaxy\galaxy_D\galaxy_D.art.darkest:6`

```darkest
colour_grade: .name colour_grade
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
