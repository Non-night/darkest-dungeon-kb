# `captor_empty:`

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


- **适用对象**：怪物特有。
- **用途**：定义捕获者的空载形态及捕获流程。
- **官方实例分布**：怪物 27 次字段出现。
- **可用文件**：同一套 Header/字段语法可写入 `*.info.darkest`、`*.art.darkest`、`*.override.darkest`；具体放置仍应遵循对应单位文件结构。

## 可写字段

| 字段 | 参数形式 | 对象限制 | 含义/边界 | 证据 |
|---|---|---|---|---|
| `.performing_monster_captor_base_class` | 一个字符串，最多 64 字符 | 怪物特有。 | 在空容器上指定执行捕获技能的怪物大类，火刑柱写 `fanatic`；满容器本身用下一字段的小类 ID。 | 静态字段表、配置释义、专题 83、游戏本体/官方 DLC 实例 |
| `.captor_full_monster_class` | 一个字符串，最多 64 字符 | 怪物特有。 | 从空容器装入英雄后切换到的满容器小类，如 `pyre_full_A`。释放后切回哪一类另由满容器指定。 | 静态字段表、配置释义、专题 83、游戏本体/官方 DLC 实例 |
| `.capture_effects` | Effect ID；至多 4 个字符串，每个最多 64 字符 | 怪物特有。 | 捕获时调用的 Effect 列表。原版船员空锚调用 `immobilize`，满锚在 `.release_effects` 中解除禁锢。 | 静态字段表、配置释义、专题 83；drowned_anchored_A.info.darkest 对应释放行、游戏本体/官方 DLC 实例 |
| `.reset_hp` | 布尔值：`true` 或 `false` | 怪物特有。 | 默认 true；空形态进入捕获变身时的生命重置开关。false 保留生命但不超过新形态最大生命，后续缓存／加血选项按既定顺序覆盖。[高度可信] Win64 Build 28385／旧 Win32 V0；详见 Mechanics/83-Captor容器捕获崩溃边界.md。 | 静态字段表、游戏本体/官方 DLC 实例 |
| `.count_captor_full_damage` | 布尔值：`true` 或 `false` | 怪物特有。 | 默认 false；true 在空→满时缓存 max(1, 空形态旧 HP−满形态基础 HP)，供返回空形态时恢复血池。[高度可信] Win64 Build 28385／旧 Win32 V0；详见 Mechanics/83-Captor容器捕获崩溃边界.md。 | 静态字段表、游戏本体/官方 DLC 实例 |

## 官方实例

`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\monsters\pyre_empty\pyre_empty_A\pyre_empty_A.info.darkest:10`

```darkest
captor_empty: .performing_monster_captor_base_class fanatic .captor_full_monster_class pyre_full_A .reset_hp False .count_captor_full_damage true
```

`DarkestDungeon\monsters\drowned_anchor\drowned_anchor_A\drowned_anchor_A.info.darkest:12`

```darkest
captor_empty: .performing_monster_captor_base_class drowned_anchor .captor_full_monster_class drowned_anchored_A .capture_effects "immobilize"
```

## 使用边界

- 字段被静态合法值表收录，只证明它是已知可写字段，不自动证明所有调用环境均有效。
- 表中写“尚未确认”的行为仍需单独核实。
- 布尔字段分别按 `true` 与 `false` 理解，不使用“1 or 0：效果”式含混描述。
- 百分号数字按百分之一解释，例如 `50%` 等于 `0.5`。
