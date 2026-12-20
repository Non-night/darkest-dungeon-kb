# Mod 成品核对：引用、概率门、技能描述

从知识库根运行，只读落盘文件，不导入项目生成器，不改游戏、Mod 或索引。Python 标准库。先执行原有的 [语法检查](../local_mod_syntax_checker/README.md)，本工具负责另一层问题。用明确的单个 Mod 根目录，不传整个 mods 或工坊集合。

```powershell
python -B -X utf8 -m tools.mod_audit --root <Mod> --game <游戏目录> --only refs
python -B -X utf8 -m tools.mod_audit --root <Mod> --game <游戏目录> --only gates --compat <指定适配Mod> --plan <项目的门控分支.json>
python -B -X utf8 -m tools.mod_audit --root <Mod> --game <游戏目录> --only tooltips --lang schinese --skill <技能ID> --json
python -B -X utf8 -m unittest tools.mod_audit.test_audit
```

省略 `--only` 跑三组；可重复 `--compat`、`--lang`、`--skill`。默认输出计数和少量样例，`--json` 返回各项、来源、分支和缺口。只在需要时读失败条目。退出码按优先级：**1** 输入损坏、已声明分支违反规范或发现超限；**2** 未能执行、条件缺失、候选未分类或费用未解；**3** 存在确认范围内通过的小门；**0** 其余范围内未发现上述问题（也可能没有适用项）。合跑时看各自的 `status` 与覆盖数量，不能用退出码代替设计验收。无条件安全、运行时已通过都不是本工具的结论。

检查同 ID 英雄技能时，`refs` 分别报告引用缺失和共用行位置。`notes` 中的 `common header not below all levels` 给出首条位置、未折叠行数和其中公共 `.effect` 引用数（含重复，不是缺失 ID 数）。即使引用全在，也返回未决。只把末次等级行之后的共用行追加到各级，受影响的公共块和最终面板总量留空。工具跳过夹写不代表实机同样跳过。按[专题 37](../../Mechanics/37-技能同ID分行与无等级共用分行.md)逐级比对实际顺序。

## 概率模拟 if

