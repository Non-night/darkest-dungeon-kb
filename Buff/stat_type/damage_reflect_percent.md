# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

damage_reflect_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 完整 Buff JSON 可留空，也可用下列官方拼法；不据此扩展 Effect 简写。
# 固定值 / 参数候选
- `reflected_dmg`（完整 Buff JSON）
# 语义
- 按持有者实际损失的生命向攻击者反伤。英雄生命扣至 0 截止；怪物可扣至负数。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`46`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 老兵水晶镜盾的完整 Buff 写 `reflected_dmg`；同文件第 878–881 行 `test_damage_reflect` 写空串。
- 反伤也是一种真伤，以反伤 Buff 承载者实际损失生命为计算基础；不能笼统说所有对象的溢出伤害均不计入。
- 英雄作为反伤 Buff 承载者，受到怪物直伤时，降到0生命后的溢出量不计入反伤。
- 怪物作为反伤 Buff 承载者，受到英雄直伤时，因当前生命可以进入负数，该部分生命损失计入反伤，因此英雄可能承受看似过量的反伤。
- 依据迂回表第10条P447-P449/X496-X498及第11条P455-P460/X505-X511的后续纠正，知识库编写者于2026-11-02确认同步修正。仅覆盖以上两条直伤路径，不外推DOT、地图伤害或其他调用。详见 Mechanics/59-反伤与生命溢出边界.md。
- 知识库编写者于2026-11-02澄清：谁掉血吃谁身上的易伤。初次伤害看承载反伤Buff者的易伤，反伤看承受反伤的原攻击者的易伤；不能对已确定的失血量再次乘承载者易伤。
- 易伤加成+1000%为11倍。已确定失血50、反伤100%、原攻击者+1000%易伤且无其他修正时，推导反伤550；原表500例不采为现行公式。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:1389`，`TRINKET_com_maa_mirror_shield_damage_reflect_30`，只摘录属性字段。

```json
{"stat_type":"damage_reflect_percent","stat_sub_type":"reflected_dmg","amount":0.3}
```
# 来源与可信度
- 整合版 Buff Types!A110:E110。专题 59、63；迂回表第 10、11 条。
