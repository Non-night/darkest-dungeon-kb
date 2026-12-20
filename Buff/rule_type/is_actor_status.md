# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

is_actor_status
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填自身状态名。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- `string`：`tagged`、`poisoned`、`bleeding`、`stunned`、`virtued`、`afflicted`、`burning`、`dazed`
# 语义
- 检查持有者自身状态，探索中战内、战外均会判定。自身美德／折磨用 `virtued`、`afflicted` 专用 Rule。`dazed` 暂按合法写法，现版实际能否激活待测；旧版曾测得不生效。目标侧 `actorStatus` 判断迷乱则已确认。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:577`，`MAA_Bellow_CritReceived_1`，只摘录Rule字段。

```json
{"rule_type":"is_actor_status","is_false_rule":false,"rule_data":{"float":0,"string":"tagged"}}
```

# 来源与可信度
- 整合版 Buff Rules!B71:F78。Oni Buff Rules!E68；迂回表第 130 条 P1994；整合版 Buff Rules!D77。 2026-12-15 按合法写法处理（D130b）。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`42`（打标存档第 1229、1231 行，游戏 Build 未核实）。
