# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

has_buff
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填 `stat_type` 主类型，不填 Buff ID 或 `bsrc_*` 来源名。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": "riposte"}`（示例，不是枚举）。
# 语义
- 检查持有者有无当前生效且 amount > 0 的指定主类 Buff，不是精确 Buff ID 检测。存在副类型差分的主类，即使副类型可空也不能据此检出。决斗家的 `riposte` 为专项用法。
- `combat_stat_add`、`hp_heal_amount` 都有副类型差分。`riposte` 是整合表单列的反击源特例，原版决斗家填的字符串仍是 `riposte`，不是 `bsrc_riposte`。不能把它推广成按任意 Buff 来源检测。
- `rule_data.string` 填 `"guarded"` 无法探测 `.guard 1` 建立的被守护状态（Win64 Build 28385，G1）。老兵先被队友守护，再给自己挂此条件的最大生命 Buff。未测手写的 `stat_type: guarded` Buff 或字符串 `guarding`，也不能据此确定刷新时点。见[守护状态探测](../../Mechanics/19-Effect性质不够确定.md#用-has_buff-探测被守护状态)。
- 该 Rule 激活和失效的检测都有延迟；具体检查时点尚未确认，不能依赖本技能内刚施加或清除 Buff 后立刻反转。
- 做标志物时优先考虑 Rule 配合概率修正，核对正负极值和同类叠加（专题 03）。若使用 `has_buff`，先核对刷新时点和同类干扰。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/4964110_fires_edge/features/duelist/shared/buffs/duelist.buffs.json:107`，`DUELIST_ANTICIPATION_CRITBUFF1`，只摘录Rule字段。

```json
{"rule_type":"has_buff","is_false_rule":false,"rule_data":{"float":0,"string":"riposte"}}
```

# 来源与可信度
- 整合版 Buff Rules!B90:F90。无夜译注 Buffs!A22:C22；整合版 Buff Rules!E90:F90；决斗家原版静态实例。 Fire’s Edge Modding Features翻译（无夜译注）.xlsx：Buffs 工作表第 22 行；英文原表仅写 bsrc_riposte，译注补充了实际 string 含义与限制。 知识库编写者 2026-12-20 实机测试（Win64 Build 28385），见 `guard_tests_20261220` G1。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`18`（打标存档第 1517、1519 行，游戏 Build 未核实）。
