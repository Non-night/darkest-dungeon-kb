# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

actorStatus
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填目标状态名。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- `string`：`tagged`、`poisoned`、`bleeding`、`stunned`、`virtued`、`afflicted`、`burning`、`dazed`
# 语义
- 检查技能目标或 Effect 最终目标的状态，群体按目标分别判定。新版可用 `dazed` 判断目标迷乱；不能区分旧迷乱与本次刚施加的迷乱。固定查持有者自身用 `is_actor_status`；目标恰为本人时 `actorStatus` 也可成立。两者的版本依据不同。
- Build 28385 自用技能 `effect_chance` 实测：本人挂标记、流血、腐蚀、燃烧时，`tagged`、`bleeding`、`poisoned`、`burning` 都成立，队友均只取反成立。双方未具备的 `stunned`、`dazed`、`virtued`、`afflicted` 只有取反成立，未测阳性。 [正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
- Buff 在施术者身上。修饰技能加伤、穿甲时查当前技能目标的状态；修饰腐蚀概率时查该 Effect 最终受术者的状态。
- 实测鼠标触碰任一怪物的碰撞箱时也会判断一次。是否为了更新攻击面板只是推测。
- 这条进攻型 Rule 也能修饰非技能 Effect 的适用属性，不适合防御向 Buff。技能层看技能目标，Effect 层看最终目标。见专题 79、迂回表第 62 条 P1204/X1411，知识库编写者 2026-11-03 确认。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:908`，`on_crit_dmgl_marked`，只摘录Rule字段。

```json
{"rule_type":"actorStatus","is_false_rule":false,"rule_data":{"float":0,"string":"tagged"}}
```
### 技能层：施术者持有穿甲 Buff，检查技能目标是否眩晕（Buff 与英雄 Info 分文件片段）
```text
{
  "id": "KB_actorStatus_stunned_skill_pen",
  "stat_type": "ignore_protection",
  "stat_sub_type": "",
  "amount": 0.5,
  "remove_if_not_active": false,
  "rule_type": "actorStatus",
  "is_false_rule": false,
  "rule_data": {"float": 0.0, "string": "stunned"},
  "is_clear_debuff_valid": false,
  "has_description": true
}
// 该 Buff 已存在于施术者后，技能目标仍由技能本身提供。
combat_skill: .id "KB_attack" .level 0 .type "melee" .atk 100% .dmg 0% .crit 5% .launch 4321 .target 1234

```
### Effect 层：施术者持有腐蚀概率 Buff，检查最终受术者是否眩晕（Buff 与 Effect 分文件片段）
```text
{
  "id": "KB_actorStatus_stunned_poison_chance",
  "stat_type": "poison_chance",
  "stat_sub_type": "",
  "amount": 0.5,
  "remove_if_not_active": false,
  "rule_type": "actorStatus",
  "is_false_rule": false,
  "rule_data": {"float": 0.0, "string": "stunned"},
  "is_clear_debuff_valid": false,
  "has_description": true
}
// 该 Buff 已存在于施术者后，actorStatus 检查下面这个 Effect 的 target。
effect: .name "KB_poison" .target "target" .chance 100% .dotPoison 3 .duration 3 .on_hit true .on_miss false

```
# 来源与可信度
- 整合版 Buff Rules!B10:F17。整合版 Buff Rules!E10、D16；专题 19，Win64 Build 28385 单机。迂回表第 130 条 P1994 不能代表新版。 知识库编写者对目标类 Rule 悬停判定的实测与推测说明。 知识库编写者 2026-12-22 实测，见专题 78 自用技能对照。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`13`（打标存档第 365、367 行，游戏 Build 未核实）。
