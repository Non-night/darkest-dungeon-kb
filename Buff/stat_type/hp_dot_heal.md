# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hp_dot_heal
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 施加 Buff 型愈合。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`36`。
- `amount` 正值：不划为增益或减益（Buff 型 DOT）；负值：不划为增益或减益（Buff 型 DOT）；零值：不划为增益或减益（Buff 型 DOT）。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- Buff 型 DOT 异侧走减益判定，同侧通常不过抗；不由施加它的 Effect 生成该项自动描述。 施加量和所受量修正不改 Buff 型；同种持续时间修正可改它的时长。
- 迂回表第112条P1732–P1736/X2191–X2197补充：常规条件用法需remove_if_not_active=true使Rule控制DOT Buff存在；静态怪癖/饰品DOT若写false，原表观察为Rule不成立时仍触发，等效always。静态DOT被转移后可能不会自行重现，怪癖需重启或重新进化，饰品需重启或重新脱穿。该范围为原表历史观察，当前版本未复测，不推广其他来源/DOT。
- 文档明确修复Buff型愈合的字符串Rule崩溃与条件不成立时的施加pop；其他Buff型DOT同类问题可能也已修复，只是知识库编写者推测，未确认为全部修复。float Rule把持续回合数误作参数显示的旧问题也未由文档明确宣布修复。 来源：新版功能文档2026-11-05
- 两型 DOT 都允许负量，不允许负的最终时长。Effect 型初始负量不显示该项自动描述，初始负时长仍显示；这是施加 Effect 的描述，不是状态图标。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/runaway/shared/buffs/runaway.buffs.json:252`，`rw_run_hot_1`，只摘录属性字段。

```json
{"stat_type":"hp_dot_heal","stat_sub_type":"","amount":2}
```
# 来源与可信度
- 整合版 Buff Types!A93:E98。专题 17、66；整合版 Buff Types!C93:D98、D111；迂回表第 112、113 条。
