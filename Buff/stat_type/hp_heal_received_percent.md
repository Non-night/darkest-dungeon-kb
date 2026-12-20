# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_heal_received_percent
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
- 修正持有者受到的治疗量比例。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`8`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 常规生命治疗两端百分比hp_heal_percent与hp_heal_received_percent先加算后限幅；原版百分比系数0～2，上限关联全局规则heal_buff_percent_max=2.0。heal_buff_percent_min在规则资料中列为0，但知识库编写者2026-11-03明确治疗下限固定为0、不可变。后置hp_heal_amount另算，不将此写为总治疗量上限或彻底禁疗。与压力伤害stress_dmg_buff_min/max的全局限幅关联见Mechanics/27-治疗源与真吸血.md及Mechanics/54-极小乘极大数值迂回.md；迂回表第54条确认，非新实测。
- 可按 `stat_sub_type` 限定所受治疗来源；未限定来源的受疗修正还会参与真吸血等治疗的最终计算。详见：[治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)。
- 所受治疗百分比修正先于固定治疗量结算；即使压至 `-999999%`，也不能阻止后置的 `+1` 固定治疗量产生治疗。
- 新版新增固定受疗hp_heal_amount_received，旧无固定受疗说法不再适用。新版功能文档2026-11-05
# 常见错误
- 常规生命治疗先加算两端百分比修正，原版百分比系数限制为 0～2；固定治疗另算，极端负百分比不能封锁后置的固定值。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:2591`，`HPRECOVERY10`，只摘录属性字段。

```json
{"stat_type":"hp_heal_received_percent","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A3:E6。专题 27、96；迂回表第 54、192 条。
