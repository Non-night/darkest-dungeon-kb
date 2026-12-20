# Effect 数值参数与简写 Buff

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 2026-11-05 新版更新

新版ignore_stealth支持Rule；选择技能后改变条件时可能保留选择快照，但道具使用会打断技能选中。新增effect_chance、crit_dmg_add/multiply、heal_crit_chance_add/multiply、hp_heal_amount_received、disable_combat_skill见新版专题。

详见[新版字段与修复](96-新版Modding更新Buff技能地牢饰品怪癖.md)。

## 术语范围
“Effect 简写 Buff”是总称，不能只理解为 `.buff_type` 系列。当前至少包括：

1. `.buff_type` / `.buff_amount` 系列，部分主类型还使用 `.buff_sub_type`；
2. `.combat_stat_buff 1` 与战斗属性改变量字段组成的系列。

两类写法的配套字段不同，不得混用规则。完整简写形式范围尚未穷举。

## 简写 Buff 的空 ID
- 所有由 Effect 简写形式生成的 Buff，其 Buff ID 均为空字符串，即 `""`。
- 这意味着它们不能像 `*.buffs.json` 中有独立非空 ID 的 Buff 一样，通过各自名称被 ID 定向区分。
- 如果某个常规 Buff 的 `clear_buffs_on_rule_active` 列表中包含空字符串 `""`，那么该清理 Buff 的持有者身上所有 ID 为空的 Effect 简写 Buff 都会被一并驱散。
- 这种写法不是“只清除某一种简写 Buff”，而是对持有者全部简写 Buff 的宽泛清除，极易误伤同一单位身上来自技能、饰品、反击或其他机制的简写 Buff，因此通常不建议使用 `""` 作为 ID 定向驱散项。
- ID 定向驱散只检查清理 Buff **持有者自身**的 Buff，不会借由 `""` 清除场上其他单位的简写 Buff。

## 通用数值写法
`.buff_amount`、`.attack_rating_add`、`.attack_rating_multiply`、`.defense_rating_add`、`.defense_rating_multiply`、`.crit_chance_add` 与 `.crit_chance_multiply` 都可写整数、小数或带 `%` 的数值。

- `_add` 表示加法／固定量修正，`_multiply` 表示比例／倍率修正；二者即使参数字面相同，结果也不相同。
- 精准与闪避都使用内部比例单位：游戏内显示的 1 点精准或 1 点闪避，在文件中均对应 `0.01`，不是 `1`；因此 10 点对应 `0.10`，文件值 `1` 对应 100 点。这也是 Info 中精准、闪避数值后经常带 `%` 的原因。
- 上述 `0.01 = 游戏内 1 点` 的换算目前明确适用于精准与闪避；不得无证据推广到其他战斗属性。
- 除数字型布尔外，其他 Effect 数值参数是否都接受这三种形式仍是未完全确认的推测，不能代替逐字段证据。

## 科学计数法与极大数值的描述边界

以下是知识库编写者于 2026-11-08 提供的社区实测转述，依据为 Cathelia 与无夜的交流和三张截图。

- **直接实例**：截图中的抗性参数片段为 `.death_blow 3.4e38`，说明游戏存在可解析科学计数法的数值写法。截图未包含完整行首、Header或文件路径，不能将其补写成已验证的完整Info、Effect或Buff定义。
- **社区概括**：Cathelia说明“没溢出float就行”。保留其为社区说明；本次没有逐字段验证所有浮点参数，也没有提供精确浮点端点或超界实验。不能无条件扩展到整数、数字布尔、带百分号的指数形式或所有其他数值字段。
- **解析与描述分开**：同组截图中的基础提示出现 `inf% 基础`，Cathelia反馈描述异常，但该次没有崩溃。不得仅据此认定输入或内部实际抗性已成为无穷大，不推断描述异常的底层成因，也不推荐直接输入 `inf`。
- **实际有效范围不变**：同组另一张抗性面板仍显示死亡抗性 `87%`；这不是突破英雄死抗 `0%～87%` 有效范围的证据。参数可解析、描述能否正常格式化、最终有效值的上下限，是三个不同问题。
- **安全边界**：该次未崩溃不代表极大数值在所有后续运算、文本或调用路径均安全；不能把“未超出float”写成普遍安全保证，也不能据此改变既有逐字段参数约束。

