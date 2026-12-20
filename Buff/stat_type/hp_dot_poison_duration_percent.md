# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_dot_poison_duration_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 按比例修正持有者施加的腐蚀持续时间。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`55`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 同种时长修正影响 Effect 和 Buff 两型。按施加时状态确定，不追溯已挂上的 DOT；最终时长为负不能施加，为 0 时非燃烧 DOT 仍触发一次。
- 自 2026-08-19 更新后，该类外放持续时间修正不再只作用于 Effect 型 DOT；Buff 型 DOT 同样受其影响。
- 多个同类持续时间 Buff 的数值先相互加算，再修正持续时间；计算产生非整数时四舍五入。例如 `amount: 0.5` 表示施加持续时间增加 50%。
- 知识库编写者更正（入库日期 2026-10-17）：任意 DOT 的最终施加持续时间为负时，都无法成功施加。因此，负向 DOT 持续时间修正不再构成此前所述“产生永久 DOT”的安全问题；旧版负持续时间转为永久 DOT 的说法已被本结论取代。这里检查最终施加持续时间，不是仅凭修正 Buff 的 amount 为负判断施加失败；不得将此结论推广到普通非 DOT Buff。
- 最终修正恰为 `-100%` 时仍可正常尝试施加 DOT；若施加成功，持续时间为 0 的非燃烧 DOT 会生效一次后消失。因此对非燃烧 DOT 而言，持续 0 次在实际触发次数上可近似等同持续 1 次。
- 除燃烧外，上述 DOT 的默认持续类型均为 `before_turn`；燃烧不适用这里的‘持续 0 次仍触发一次’结论。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:2195`，`blight_duration_50percent_increase`，只摘录属性字段。

```json
{"stat_type":"hp_dot_poison_duration_percent","stat_sub_type":"","amount":0.5}
```
# 来源与可信度
- 整合版 Buff Types!A111:E131。专题 17、66；整合版 Buff Types!D111 后段及本行。