见[专题 03](../../Mechanics/03-chance与抗性.md#概率门-buff-数值的最低幅度)。先用不带计划的 `--only gates` 做盘点：按 `effect_chance.stat_sub_type` 精确关联 Effect，含 Buff JSON 和 `.buff_type effect_chance` 简写。命中的是候选，不因为数值看起来像门就指控普通 Buff。单来源预演有／无该来源，多来源列出各单项，不假定所有 Rule 同时成立，也不穷举错误的幂集。由项目生成脚本从**设计**提供完整意图，例如：

```json
{
  "ordinary": ["自然概率调节"],
  "single": ["单开关"],
  "gates": {
    "组合开关": {
      "on": [["开关甲", "开关乙"]],
      "off": [[], ["开关甲"], ["开关乙"]]
    },
    "抗性门": {
      "size0": true,
      "on_intent": "guaranteed",
      "on": [{"active": ["强门"], "net": [-5, 0]}],
      "off": [{"active": [], "net": [-5, 0]}]
    },
    "正常过抗的流血": {
      "on_intent": "normal_resist",
      "normal": {"chance": "150%", "type": "bleed", "forced": false, "crit": true},
      "on": [{"active": ["恢复设计概率"], "net": [-0.7, -0.7]}],
      "off": [{"active": [], "net": [-5, 0.1]}]
    }
  }
}
```

- 上例是格式示意，替换为实际 ID，删除不用的项。`ordinary` 只用于项目确认的非开关用途，不能用来跳过正常过抗的条件门。`single` 只用于不过抗、唯一同名修正、有／无一层的二态门；正值为加上时开、负值为加上时关。不是此逻辑就声明具名 `gates`。计划是项目私有的；批量直接调用 `audit_gates(db, plan)` 即可，不必让 Agent 逐个抄数值或创建文件。
- `on/off` 各至少一个场景，内层数组是**实际同时生效**的修正 ID（每层列一次），`@名称` 指提供简写 Buff 的 Effect。数组为空表示没有修正，不是缺测。数值从成品读，`1=100%`。可用 `drivers` 单列真正承担门控的 ID（默认所有列入的 ID），正常小幅修正仍须放进实际分支。不要拿真实概率或抗性分段读取套确定性门。未列入的同名修正会留下未决。
- **先声明过抗门的 `on_intent`**。`guaranteed` 验最差情况下必成。`normal_resist` 不验必成；`normal` 由项目独立给出设计基础概率、抗性类型、是否走强制判定及是否保留暴击骰点修正。只把 `drivers` 中实际生效的人工门控量加回成品基础概率，比对基准，其他正常修正保留。例：−1100% 加 1250% 应恢复 150%，扣净抗性 70% 后非暴击门槛为 80%，这不是必成。负门移除也可以恢复正常过抗。缺意图或基准、不能判定实际过抗路径时不推定通过。
- `net` 为项目另算的其余适用修正减抗性的上下界，不含已列 Buff、基础概率或暴击。可能过抗的关支和必成开支必填；正常过抗开支可选，只用于展示范围，不能证明路径。强制过抗及已识别的单一原生过抗可显式列相应分类施加率 ID；不自动猜测分类门用途。真实施受、同侧特例、外部降抗、队列、Rule、混合载荷和可达层数由项目验证。`size0:true` 对适用的确定性分支另验最终 ≥+10／≤−10；正常过抗开支不套必成余量。
- 门控 Buff 自身：强制／可能过抗必须 `|amount| > 10`。Buff 施加仅对未强制的 `performer` 系免去减益过抗检查；`target_group` 给 Buff 即使实际全是友方也按可能过抗查。原生流血等仍另判断。纯治疗等不过抗建议 `|amount| > 5`，`≤5` 必查。未知、普通守护豁免、即时特殊概率等不能直接放行。
- 原版及 DLC、各 `modes`、`features`、本 Mod 和指定适配目录按候选并集扫描；不遍历其他 Mod。规则取各 `shared/rules.json` 中的 `effect_crit_roll_mod`，不猜最后覆盖者。按每支同时防非暴击和最不利暴击，等效门槛为 `P − 骰点修正`。仅显式 `.crit_doesnt_apply_to_roll true` 跳过暴击项。本体 −0.2 时关支必须严格小于 −20%，暴击减概率时仍需核必成开支。正常过抗开支恢复基准且范围内相符返回 `normal_resist_scope_only`。小门符合上述检查时返回 `small_scope_only`；大门为 `scope_only`，均限所供环境和场景。未声明为门的 `candidate` 不能当通过，`unresolved` 不当作零，`violation` 需处理。

**先证明分支能出现，再解释数值检查。** `on/off` 是项目给定的前提。即便来源被删、装给别的单位、安装晚于读取或 Rule 筛错目标，沿用原计划仍可能得到 `scope_only`。独立从成品入口逐支追到读取点；用移除必要来源、交换次序或换持有者等反例检查项目断言能否发现差异。预置修正可作对照，不能验证修正本身如何获得。参见[入口与前置状态](../../Reference/agent_guides/reasoning.md#从事件找入口再从结果倒查)。

## 成品与回放 API

- `assets.Assets(root, game, refs)` 读取标准目录，排除点开头文件／目录。`headers` 保留原始 Info 行（含 mode），`skills` 键为 `(角色目录, Header, ID, 代码等级字符串或 None)`。`effects` 以逻辑名索引，`Row.get` 取首个参数，`Row.many` 取列表，`origins` 保留文件行号。`buff_defs[id]` 为 `(定义, 文件及数组位置, 是否目标 Mod)` 列表。`references()` 查部分 Info、具名 Buff、附魔和清理引用，不是可达性证明。点名的外部依赖要一并传入。
- 按专题 18、37 合并同文件 Effect 和各等级技能，追加已知列表、覆盖单参。无等级共用行应在所有等级后；`mode:` 不是可追加列表。不同文件同名 Effect 只提供候选合并，必须看 `uncertain`；碰到跨层歧义、未知列表、非标准解析、特殊加载器语法、Override、未覆盖的引用字段或缺失依赖，不能当完整加载结果。只读落盘文本，不执行插件或遍历整个安装目录。
- `replay.State(db)` 供项目脚本用：稳定实体作为 owner，`apply_ids(effect, owner, resolve)` 按真实 `buff_ids` 顺序入栈，回调 `resolve(row, owner, bid)` 返回已判定的 `source, clock, remaining, active` 关键字；非 always 的 Rule 必须给结果。`add`、`set_active`、`ids`、`trace` 检查每个持有者的实例、具名驱散、先清后加和自清。`advance('after_turn', owner)` 扣该单位 after_turn 和 round；`advance('after_round')` 扣整轮。`hooks(owner, field)` 只取当前有效监听快照。不是完整事件引擎：同 ID 具名实例按全部清除建模，特殊源、刷新合并、生命／HOT、清理并发和已排队附魔取消不自动推断。
- 项目须独立给出入口、时序与目标映射，验证每个最小分支、跨次状态、退出路径及负例。不要把特定职业的技能号、期望路径、清理列表或设计常量写入本库。

## 描述预算

XML 中声明和根元素外的合法 CRLF 不计入正文；保留 Entry 内原始换行，包括 CDATA。`format_buff` 只估技能施加项，未支持的 `%+d`、`%03d` 等返回未知，不按固定正文计费。另查非瞬发 Effect 直接引用、可显示的正精准 Buff：即使技能由 Effect 整项替换，也会对该 Buff 自定义模板里的 `%+d` 单独提示。副本 Buff 栏此例用 `+%d`，详见[专题 16](../../Mechanics/16-loc与loc2本地化覆盖优先级.md)。提示不计入技能字节，不检查全部来源、实际叠层或编译后显示，不要批量改原版模板。

`tooltip` 按[专题 100](../../Mechanics/100-技能描述容量拼接排版与面板战斗可见性.md)使用实际 XML 文字的 UTF-8 费用，保留原有 LF／CRLF，颜色起止 9／4。只按所支持的消费者和数值模板展开。项目可调用 `slots`、`stage`、`buckets`、`pipeline`，输入已核实的可见项、所属桶或渲染费用；不把原生模板未知项当零。技能单项、现代 Buff 和两个旧载体分别处理，公共 511、模式 255、模式名 63、面板和各实际模式战斗最终 511 逐段检查。Buff 栏、扎营组的 `stage` 必须由项目提供含实际后缀／组内拼接的费用，非自动扫描。

`custom_subtotal` 只计可展开的自定义项裁前正文，不含原生项。`costs` 是已支持路径的估算；`unresolved` 非空时即使有数字也不是通过。只对普通自身整项正文开头的「自身：」提示重头风险；不要删掉「自身潜行时」等条件。Info 与 Art 的折叠差异、完整原生分类与 39 桶分配、完整语言覆盖、实际模式顺序、特殊隐藏配方、编译后的 LOC2 和实机外观仍需按项目复核。`xml_scope_only` 只说明本次 XML 预算。
