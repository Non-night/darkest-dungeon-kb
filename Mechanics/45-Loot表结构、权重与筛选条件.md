# Loot 表结构、权重与筛选条件

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 文件和引用

Mod 常把战利品表放在以下路径。本体还使用 `loot/loot.json`。同目录的 `darkness_overrides.loot.json` 顶层是 `darkness_bonuses`，不是另一份 `loot_tables`。

```text
loot\<自定义前缀>.loot.json
```

顶层 `loot_tables` 是数组。调用处用 `id` 找表，再按难度、地区等条件选相应定义。不要让不同用途的表意外共用 ID；**同一用途可以有同 ID 的不同条件行**。例如以下 Effect 字段片段：

```darkest
.gain_random_trinket "T_LOADED_DICE"
```

引用 `T_LOADED_DICE` 表，不是名为 `T_LOADED_DICE` 的饰品。`.gain_random_trinket` 的现成例子用 `.target this_trinket`。`.gain_loot` 也填表 ID，但抽到的物品计入战后战利品，不即时入包；`.gain_trinket` 则直接填饰品 ID。三者不能互换。

战斗中可以用 `.gain_loot` 抽表，**战斗成功结束时也能触发并结算**，与普通战斗外调用不触发并不矛盾。水月实测使用的是饰品 Trigger 或 Buff 附魔之一，尚未确定具体入口，见[专题 19](19-Effect性质不够确定.md)。

