# Build 28385 检查器适配账本

维护日期：2026-11-08。本页记录知识库内置检查器的原版规则，第三方扩展另见[独立专题](../../Mechanics/102-Inui-DD-Mod-Loader第三方扩展.md)。

## 证据与范围

- 新版语法见[专题 96](../../Mechanics/96-新版Modding更新Buff技能地牢饰品怪癖.md)。下表和 `test_update_rules.py` 分列 78 项检查对象。这些是已采纳的社区资料/新版功能说明，不等同于本次实机测试。
- Header 语法：`RAG/info_fields.jsonl` 的 `battle_modifier:|.ignore_hp_scale` 与 `combat_skill:|.ai_valid/.counts_towards_skill_limit/.skill_visible/.force_selection`。仅在对应 Header 放行，不扩展到所有技能 Header。
- Buff 附魔数组：更新说明第 52–62 段；新饰品 Trigger：第 118 段；`specific_recruit`：第 95 段；怪癖新时间单位依原说明为 `combat_end` / `quest_end`，不得替换为 `quest_complete` 等猜测值。
- 既有结构参考：原版 `DarkestDungeon\raid\camping\default.camping_skills.json` 的 `skills[].effects[]`；原版 `DarkestDungeon\campaign\town_events\base.town_events.events.json` 的 `events[].data[]`；官方 DLC `DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\trinkets\crimson_court.entries.trinkets.json` 的 AdditionalEffects 字符串数组；原版 `DarkestDungeon\shared\quirk\quirk_library.json` 的 `quirks[]`。只读核对，没有修改这些文件。

## 逐类覆盖

| 清单类别 | 数量 | 本次后的状态 |
|---|---:|---|
| Effect 关键字 | 16 | 两入口共享单参数类型检查；含13项新关键字及既有 `dotShuffle`、`cure_burn`、`set_trigger_limit`。不推定未知字符串枚举。 |
| Effect 新目标 | 10 | 两入口接受；Python 不再以旧插件枚举覆盖较新值域。 |
| Buff 主类型 | 8 | 7项新增和既有燃烧衰减继续可识别；保留动态/无副类型约束。按类型偷取的后续订正见下。 |
| Buff Trigger 字段 | 25 | 两入口接受字符串数组，包括空数组；非法数组/元素仍报错。 |
| Buff `force_negative` | 1 | 两入口接受布尔值，字符串布尔不合法。 |
| Info 字段 | 5 | 两入口接受对应 Header 下的单一布尔值；缺参数、错误类型、错误 Header 均报错。 |
| JSON 扩展 | 9 | 4个饰品数组、扎营2项、指定新兵参数、怪癖时间单位有基础检查；事件付费组合仅记录未覆盖，不声称可验证组合运行行为。 |
| props/BGM/怪癖图片 | 4 | 仅保留已知语法/路径证据，不以静态检查证明加载与呈现效果。 |

## 修复根因

**后续订正：Buff 主类型与缺失引用。** 旧检查器显式从按类型偷取的候选中排除了 7 个新增主类型；旧字段页的两个枚举只列出 87 项。现按 `update_rules.json` 的 `buff_stat_type_keywords` 对齐 `.buff_type` 与 `.steal_buff_stat_type` 的主类型拼写，回归比对完整 Buff 目录。是否实际转移、会不会误偷和是否为已知名称是三个不同问题。`.buff_ids` 引用缺失仍逐项诊断；过往测试中引擎只跳过该项，不会整组失效。参见[按类型偷取](../../Effect/keyword/Effect.steal_buff_stat_type.md)和[Buff 引用](../../Effect/keyword/Effect.buff_ids.md)。

1. 旧 Info 原始表与新版知识文档脱节。新增共享 `update_rules.json`，Python 在旧表上加载经采纳的新规则，C# 构建时嵌入同一份规则。
2. Python 原先读取较新的 Effect 值域后又被旧插件表覆盖，导致10种合法目标误报。改为合并，新增参数由共享类型规则验证。
3. C# Buff 字段表漏24种附魔数组与 `force_negative`；Python 原先完全不检查这些字段类型。补齐 Core 字段表，并让 Python 读取这份表进行类型检查。
4. 删除“部分激活 Rule 必不能触发攻击附魔”的过期诊断；强制过抗的守护类 Effect 不再触发旧概率警告；`other_trinket` 不再被饰品目标建议误报。
5. Python/文档原先容易把“检查完成”误读为“完整 Core 已运行”。现在输出覆盖边界，README 明确说明 Python 不调用 C#，完整 Buff 专项语义需另运行内置 C# 入口。

## 测试与未覆盖边界

- `test_update_rules.py` 自动遍历全部78项，防止新清单项目未分类；分别对两个入口构造合法字段/目标、缺参数、错误值、未登记字段及其参数边界、错误 Header、所有 Buff Trigger 类型错误，以及实际功能目录下的 JSON 扩展正反例。
- `test_checker.py` 保留旧诊断和引用闭包回归；另验证未登记字段被忽略时，缺必填、已知字段错值和错误 Header 仍报错。
- 不因删除过期诊断就宣称 daze/stun 所有组合已修复；保留既有实测风险边界。Effect 时序、概率共享、切模式、引擎加载、最终目标与新旧字段实际运算行为仍需实机证据。
- `KB-COVERAGE-PARTIAL` 表示对应 JSON 专题只有局部验证；`KB-COVERAGE-BUFF-PARTIAL` 表示 Python 未运行完整 Core 语义。它们是覆盖信息，不是游戏错误，也不代表已验证未覆盖部分。
- 本次新增 JSON 基础诊断使用文件级位置并在消息中提供 JSON 路径；完整 C# Buff 专项仍保留原有精确行列。
- 未修改 `tools/info_schema_data.json` 的历史插件快照，也未改写来源快照或原版实例。新版 overlay 是独立的已采纳增量，不冒充旧插件原本支持。
