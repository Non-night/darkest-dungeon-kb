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
- 对无副类型的主类，检查持有者当前合计值是否严格大于 0。[高度可信] Win64 Build 28385：不查单条 `amount` 或 Buff ID。`riposte` 另判。
- 例如英雄的 `remove_negative_quirk_chance` 同时有 `+0.1` 和 `−0.1`，合计为 0，未取反时不成立；合计为负也不成立。怪物不累加此项。
- `combat_stat_add`、`hp_heal_amount` 有副类型差分，留空也检不出。决斗家查反击源填 `riposte` 而非 `bsrc_riposte`，不推广到其他来源。
- Build 28385（G1）：填 `"guarded"` 无法探测 `.guard 1` 建立的被守护状态。未测手写 `stat_type: guarded` 或字符串 `guarding`，不确定刷新时点。见[老兵自挂最大生命 Buff 对照](../../Mechanics/19-Effect性质不够确定.md#用-has_buff-探测被守护状态)。
- 已有 Rule 的激活与失效都曾延迟。NeMeSiS 实测 [直伤前挂标记、死亡附魔读取](../../Mechanics/15-Buff源与真驱散.md#实例直伤前标记与死亡附魔)未见延迟，不保证其他场合也立即刷新。
- 标志物优先考虑 Rule 配合概率修正，核对正负极值和同类叠加（专题 03）。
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
- 普通分支与正负叠加见专题 15。整合版 Buff Rules!B90:F90；Fire’s Edge Modding Features翻译（无夜译注）.xlsx Buffs!A22:C22，英文原表仅写 bsrc_riposte，译注补充实际 string 含义与限制；原版决斗家配置。知识库编写者 2026-12-20 实机测试（Win64 Build 28385）（G1）。NeMeSiS 的条件限定测试见专题 15，游戏 Build 未核实。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`18`（打标存档第 1517、1519 行，游戏 Build 未核实）。