不要依赖死亡附魔直接发放战利品。逍逍客实测，英雄侧的[三种死亡附魔](96-新版Modding更新Buff技能地牢饰品怪癖.md#死亡附魔与战后掉落)直接调用 `.gain_loot` 均未见对应掉落。

## 基本结构

```json
{
  "loot_tables": [
    {
      "id": "T_LOADED_DICE",
      "difficulty": 0,
      "dungeon": "",
      "entries": [
        { "type": "nothing", "chances": 50, "data": {} },
        { "type": "trinket", "chances": 30, "data": { "rarity": "very_common" } }
      ]
    }
  ]
}
```

## `chances` 是权重

先按各项的 `chances` 抽条目，再按该条目的 `type` 和 `data` 处理产物。上例只有两项可选时，空结果与抽饰品的权重比是 50:30；首次选中饰品项的概率为 30/(50+30) = 37.5%。这不是某件具体饰品的最终掉率。

本体及官方单机 DLC 的 454 项里，369 项写正整数，85 项写 0。照此用非负整数，不要把 0 当成语法错误。全表权重为零、负数和小数的处理没有对照。统计含各文件原始行，未按加载顺序合并。

## `type` 与 `data` 联动

`type` 决定怎么读同一条里的 `data`。下表是本体与官方单机 DLC 实际使用的五类结构，不是引擎接受值的穷举。

| `type` | `data` 中的键 | 抽中后做什么 |
|---|---|---|
| `nothing` | `{}` | 正常抽完，这一项不产出物品。不是“没找到候选，换一项再抽”。 |
| `table` | `table` | 引用另一张 Loot 表，例如 `A` 表可再抽 `C` 表。 |
| `item` | `type`、`id`、`amount` | 生成指定类别和数量的道具。内层 `type` 是物品类别，例如 `supply`，不是外层的 `item`。 |
| `trinket` | `rarity` | 按实际稀有度筛选饰品，候选还受 `origin_dungeon` 和 `limit` 限制。 |
| `journal_page` | `min_page_index` 和 `max_page_index`，或 `specific_page_index` | 从范围内抽取或指定一页。是否自动展开、读后是否收录，另看 `is_auto_open` 和 `read_outside_of_dungeon`。 |

**不要混淆表项权重和饰品池内抽选。** `chances` 说明选中该表项的相对权重，不能据此证明同一稀有度内的每件合格饰品等概率。筛选条件及有效空池的处理已有结论，见下节。

### 饰品抽空、稀有度写错与引用不存在的表

- **有稀有度定义，但没有合格饰品**：官方 64 位 Build 28385 的常规战斗、奇物 Loot 放弃这次饰品抽取，改抽当前表的剩余项。每周随机任务奖励才按 `award_category` 找较低的同组稀有度。不能把任一行为直接套到指定发放或所有 Effect 入口。
- **Loot 引用未定义的稀有度**：迂回表第 178 条 P2660/X3524 记录没有黑屏，却掉出别的饰品（俗称“顶包”）。28385 对照也见跨稀有度掉落。此时跳过的是稀有度比较，地区和数量限制仍在。空字符串、省略键与饰品条目端的问题见[专题 47](47-饰品条目定义与装备Buff.md#缺失稀有度定义)。
- **`type: "table"` 引用未定义的表**：第 178 条 P2661/X3526 的测试未黑屏，该项什么也没掉，没有拿其他表替代。该条还特别区分了直接指定不存在的**具体饰品**，后者有黑屏记录。原表未注明构建或直接指定的具体入口，不能当成所有缺 ID 的统一处理规则。

### 日志页：自动展开、读后收录与售价

日志页（`journal_page`，简中「一页日记」）的页码和阅读开关写在 Loot 条目的 `data` 里。按 VIN 的反馈：

- `"is_auto_open": true`：获得时自动展开。省略此项时，游戏玩家要右键打开日志阅读。
- `"read_outside_of_dungeon": true`：阅读后自动收录。若要手动打开、读后自动收录，只开这一项。回镇后可在先祖雕像的「先祖回忆录」中重读。

**指定页码和自动展开是两回事。** 本体 `loot/loot.json` 中，`JOURNALONLY` 从 1–21 页中抽取，`THANKS` 指定第 0 页，都没写这两项。破盾者 `dlc/702540_shieldbreaker/loot/shieldbreaker.loot.json` 的 `flashback_0` 至 `flashback_6` 分别指定第 22–28 页，两项都开。以下是 `flashback_0` 的 `entries[0]`：

```json
{
  "type": "journal_page",
  "chances": 1,
  "data": {
    "specific_page_index": 22,
    "is_auto_open": true,
    "read_outside_of_dungeon": true
  }
}
```

**给日志页定价**可以在 `inventory/*.inventory.items.darkest` 里按页写 `inventory_item:`，用字符串 `.id` 对应页码。VIN 提供的 Maester Silvio《A Jester's Journey》示例中，第 0 页写作：

```darkest
inventory_item: .type "journal_page" .id "0" .base_stack_limit 1 .purchase_gold_value 0 .sell_gold_value 1000
```

这里的 `.sell_gold_value 1000` 表示把该页带回小镇可卖 1000 金币，不是获取或阅读时立即发钱。读后自动收录的日志页能否同时带回出售，尚未验证。

日志页配置对照：原版配置核对为 Steam Win64 Build 28385；VIN 的说明和 Mod 示例未注明游戏 Build。

## 嵌套掉落表：指定饰品达到 limit 以后

**外层可以跳过因指定饰品已经拿满而失效的子表。** 第 239 条 P4358–4369，士季的测试（未记构建）：

1. 子表 B 只有一种结果：指定某件饰品，且不放 `nothing`。这件饰品达到 `limit` 后，单独触发 B 什么也不掉。
2. 外层 A 用 `type: "table"` 和 `data.table` 分别引用 B、C。给 B 极大的 `chances`，给仍能出货的 C 设 1。B 达到上述失效条件后再抽 A，结果是 C，不是高权重的空抽。

| 意图 | 外层条目的 `type` | 该条目的 `data` |
|---|---|---|
| 指名掉一件饰品 | `item` | `type: "trinket"`、`id`、`amount`，例如庭院 `T_COURTYARD` 中的 `cc_quicksilver_salve` |
| 按稀有度抽一件 | `trinket` | `rarity`，例如本体 `T` 表的 `very_common` |

**不要把 `nothing` 当作无效候选。** 有正权重的 `nothing` 本身就是一种有效结果；加它之后不再是本例的 B。同理，B 达到上限前，权重极大也不等于它有绝对优先级。第 178 条缺少子表、或稀有度未定义，都是不同的问题。原表未证明按稀有度抽的空池也会这样逐层跳过，常规战斗和奇物的空池重抽见上节。

列出 11 份 Loot 文件里的 56 个引用子表项、10 个指名饰品项和 84 个按稀有度抽取项，供核对字段结构。

## `difficulty` 和 `dungeon` 筛选

通用行按既有经验用 `difficulty: 0`、`dungeon: ""`。指定地区填地区 ID；非零难度可用多行区分。同一个 `id` 出现多次时，要对照条件和来源文件，不能只保留第一行或最后一行。

原版 `C`、`G`、`T` 有多档难度，`H` 在同档还细分地区，见[原版速查](../Reference/vanilla_raid_tables.md#同名战利品表与条件怪组)。这些行能证明有差分，却不能区分“精确匹配”和“没有同档时回落到较低档”；例如只给 1、3 档，不能据此保证 Mod 难度 2 一定选 1 档。相同 ID **且所有条件相同**的跨文件覆盖也要另核。

## 用表格软件编辑奇物 CSV：保留开头两行和列位置

**先辨别文件。** `curio_type_library.csv` 保存的是互动结果，开头的空格位有意义。`curio_props.csv` 是另一种结构，第一行就是列名。地图 CSV 又不同，见[固定地图](13-文件覆盖、逆序覆盖与同ID合并.md)。

| 本体、庭院和疯狂色彩的三份互动库 | 应保留的内容 |
|---|---|
| 第 1、2 行 | 各 18 个逗号，即 19 个空字段；不是两行完全没有字符的空行。 |
| 第 3 行 | A3 空、B3 为序号 1，C3 才是首组名称。如本体为 `Unlocked Strongbox`。 |
| 第 4、5 行 | C4 为 `ID STRING`，C5 是具体 ID。保留行首空字段，不能把数据整体左移，也不能机械地每行都补两个逗号。 |

迂回表第 213 条 P3189–3200：苏小琪报告，表格软件若裁去这些空行或空列，互动库会导致读档崩溃。Ms.Cookies 的做法是**首次编辑时在 A1 填 `1`**，使导出范围从左上角开始。导出后用纯文本检查上述坐标，可只去掉该数字，不删分隔符；逍逍客还测过保留数字也能运行。此操作只用于互动库。三份互动库和三份 props 的原版表头。

## 常规奇物：WEIGHT、百分比与多表掉落

常规奇物先看 `curios/curio_props.csv` 的场景名、贴图和类型映射，再看 `curios/curio_type_library.csv`。DLC 可有前缀，如 `cc_curio_type_library.csv`。任务 `goal` 引用的奇物另见[专题 50](50-侦查与陷阱.md)。

**先读当前行属于哪种互动。** 在本体表的空手互动区，E、F、G 列是 `RESULT TYPES`、`WEIGHT`、`% CHANCE`。本体第 6、8 行的掉落与 Effect 权重为 3 和 1，故这两种结果分别为 75% 和 25%。**改权重用 F 列，单改 G 列的百分数不改概率。** 道具互动区布局不同：如第 31 行 E 列为 `skeleton_key`，F 列为 `Loot`，不能把整列 F 都当数值。

| 结果组 | 第一组 | 第二组 | 第三组 |
|---|---|---|---|
| 结果名 | H | K | N |
| 数值 `Rn WEIGHT` | I | L | O |
| 注释 `Rn %` | J | M | P |

第 210 条 P3162–3168：参与计算的是权重列，不是百分比注释。`<- # Draws` 出现在注释列，删除这段字样不改变逻辑，但要保留 CSV 空列。多选一的权重按可用项的权重和归一化；不要把这一点误用成“写了三个 Loot 表就只选一个”。

**同一次互动可触发至多三张不同名的 Loot 表，从左到右处理。** 例如本体第 150 行是 `S`、`B`、`JOURNALONLY`，庭院第 6 行是 `A_COURTYARD`、`BLOOD_LOW`、`A`。第 211 条 P3173–3178 的后续对照特别限定：掉落 `estate` 道具（如血酿）时，原测总数到 6 后右侧多余掉落不再发生；`heirloom`（画像、地契等）没有这个六件限制。不要推成所有战利品都至多六件，也不要把 6 当成最多六张表。各表内部的 `entries[].chances` 是另一层抽选。

**即使只设计道具互动，也要给空手流程留结果。** 第 226 条 P3938–3940 的走廊奇物没有其他直接互动结果时，应给直接互动的 `Nothing` 一项正权重。手动空手摸没有异常，不代表怪癖强制互动能结束；原测英雄会反复播放 `investigate` 而无法继续。这里是奇物的 `Nothing`，不是 Loot 表中的 `type: "nothing"`。古董商额外战利品另看[专题 101](101-原版副本探索、扎营夜袭与出本结算.md)。

依据：苏小琪的第 210、211、226 条测试（构建未记）。

## 审查清单

1. 调用方要的是 Loot 表 ID 还是具体物品 ID？对应表、嵌套表、物品和稀有度是否都有定义？
2. 同名表的 `difficulty`、`dungeon` 能否区分用途？检查基础表和已启用 DLC 的差分，不只搜首行。
3. 每项的 `data` 与外层 `type` 是否匹配？先算表项权重，再看抽中的项如何产物、会不会重抽。
4. 指定稀有度时，分别核对其定义、饰品条目实际稀有度、地区和现有持有量。排查空结果时，分开看 `nothing`、空池、无效引用。
