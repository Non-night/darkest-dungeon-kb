# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

combat_stat_add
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
- 对指定战斗属性作固定量加算。先计入固定值，再乘以（1＋同类比例修正之和）。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`2`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 受击（被命中）与成功闪避时的反击概率是两条独立属性。两者是反击第二、第三要素，没有固定编号，通常直接称受击反击率、闪避反击率。附带的 Effect ID 写在反击第一要素（`stat_type: riposte`）的副类型里。
- 降低英雄最大生命至 0 的死门例外见专题 53。
- 必须通过 `stat_sub_type` 指定被修改的战斗属性；它与 `combat_stat_multiply` 的结果不可互换，即使二者填写相同的 `amount`。
- `amount` 使用相应属性的内部单位。已明确：当 `stat_sub_type` 为 `attack_rating` 或 `defense_rating` 时，文件值 `0.01` 对应游戏内显示的 1 点精准或闪避，`0.10` 对应 10 点，`1` 对应 100 点。该换算目前只明确适用于精准与闪避，不得擅自推广到其他副类型。
- 所有 `combat_stat_*` 系战斗属性 Buff 都先结算固定值／add，再以加法结算后的结果计算百分比／multiply。
- Info 与界面中的精准、闪避常以百分号外观显示，但这不意味着“精准／闪避 +N%”必然属于倍率修正。若当前用户描述既可能指固定增加 N 点，也可能指按当前属性提高 N%，必须先询问当前用户，不能自行选择实现。
- 作为 Effect 简写 Buff 时，应使用 `.buff_type combat_stat_add`、`.buff_sub_type <属性>` 与 `.buff_amount <数值>`；不要和 `.combat_stat_buff 1` 加 `.attack_rating_add` 等另一套字段结构混用。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:107`，`build_to_finale_crit`，只摘录属性字段。

```json
{"stat_type":"combat_stat_add","stat_sub_type":"crit_chance","amount":0.08}
```
# 来源与可信度
- 整合版 Buff Types!A16:E26。专题 14、32、53；结构表 Buff 主副类型。