## `.buff_type` / `.buff_amount` 系列
两者必须配套建立这一系列的 Effect 简写 Buff：

```darkest
.buff_type hp_heal_received_percent .buff_amount 20%
```

- `.buff_type` 选择主类型。
- `.buff_amount` 提供数值。
- 缺少任一字段时的引擎结果当前未确认；创作时必须成对填写。

## 同类 Buff 的数值加算
- 所有 Buff 类型在汇总同类数值贡献时都采用加算；不存在仅因某个 Buff `stat_type` 的固有性质，就令同类数值天然不可叠加的情况。
- 这里的“同类加算”描述的是已经同时有效的 Buff 如何汇总数值，不表示每次重复施加都必然新建一层。相同 ID、Buff 源、持续时间、刷新／覆盖规则、Rule 是否成立及调用次数仍可能决定实际能同时存在多少条 Buff。
- 各类型完成加算后，仍按自身机制处理上下限、取整、先加后乘或概率判定。例如 DOT 持续时间可能需要四舍五入；不能把“加算”扩展成所有类型具有相同的最终结算公式。侦查实际概率疑似存在大于0的下限，不能再用“固定截断至0%–100%”作为已确认示例，见专题50的水月测试记录。

原版实例：`DarkestDungeon\effects\base.effects.darkest:324`。

```darkest
effect: .name "Stacking Heal 1" .target "target" .curio_result_type "positive" .chance 100% .buff_type hp_heal_received_percent .buff_amount 20% .on_hit true .on_miss true .queue true
```

## `.buff_sub_type`
以下主类型必须同时填写副类型：

| `.buff_type` | 可用 `.buff_sub_type` |
|---|---|
| `combat_stat_multiply`、`combat_stat_add` | `max_hp`、`damage_low`、`damage_high`、`attack_rating`、`crit_chance`、`defense_rating`、`protection_rating`、`speed_rating`、`riposte_on_hit_chance`、`riposte_on_miss_chance` |
| `resistance` | `stun`、`move`、`poison`、`bleed`、`disease`、`debuff`、`death_blow`、`trap` |
| `activity_side_effect_chance` | `add_currency`、`remove_currency`、`add_trinket`、`remove_trinket`、`activity_lock`、`apply_buff`、`go_missing` |
| `disable_combat_skill_attribute` | `heal`、`buff`、`debuff`、`bleed`、`poison`、`stun`、`tag`、`stress`、`move`、`guard`、`daze` |
| `effect_chance` | 被修饰的 Effect ID |
| `disable_combat_skill` | 要禁用的技能 ID |

完整 Buff JSON 的 `stat_sub_type` 与这里的简写要区分。原版 `dlc/735730_color_of_madness/shared/buffs/com.buffs.json` 中 `stress_on_miss`、`stress_from_idle_in_town` 写 `STRESS_AMOUNT`（538–554 行），`damage_reflect_percent` 既有空串也有 `reflected_dmg`（878–881、1389–1392 行）。这些是完整定义的合法实例，不能据此要求填写，也不据此扩充简写的候选表。

- 漏写必需副类型的结果当前未确认。
- 没有明确主副类型关系时，不要自行添加 `.buff_sub_type`。
- `unkown` 是已收录副类型的原拼写，不得擅自改为 `unknown`。

### `activity_side_effect_chance` 的设施活动副作用

`activity_side_effect_chance` 修正英雄参加城镇活动后某一种附加结果的发生倾向，不直接触发结果。先查 `campaign/town/buildings/<建筑ID>/<建筑ID>.building.json` 的 `data.activities[]`，按活动 `id` 找到 `data.side_effects.results[]` 中与副类型同名的 `type`。天狼轩实测：活动里没有对应项目，单靠 Buff 加不出来。例如原版教堂的冥想 `meditation` 没有 `remove_currency`，即使影响丢钱概率也不会让冥想丢钱（迂回表第 263 条 P4936–4940/X6423–6428）。有定义但 `chance: 0` 与根本没有此项不同，能否用 Buff 打开零权重项还没有对照。

