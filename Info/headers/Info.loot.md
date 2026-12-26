# `loot:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义怪物掉落。
- **官方实例分布**：怪物 950 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.code` | 一个字符串，最多 64 字符 | 怪物特有。 | 怪物掉落引用的战利品表代码。与 `.count` 配套；如先知板凳使用 `PEW`。 | 静态字段表、配置释义、先知板凳与生命联动见专题 10、游戏本体/官方 DLC 实例 |
| `.count` | 一个数字 | 怪物特有。 | 调用 `.code` 所指战利品表的次数，不是最终物品件数。是否掉落另看死亡路径，例如 `life_link: .does_spawn_loot`。 | 静态字段表、配置释义、专题 10、游戏本体/官方 DLC 实例 |
| `.raid_finish_quirk_class_id` | 一个字符串，最多 64 字符 | 怪物特有。 | 怪物出本奖励的候选怪癖 ID，每行写一个。跳过名册中已有人持有的 singleton 项。怪癖定义的 random_chance 全为 0 时取列表中最后一个仍可发的候选；改用正权重后，每次符合条件的击杀独立加权抽取，同一英雄一趟可得多条。代价是符合条件的通用池也可能抽到这些怪癖。不是用 .count 控制次数。详见专题 46。 | 静态字段表、原版星空怪配置（Win64 Build 28385）；2026-12-23 NeMeSiS 与 VIN 的 Mod 反馈（游戏 Build 未核实），知识库编写者补充通用池影响、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\modes\bloodmoon\monsters\brigand_sapper\brigand_sapper_D\brigand_sapper_D.info.darkest:10`

```darkest
loot: .code "T" .count 2
```

`DarkestDungeon\dlc\735730_color_of_madness\monsters\thing\thing_A\thing_A.info.darkest:15`

```darkest
loot: .raid_finish_quirk_class_id scythemaster
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
