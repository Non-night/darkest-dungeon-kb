# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

has_quirk
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填怪癖或疾病 ID。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": "disease_vampire_wasting"}`（示例，不是枚举）。
# 语义
- 持有者具有指定怪癖或疾病；原版可查 `disease_vampire_wasting` 等疾病 ID。
- 英雄身上的 `has_quirk`、`in_mode`、`monster_type_count_min` Buff 若写 `remove_if_not_active: true`，即使保存时条件满足，读档仍会丢失。迂回表第 33 条 P898、第 150 条 P2329–2341；这是提前移除，不是时长到期。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/580100_crimson_court/features/crimson_court/shared/buffs/crimson_court.buffs.json:619`，`cc_trinket_wasting_hp_buff`，只摘录Rule字段。

```json
{"rule_type":"has_quirk","is_false_rule":false,"rule_data":{"float":0,"string":"disease_vampire_wasting"}}
```

# 来源与可信度
- 整合版 Buff Rules!B59:F59。 迂回表第 33 条 P898/X1050、知识库编写者 2026-11-03 确认；第 150 条 P2329–2341。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`31`（打标存档第 941、943 行，游戏 Build 未核实）。