七种副类型的作用如下。得失货币和饰品四项可对照原版 `shared/buffs/base.buffs.json:8071、8084、8097、8110` 的赌徒怪癖，见整合版 `Buff Types!A60:D66`。

| `stat_sub_type` | 已知含义 |
|---|---|
| `add_currency` | 提高设施活动产生“获得货币”这一正面附加结果的发生倾向／概率；只影响该结果是否发生，不影响获得的货币种类或数量。 |
| `add_trinket` | 提高设施活动产生“获得饰品”这一正面附加结果的发生倾向／概率；只影响该结果是否发生，不影响饰品数量、品质、稀有度或奖励池。 |
| `remove_currency` | 失去货币的发生倾向；原版 `bad_gambler_gold` 用此项，不是直接扣款。 |
| `remove_trinket` | 丢失饰品的发生倾向；原版 `bad_gambler_trinket` 用此项，不是直接删除饰品。 |
| `activity_lock` | 英雄被继续锁在当前设施中，即额外进行一周活动；发生后能否由玩家主动取消活动、令英雄提前返回名册，目前未知。 |
| `apply_buff` | 活动结束时按 `data[].buff_library_ids` 施加 Buff。既能是减益，也能是增益，具体由该活动的候选数据决定。 |
| `go_missing` | 英雄暂时失踪，持续时间取自活动结果的 `data[].duration`，不是固定一周。通常需等失踪期结束才能归队。 |

