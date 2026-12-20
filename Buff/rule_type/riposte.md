# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

riposte
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- 无需额外参数，`float` 写 0，`string` 写空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": ""}`（示例，不是枚举）。
# 语义
- 在持有者反击时生效，不能指定技能 ID。要修饰反击中附带的流血等效果，写在反击技能定义中；由 `.riposte_effect` 或反击三要素的 `riposte` Buff 带出的效果不吃对应修饰。反击减压即使写进技能本体仍是例外，详见专题 32。
- 同一 Effect ID 同时写在反击定义和附带入口只触发一次。不同开启 Effect 分别生成的不同附带效果可共存。
- `rule_type: riposte` 仅提供反击条件，不是反击第一要素。反击第一要素是 `stat_type: riposte` 的 Buff，副类型填要带出的 Effect ID。反击减压 +500% 的对照是 5 点对 30 点，详见专题 32。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/duelist/shared/buffs/duelist.buffs.json:79`，`DUELIST_START_RIPOSTEDMGLDEBUFF`，只摘录Rule字段。

```json
{"rule_type":"riposte","is_false_rule":false,"rule_data":{"float":0,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B7:F7。迂回表第 108–109、175 条，专题 14、32。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`25`（打标存档第 293、295 行，游戏 Build 未核实）。
