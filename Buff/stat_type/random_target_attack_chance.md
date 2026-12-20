# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

random_target_attack_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正单体进攻技能在合法目标中随机选取的概率，不改变 AOE 目标。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`77`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 同类正负值可以相抵；普通攻击中 AWR 新取得的随机化赶不上当前选定目标。
- 第 265 条 P4949–4950：极大负值也不能取消技能 .target ?1234 自带的随机选人。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:1428`，`TRINKET_com_cru_non_euclidean_hilt_random_target_5`，只摘录属性字段。

```json
{"stat_type":"random_target_attack_chance","stat_sub_type":"","amount":0.05}
```
# 来源与可信度
- 整合版 Buff Types!A141:E142。专题 14。
