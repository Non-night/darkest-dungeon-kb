# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

stress_below
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 填压力阈值（原版示例 40，不写成 0.4），`string` 为空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 40, "string": ""}`（示例，不是枚举）。
# 语义
- 持有英雄当前压力 ≤ 阈值，取反为 >。原版填 40，恰好 40 也满足未取反的条件。怪物无压力；被心控移至怪物侧的英雄仍按英雄判定。
- 表中“百分比”不等于生命比例的 0–1 写法；原版填值见下方。未据此推断修改压力上限后会按何种比例折算。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/shared/buffs/rd.buffs.json:70`，`TRINKET_lifestyle_guide_stressbelow_STRESSDMG_B1`，只摘录Rule字段。

```json
{"rule_type":"stress_below","is_false_rule":false,"rule_data":{"float":40,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B43:F43。迂回表第 209 条，阿洛的临界值测试；专题 14。心控参见第 138 条。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`6`（打标存档第 725、727 行，游戏 Build 未核实）。