`side_effects.chance`、各 `results[].chance` 与结果内的 `data[].chance` 是不同层次。有些结果的 `chance` 大于 1；不能把它们直接当百分比。Buff 的 `amount` 只修正对应项的发生倾向，尚无完整公式，不能把 `0.2` 等同于最终增加 20 个百分点，也不能据极端负值断言彻底禁止。`add_quirk` 虽是原版活动结果，不能据此把它加入本 Buff 的七个可用副类型。见[原版城镇活动对照](../Reference/vanilla_raid_tables.md#教堂与酒馆的失踪时长和酒吧附加结果)。

一个 `in_activity: bar` 用例用极端负值压制 `activity_lock`、`apply_buff`、`go_missing`。原记录提到附加结果还会受冷却制约；天狼轩观察到负面结果能连续两周出现，但“不能连续三周”只是推测（第 263 条 P4940/X6428），不宜据此排固定周序。

**不要借此属性承载自定义文本。** 整合版 `Buff Types!D60` 记作带回城发生崩溃，迂回表第 198 条 P2948/X3915 则明确描述为黑屏而进程未崩溃。两方都认为这套旧写法有风险，不是说赌徒等正常设施副类型也会触发同样问题。

### 活动结果：Buff 持续到下次任务，怪癖先查互斥

这里指**建筑活动结果** `data.side_effects.results[]`，不是城镇事件的加成，也不是在活动开始前就有的 `activity_end` Buff。第 261 条 P4905–4909，士季实测（未记构建）：

- `apply_buff`：给参加活动的英雄。原测改变 Buff 的时长或持续类型都不改变“直至下次任务”的结果。英雄一直留在城镇反复参加活动，可以累积多份。若设 `remove_if_not_active: true` 且条件不成立，日志仍可能播报，英雄身上却留不住 Buff。
- `add_quirk`：会检查与已有怪癖是否互斥。即使把获得概率设得很高，也不能强行加上相冲突的怪癖。全槽锁定时还观察到日志播报、英雄却没得到新怪癖；这不足以断言内部一定跳过了槽位检查。

例如酒馆 `bar` 的 `add_quirk` 可引用 `alcoholism` 和 `resolution`，二者在怪癖定义中互斥。`apply_buff` 的 `data[]` 则用 `buff_library_ids` 列出要给的 Buff。此处是**结果类型**，不要把 `add_quirk` 当成上节概率 Buff 接受的副类型。

### 生命比例 Rule 的闭区间阈值

以下四种 Buff Rule 的阈值都包含等号，`rule_data.float` 使用生命比例：

| `rule_type` | 满足条件 |
|---|---|
| `hpabove` | Buff 持有者当前生命比例大于等于阈值。 |
| `hpbelow` | Buff 持有者当前生命比例小于等于阈值。 |
| `target_hpabove` | 当前技能／Effect 的判定目标生命比例大于等于阈值。 |
| `target_hpbelow` | 当前技能／Effect 的判定目标生命比例小于等于阈值。 |

例如 `hpabove` 配合 `rule_data.float: 0.5` 时，持有者生命值恰好为 `50%` 也满足条件；不能按名称或本地化中的“高于”误解成严格大于。目标型 Rule 只改变被检查的单位，阈值边界与自身型完全相同。

四种 Rule 取反后都改为不包含临界值的开区间：`hpabove`／`target_hpabove` 取反后为严格小于阈值，`hpbelow`／`target_hpbelow` 取反后为严格大于阈值。不能把取反后的条件写成小于等于或大于等于。

### 最大生命为零和当前生命为零

`hpabove`、`hpbelow` 用当前生命除以最大生命。当前生命为零、上限大于零时比例是 0，仍能正常比较。**最大生命为零**则没有有效比例，这两条自身 Rule 都不激活，取反也不激活；不会把 0/0 当作满血。

由此可以做“仅最大生命为零才增伤”：一条 `always` 持续加 100% 伤害，另一条 `hpabove` 阈值 −1.0 减 100%。只要正常比例不低于 −1，两条抵消；上限为零时仅常驻项生效。正常比例在 0～1 时，也可把抵消项换成 `hpbelow` 且阈值大于 1。两条同作用域、同时存在、数值可加算是前提，不能在 Rule 失效时移除抵消项。

怪物可能在零血不死时出现负血，也可能在最大生命下降后暂时超过新上限，实际比例不一定落在 0～1 内。要据实际可达范围选抵消阈值；不能把负阈值或大于 1 的阈值一律判错。见[上限与当前生命](53-最大生命值变化、当前生命与死门边界.md)。依据：迂回表第 208 条 P3121–3144，构建未注明。该条针对自身 Rule，未提供 `target_hpabove`、`target_hpbelow` 在零上限时的对照。

### 压力 Rule 的临界值和原版填法

|持有英雄的当前压力|不取反|取反|
|---|---|---|
|`stress_above`|≥ 阈值|< 阈值|
|`stress_below`|≤ 阈值|> 阈值|

原版及 DLC 的 `rule_data.float`：`stress_above` 有 50、70、85，`stress_below` 有 40。例如压力恰好 50 时，`stress_above 50` 不取反成立，取反不成立。不要照搬生命比例的 0.5。表中“百分比”的用词不能据以推断修改全局压力上限后的折算方法。怪物没有压力；[心控移至怪物侧的英雄](22-心控机制.md)仍按英雄判定。

生命和压力在临界值上成立，亮度则不成立。依据为迂回表第 209 条 P3147–3159（阿洛实测，构建未注明）和第 138 条 P2101–2102。

### 亮度 Rule 的开区间与整数状态

知识库编写者补充明确：`lightbelow` 与 `lightabove` 的正向判定都是开区间，亮度临界值不成立；`is_false_rule: true` 取反后才包含临界值，变为闭区间。亮度状态本身只会取整数，因此不能把亮度当成可连续取小数的状态。

| `rule_type` | `is_false_rule: false`（正向） | `is_false_rule: true`（取反） |
|---|---|---|
| `lightbelow` | `current_light < rule_data.float` | `current_light >= rule_data.float` |
| `lightabove` | `current_light > rule_data.float` | `current_light <= rule_data.float` |

`rule_data.float` 虽然沿用数值槽位，亮度边界应按整数亮度点设计和复核；不要用小数亮度假设出游戏中不存在的中间状态。这个开／闭区间结论只针对亮度 Rule，不要套用到上面的生命比例 Rule。

### 目标类 Rule 的鼠标悬停判定

凡是检测当前目标状态、类型、生命比例等内容的 Rule，均可称为目标类 Rule。已明确验证的是 `actorStatus`：战斗中玩家鼠标碰到任一怪物的碰撞箱时，它会进行一次生效性判定。该行为可能用于刷新当前英雄攻击技能面板，但这一引擎目的只是推测。

其他目标类 Rule 应该也会在相同的鼠标悬停时机重新判定，但尚未逐项验证。审查时可以把这种行为作为高可信推测，用于解释悬停目标后技能面板变化；不能把它提升为所有目标类 Rule 均已实测的确定结论，也不能据此断言悬停判定就是最终施法结算。

### `random_target_attack_chance` 的单体攻击目标随机化

**先看随机来自技能还是 Buff。** 技能 `.target ?1234` 本身就随机选目标。即使把 `random_target_attack_chance` 设为极大负数，也不会把它改成手动选人。见第 265 条 P4949–4950（KKU、士季）。原版 `blindfire`、`sidearm` 各 5 行技能都使用问号。

`random_target_attack_chance` 只干涉单体攻击技能，AOE 技能不受该 Buff 影响。随机化不会突破技能原本的合法目标集合，也不会把技能导向非法站位或非法阵营：

- 如果技能当前只有敌方 1 号位属于合法目标，那么即使触发随机化，最终仍只能攻击敌方 1 号位，实际目标不会改变。
- 如果技能存在多个常规合法单体目标，触发后只会从这些合法目标中随机选择。
- 不会因为该 Buff 随机到技能原本不能选择的敌人，也不会随机到英雄侧单位或施术者自身，除非它们本来就是该技能的合法目标；这里的对照讨论的是敌方单体攻击。

随机化判定应发生在技能正式释放、接近伤害面板首次结算的阶段，而不是 AWR Effect 执行阶段。因而在 AWR 时序内才取得 `random_target_attack_chance` Buff，通常已经来不及干涉本次技能，应视为对本次目标随机化无意义。其与首次伤害面板结算的严格先后位置尚未逐帧确认，所以知识库只记录为“接近首次面板结算、早于 AWR 临时修改能够介入的窗口”，不得推断更细的内部调用顺序。

多个正负 `random_target_attack_chance` Buff 的数值相互加算；例如 `+0.05` 与临时 `-0.05` 合计为 `0`，可抵消该来源的随机化概率。该类型完成加算后的概率上下限与负数最终行为尚未专项明确，不能继续扩展出未验证的边界公式。

### `resolve_xp_bonus_percent` 的历练值奖励

- 英雄正常成功完成任务时获得历练值奖励；`resolve_xp_bonus_percent` 修正 Buff 持有者取得的该奖励。
- 多个同类 Buff 数值相互加算。例如 `amount: 0.1` 与 `amount: 0.2` 合计为历练值获取 `+30%`。
- 原版普通结算：基础历练值 ×（1＋同类加成之和），最终向上取整。基础值查随机任务的 `resolve_xp_table` 或固定奖励的 `resolve_xp`，不是地区掌控度。见[任务奖励与清丽静视频图 63–69](101-原版副本探索、扎营夜袭与出本结算.md#英雄砺炼值基础奖励与加成)和[原版速查](../Reference/vanilla_raid_tables.md)。
- 据知识库编写者补充，2026 年 11 月 5 日更新（Build 28385）后，低于 `-100%` 的 `resolve_xp_bonus_percent` 不再使任务结算扣减英雄已有历练值，也不再通过这条路径触发 0 级直接变为 6 级的负溢出。旧版曾记录这类修正可能导致降级，或发生 0 级变 6 级的负溢出。

### 潜行省略 `.duration` 的对照测试

2026-12-11 知识库编写者实测：英雄佩戴饰品，由装备 Buff 在个人回合开始对自身引出 Effect，写了 `.stealth 1` 和 `.buff_duration_type after_round`。未写 `.duration` 时未观察到潜行；同一条 Effect 仅补 `.duration 1`，其余不变，复测时正常潜行。编写此类 Effect 时显式填写 `.duration`。

未观察到潜行符合省略 `.duration` 后按 0 处理的推测，但未直接验证默认值。知识库编写者倾向于潜行或轮次持续类型中的一项就能导致这一结果，不必两项同时存在；本次对照无法区分两者，也未排除必须搭配使用才出现。不能推广到所有潜行写法或所有轮次持续类型。

### 负值 Buff 型潜行抵消 Effect 型潜行

知识库编写者2026-11-08确认：负值的 Buff 型潜行（`stat_type: stealth`）可以抵消 Effect 型潜行。所需 `amount` 阈值推测为 `-1` 或更低，尚未确认，不能据此断言任意负值都能抵消。此处记录抵消表现，不等同于已证明删除或驱散原潜行 Buff，也不是 `ignore_stealth` 的目标选取豁免。


### `ignore_stealth`：允许选择潜行目标

`ignore_stealth` 只干涉潜行带来的目标选择限制：

- 合计／最终 `amount > 0` 时，无视潜行有效，Buff 持有者的攻击技能可以选择正在潜行的敌人；
- `amount <= 0` 时，无视潜行无效；
- 它不会驱散、清除或改变目标身上的潜行状态；
- 它不会扩展技能原本的合法目标集合。潜行敌人在不考虑潜行时，仍必须是该技能依照阵营、站位及其他常规条件可以正常选中的目标；
- 因此它只解除“该合法敌人当前处于潜行，所以不能被选择”这一层限制，不能让技能攻击原本非法的站位、阵营或其他目标。

新版该Buff支持条件Rule；旧只能always的限制已退休。选择技能后改变条件可能不刷新目标选择快照，改选技能刷新；使用道具会打断技能选中，故不属于该未刷新窗口。它在作用方式上可理解为给持有者的攻击技能提供全局的潜行选取豁免，但不能据此把它解释成驱散潜行或无视所有目标限制。

## `combat_stat_add` 与 `combat_stat_multiply`

这两个值是 `.buff_type` 系列的主类型，都必须搭配 `.buff_sub_type` 与 `.buff_amount`，但语义不同：

- `combat_stat_add`：对指定战斗属性进行**固定量／加法修改**，不是根据当前属性值按比例缩放。
- `combat_stat_multiply`：对指定战斗属性进行**比例／倍率修改**，不是直接增加相同数值的显示属性点数。
- 二者填写相同的 `.buff_amount` 也不会得到相同结果，不能因为字段名称相近而互换。
- 所有 `combat_stat_*` 系战斗属性 Buff 都遵循**先加后乘**：先把固定值／`add` 修正计入基础属性，再对加法结算后的结果计算百分比／`multiply` 修正。不能先乘基础值再补固定值。

可按以下顺序理解单个属性的结算：

```text
加法结算值 = 基础属性 + 固定值加成
最终属性 = 加法结算值 × (1 + 百分比加成)
```

例如，基础闪避为 100 点，先获得固定 `+1` 点闪避，再获得 `+100%` 闪避，最终结果为 `(100 + 1) × (1 + 100%) = 202` 点闪避，而不是 201 点。

这里的“先加后乘”只是在说明 `combat_stat_*` 系战斗属性 Buff。**治疗量是明确的反例**：治疗先结算治疗造成量／所受量等百分比修正，最后再结算固定治疗量；详见[治疗源与真吸血](27-治疗源与真吸血.md)。

精准 `attack_rating` 与闪避 `defense_rating` 都使用内部比例单位：

| 游戏内显示变化 | 文件中的固定增加值 |
|---|---:|
| 1 点精准 / 1 点闪避 | `0.01` |
| 10 点精准 / 10 点闪避 | `0.10` |
| 100 点精准 / 100 点闪避 | `1` |

因此，设计稿中的“精准 +10%”或“闪避 +10%”都具有真实歧义：既可能表示“固定增加 10 点／10 个百分点”，也可能表示“按当前属性提高 10%”。Info 或 UI 使用百分号不能消除这种歧义。**遇到这类存在合理争议的描述，必须先向当前用户确认其意图，不能自行选择 `combat_stat_add` 或 `combat_stat_multiply` 后直接写代码。**建议让当前用户明确写成“精准／闪避增加 N 点”或“当前精准／闪避按比例提高 N%”。

在 `.buff_type combat_stat_add .buff_sub_type attack_rating/defense_rating` 的固定增加语义下，`.buff_amount 0.01` 对应游戏内增加 1 点精准／闪避；若写 `.buff_amount 1`，则对应增加 100 点。此固定点数换算不得套用于 `combat_stat_multiply`。

这里讨论的是 `.buff_type combat_stat_add/combat_stat_multiply` 配合 `.buff_amount`、`.buff_sub_type` 的体系。`.combat_stat_buff 1` 配合 `.attack_rating_add/.attack_rating_multiply` 是另一套 Effect 简写字段；两套体系遵循同样的“加法与倍率不同”原则，但字段结构不得混用。

### 已知红字行为
- 当 `.buff_type` 为 `riposte` 时，可以填写 `.buff_sub_type`。
- 该组合有可能产生红字报错，但并非必然报错；具体触发范围尚未明确。
- 如果产生红字，已知表现是 Buff 仍会出现并生效。
- 当前尚未确认还有哪些主类型存在同类情况。

## `.combat_stat_buff` 系列
`.combat_stat_buff 1` 与具体战斗属性改变量字段配套，形成另一类 Effect 简写 Buff，不使用 `.buff_type` 或 `.buff_amount`。原版配套实例包括 `.speed_rating_add`、`.attack_rating_add`、`.defense_rating_add`、`.crit_chance_add`、`.damage_low_add`、`.damage_high_add`、`.damage_low_multiply`、`.damage_high_multiply` 等字段；`.crit_chance_multiply` 也属于该系列。

伤害字段中，`low` 与 `high` 分别对应最低伤害和最高伤害；`_add` 表示加法修正，`_multiply` 表示倍率修正。四个字段的参数性质与其他数值型战斗属性简写字段相同：可写整数、小数或带 `%` 的数字。

```darkest
.combat_stat_buff 1 .attack_rating_add 5
```

形成普通/通用精准 Buff；“普通/通用”不表示 Buff 源类型。

`.attack_rating_multiply` 使用相同的配套判断原则，但原版与官方 DLC 中未找到直接 Effect 实例。

## `.riposte` 相关简写

### 反击三要素、附带 Effect 与反击 Rule

**反击第一要素**指主类型为 `riposte` 的 Buff（`stat_type: riposte`）。要在反击时附带效果，就把 Effect ID 填在这条 Buff 的 `stat_sub_type` 里。不要把这条 Buff 与它带出的 Effect、同名的 `rule_type: riposte` 或反击技能 `riposte_skill:` 混为一谈。

**反击第二要素和第三要素**指两条独立的反击概率，没有固定的编号对应关系。通常直接说受击反击率和闪避反击率，很少单独称哪一条为第二或第三。写成 `combat_stat_add` 时，按反击者是否被命中选择 `stat_sub_type`：

- `riposte_on_hit_chance`：反击者被命中时的反击概率。
- `riposte_on_miss_chance`：反击者成功闪避时的反击概率。

“第一”是称呼，不表示结算顺序，也不表示开启反击必须带这一项。只用概率项也能开启反击。即使不声明为反击源，`stat_type: riposte` 这条 Buff 仍会脱战消失，不能照搬两条概率 Buff 的持续方式来做跨战斗的附带效果。`.buff_type riposte` 配 `.buff_sub_type` 另有红字但仍可能生效的记录，见专题 19。

- `.riposte_effect` 是开启反击时指定附带效果的写法，不是反击技能定义。一个反击 Buff 只有一个副类型；不同 Effect 各生成一条反击 Buff，可以带出不同的附加效果。同一 Effect ID 同时出现在附带入口和反击技能定义里，反击时只触发一次。
- `rule_type: riposte` 只限定反击，不按技能 ID 区分。要让这种 Rule 修饰反击流血的施加量，把流血 Effect 写进 `riposte_skill:` 技能本体；由 `.riposte_effect` 或反击第一要素带出的流血不吃该修饰。`skill` Rule 不能直接识别反击，但原攻击技能触发的响应期另算。**减压是例外**：直接写进反击技能也不能靠 `riposte` Rule 修正，见[减压 5 与 30 的对照](32-伤害公式与AWR易伤.md)。
- `has_buff` 判断反击开启与 `riposte` 判断正在反击不同。前者在原版决斗家使用 `rule_data.string: "riposte"`，不是填 `bsrc_riposte`。整合版 Buff Rules!F90 单列反击源特例，不能据此按任意来源查 Buff。

称呼依据：知识库编写者明确第一要素的所指及另两项不固定编号。整合版 2026.12.14 `Effects!C89` 和迂回表第 305 条 P6016/X7887 都使用“反击第一要素”；后者明确区分了[反击技能本体与第一要素带出的 Effect](04-queue与AWR.md#暴击特效)。

机制依据：整合版 2026.12.14 `Buff Types!B25:E26`、`A87:D87`；迂回表第 108–109 条 P1660–1703（含 KKU/TPN 对照及 P1695 仅用概率项开启反击的例子）、第 175 条 P2641–2644，未注明构建；不同附加效果共存另见 [`.riposte_effect`](../Effect/keyword/Effect.riposte_effect.md)。

### 开启反击不要求反击技能定义

获得反击 Buff（也即开启反击）无需拥有反击技能定义，但没有 `riposte_skill:` 反击技能定义的角色不会实际触发反击。开启状态与存在可执行的反击技能是两个条件，不能把缺少定义当成无法获得反击 Buff，也不能把获得状态当成已具备实际反击能力。

这是现行行为规则，不应仅因旧版“缺少定义时触发会崩溃”的说法而禁止通用反击饰品或技能赋予反击。缺少反击定义时，反击附带的 Effect／Trigger 怎样执行仍未知。

证据：知识库编写者于2026-11-03明确要求按上述现行规则表述；迂回表第52条 P1126/X1311记录删除英雄反击定义后赋予反击、挨打不再崩溃的历史对照测试，P1127/X1312转述 MLD 对旧问题修复的结论。具体修复版本及年份未知，原表估计的年份不写成确定日期。

### 反击技能定义与持续回合

`riposte_skill:` 只定义反击实际触发时使用的技能数据。反击技能定义本身无需、也不能写反击持续回合；不要把普通 Buff 的 `.duration` 写到 `riposte_skill:` 行中。

有限时长的反击通常由开启反击的 Effect 声明持续时间，例如在包含 `.riposte 1` 的 Effect 上写 `.duration N`。这本质上是在声明该 Effect 生成的反击 Buff 持续多少回合，而不是声明反击技能本身持续多少回合。

如果饰品提供的是永久反击，则不需要为反击技能或相关饰品 Buff 另写持续回合数；应按饰品 Buff 的生命周期处理。

```darkest
.riposte 1 .attack_rating_add 0.01
```

形成反击源精准 Buff。

原版普通/通用实例：`DarkestDungeon\effects\base.effects.darkest:242`。

```darkest
effect: .name "ACC Debuff 1" .target "target" .curio_result_type "negative" .chance 75% .combat_stat_buff 1 .attack_rating_add -10% .on_hit true .on_miss false
```

原版反击源实例：`DarkestDungeon\effects\base.effects.darkest:19`。

```darkest
effect: .name "Riposte Example" .target "performer" .curio_result_type "positive" .chance 100% .riposte 1 .riposte_on_hit_chance_add 100% .riposte_on_miss_chance_add 100% .on_hit true .on_miss true .duration 2 .damage_low_add 0.01 .damage_high_add 0.01 .attack_rating_add 0.01 .crit_chance_add 5% .riposte_effect "Wyrd Bleed 5"
```

## Buff 源边界
- 所有 Buff 都具有来源，来源可由施加方式决定或由专门字段声明。
- 推理 Buff 的清除、叠加或触发行为时必须同时检查来源。
- 不得从“普通/通用精准 Buff”直接推断具体 `.buff_source_type`。
