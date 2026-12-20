# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

combat_stat_multiply
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 必须指定一种战斗属性；速度修改要在轮初排速时生效。须填写下列候选之一。
# 固定值 / 参数候选
- `max_hp`：最大生命
- `damage_low`：伤害下限
- `damage_high`：伤害上限
- `attack_rating`：命中（精准）
- `crit_chance`：攻击暴击率
- `defense_rating`：闪避
- `protection_rating`：防御
- `speed_rating`：速度
- `riposte_on_hit_chance`：被命中时反击概率
- `riposte_on_miss_chance`：成功闪避时反击概率
# 语义
- 对指定战斗属性作比例乘算。先计入固定值，再乘以（1＋同类比例修正之和）。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`3`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 两条反击概率按反击者被命中或成功闪避区分，不按第二、第三要素的编号区分。原表只在加法栏单列反击概率；乘法栏的两项来自结构候选，不代表原版有对应倍率实测。
- 副类型 max_hp 用于怪物时，狱火／血月难度修正与百分比 Buff 加算。第 290、291 条对照及 .ignore_hp_scale 见专题 53。
- 必须通过 `stat_sub_type` 指定被修改的战斗属性；它与 `combat_stat_add` 的结果不可互换，即使二者填写相同的 `amount`。
- 例如 `amount: 0.10` 表达 10% 方向的倍率修正，而不是固定增加 10 点精准／闪避。
- 所有 `combat_stat_*` 系战斗属性 Buff 都先结算固定值／add，再以加法结算后的结果计算百分比／multiply。例如基础闪避 100、固定 +1、再 +100% 时，最终为 202。
- Info 与界面中的精准、闪避常以百分号外观显示。若当前用户写“精准／闪避 +N%”等可同时解释为固定点数增加或比例提高的描述，必须先询问当前用户其意图，不能自行推断为 `combat_stat_multiply`。
- 作为 Effect 简写 Buff 时，应使用 `.buff_type combat_stat_multiply`、`.buff_sub_type <属性>` 与 `.buff_amount <数值>`；不要和 `.combat_stat_buff 1` 加 `.attack_rating_multiply` 等另一套字段结构混用。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:20`，`mortal_weakness_hp`，只摘录属性字段。

```json
{"stat_type":"combat_stat_multiply","stat_sub_type":"max_hp","amount":-0.05}
```
# 来源与可信度
- 整合版 Buff Types!A7:E15。专题 14、32、53；结构表 Buff 主副类型。
