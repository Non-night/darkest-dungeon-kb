# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

transfer_debuff_from_attacker_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 受攻击或反击时，持有者从攻击者身上偷取 `bsrc_skill` 源减益的概率。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`75`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 不是主动偷取。属性本身正值减益，负值、零值增益。攻击者在 AWR 抑制目标偷取增益的实测与清理见[专题 15](../../Mechanics/15-Buff源与真驱散.md#受击时被动偷取与-awr-抑制)。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:2234`，`TRINKET_xfer_debuffs_to_defender`，只摘录属性字段。

```json
{"stat_type":"transfer_debuff_from_attacker_chance","stat_sub_type":"","amount":0.5}
```
# 来源与可信度
- 整合版 Buff Types!A143:E144。专题 15；迂回表第 227 条 P3943–3964。
