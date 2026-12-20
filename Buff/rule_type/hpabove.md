# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

hpabove
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 填当前生命／最大生命的阈值，`string` 为空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0.75, "string": ""}`（示例，不是枚举）。
# 语义
- 持有者当前生命比例 ≥ 阈值；取反为 <。例如 1 含满血。最大生命为零时两种写法均不激活。
- 怪物会出现负血或当前生命超过新上限，因此负阈值或高于 1 的阈值也可能有意义；最大生命为零的两项抵消写法见专题 14。
- 在通常的 0～1 生命比例内，阈值大于 1 时未取反不会成立，阈值小于等于 0 时取反不会成立。这是可达条件，不是参数语法边界。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:15626`，`TRINKET_hpabove_DEF_B1`，只摘录Rule字段。

```json
{"rule_type":"hpabove","is_false_rule":false,"rule_data":{"float":0.75,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B39:F39。迂回表第 209 条，阿洛的临界值测试；专题 14。最大生命为 0 与怪物例外另见第 208 条。 知识库编写者对生命比例 Rule 阈值边界的补充说明。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`5`（打标存档第 629、631 行，游戏 Build 未核实）。
