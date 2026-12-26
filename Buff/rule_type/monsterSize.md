# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

monsterSize
# 分类
进攻型（施术）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 填目标体型下限，`string` 为空字符串。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 2, "string": ""}`（示例，不是枚举）。
# 语义
- 目标怪物体型大于等于 `float`。对群逐个判断；要精确筛选体型 2，可在相同条件下用 ≥2 和 ≥3 两项相减。
- Build 28385 自用技能 `effect_chance` 实测：`float: 1` 对本人和队友两个英雄都正反双空，不是普通假，也不是只对自己失效。未据此证明内部返回值。 [正反对照](../../Mechanics/78-actor_base_class目标判定.md#自用技能的目标-rule-对照)。
- 早期安全拉前曾用这一判定筛选目标。现行普通推拉可直接写距离，筛选体型仍可沿用；不结束回合时，size0 自灭后未更新动画仍可能挡鼠标，见专题 05、90。
- 例：施术者的 `move_chance` 修饰 `.pull` 时，检查的是该条拉前 Effect 最终指向的怪物。
- 旧推拉方案借四格上限简化条件：一号位怪物连续占格，若三号位是另一目标，一号位体型 ≥2 就只能是 2；若四号位是另一目标，体型 ≥3 就只能是 3。旧 P3 的四号位精确筛选用 ≥2 加 40000、≥3 减 40000 的 `debuff_chance` 相抵，不靠条件驱散或体型取反。临时 Buff ID 也不能让 `actorStatus` 来查。
- 这条进攻型 Rule 也能修饰非技能 Effect 的适用属性，不适合防御向 Buff。技能层看技能目标，Effect 层看最终目标。见专题 79、迂回表第 62 条 P1204/X1411，知识库编写者 2026-11-03 确认。
# 作用范围
- 进攻型（施术） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:5600`，`campingDMGLowBuffLargeMonsters`，只摘录Rule字段。

```json
{"rule_type":"monsterSize","is_false_rule":false,"rule_data":{"float":2,"string":""}}
```

# 来源与可信度
- 整合版 Buff Rules!B18:F22。 知识库编写者对进攻型 Rule 目标解析、monsterSize 阈值及 Rule 三态的补充；跨调用来源和通用刷新时机仍需逐项核对。 知识库编写者 2026-12-22 实测，见专题 78 自用技能对照。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`1`（打标存档第 389、391 行，游戏 Build 未核实）。
