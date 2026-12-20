# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_heal_amount
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 按治疗来源筛选，留空则不限治疗源。副类型可为 `""`，非空时在下列候选中选择。
# 固定值 / 参数候选
- `hero_skill`
- `hero_skill_multi_target`
- `monster_skill`
- `monster_skill_multi_target`
- `camp_skill`
- `camp_skill_multi_target`
- `companion`
- `eat`
- `act_out`
- `damage_heal`
- `effect`
- `flashback`
- `dot`
- `curio`
# 语义
- 修正施术者造成的固定治疗量。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`6`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 真吸血极大固定治疗量可以使绿色跳字变负或为 0，实测仍正常回复；第 298 条的数值对照见专题 56。
- 治疗源由对应 Effect 的 `.source_heal_type` 或调用方式决定；逐项说明见：[治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)。
- 治疗量先结算治疗造成量／所受量等百分比修正，最后才结算本字段的固定治疗量；顺序与 `combat_stat_*` 系 Buff 相反。
- 因此极端负百分比治疗量不能封锁后置固定治疗；即使百分比修正达到 `-999999%`，`+1` 固定治疗量仍可产生 1 点治疗。
- 新版新增固定受疗hp_heal_amount_received，旧无固定受疗说法不再适用。新版功能文档2026-11-05
# 常见错误
- 常规生命治疗先加算两端百分比修正，原版百分比系数限制为 0～2；固定治疗另算，极端负百分比不能封锁后置的固定值。
# 代码案例
只示意主副类型；完整定义还须填写数值 `amount`、Rule 等字段。

```json
{"stat_type":"hp_heal_amount","stat_sub_type":""}
```
# 来源与可信度
- 整合版 Buff Types!A3:E6。专题 27、96；迂回表第 54、192 条。
