# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

in_activity
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填活动 ID。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- `string`：`meditation`、`prayer`、`flagellation`、`bar`、`gambling`、`brothel`、`treatment`、`disease_treatment`
# 语义
- 英雄在指定城镇活动中：`meditation` 冥想、`prayer` 祈祷、`flagellation` 苦修、`bar` 酒吧、`gambling` 赌博、`brothel` 妓院、`treatment` 怪癖治疗、`disease_treatment` 疾病治疗。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:6416`，`town_event_in_activity_meditation_stress_heal`，只摘录Rule字段。

```json
{"rule_type":"in_activity","is_false_rule":false,"rule_data":{"float":0,"string":"meditation"}}
```

# 来源与可信度
- 整合版 Buff Rules!B26:F33。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`24`（打标存档第 485、487 行，游戏 Build 未核实）。历史剧院实例中另有 24 配 heroic_end。四份较早名册的剧院记录也报 24，但未取得写档时的完整定义；不能据此断定它们当时检查城镇活动。
