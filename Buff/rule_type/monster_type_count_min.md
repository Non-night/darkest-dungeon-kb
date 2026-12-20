# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

monster_type_count_min
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 填正整数数量 X，`string` 填怪物类型 Y。数量 0 取反也不成立。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 1, "string": "vampire"}`（示例，不是枚举）。
# 语义
- 英雄持有时，场上至少有 X 个匹配 Y 类型的怪物即激活；取反查少于 X 个，查不存在用 1 取反。数量 0 正反均不生效。仍在场的普通 size0、死而不僵且匹配者均计数，连续 set 后例外。怪物持有者不激活。
- 血裔的镜子：场上至少 1 个 vampire 时持有者速度 +4。数量条件可在轮初生效；不要用只在攻击／挨打瞬间成立的条件替代它来改轮初排序。
- 判断英雄是否在常规战斗中：`rule_data.float: 1`、`rule_data.string: ""`、`is_false_rule: true`。场上有怪物且没有匹配空类型的单位时，0 < 1 成立。脱战后返回 `null`，取反不激活；战斗尚未结算但怪物已清空的时点另看。第 33 条 P888、P891–893。
- 只在战斗外留下净值：常驻 `always` 加一份数值，上一条件在战斗中加相反的数值。要求两条 Buff 都在，且属性确能精确抵消。这不是新的战斗外 Rule。第 33 条 P895–897，知识库编写者 2026-11-03 确认。
- 英雄身上的 `has_quirk`、`in_mode`、`monster_type_count_min` Buff 若写 `remove_if_not_active: true`，即使保存时条件满足，读档仍会丢失。迂回表第 33 条 P898、第 150 条 P2329–2341；这是提前移除，不是时长到期。
- 常规结束回合技能中途召出并击杀 size0，死而不僵但仍在场时仍计数，后续普通 `spawn` Effect 仍可调用。召唤和 set 是另一道检查：最终检查单位死而不僵时，要同时写 `.can_apply_on_death true` 和 `.can_apply_on_corpse true` 才能通过。尸体也按实际怪物类型（如 `corpse`）匹配。
- 知识库编写者 2026-09-19 补充：连续 set 变身后的 size0 多数不能正常计数。黑圣物有成功个例，其他人未能复现。精确次数、失败返回值和成功条件未知，不依赖取反来修复。见专题 28。
- 第 32 条 P882/X1030 的标志方案：用本 Rule 让怪物暂存减益施加率 Buff，因怪物持有不激活，不改变其施加率。特定技能中偷回英雄，再召出匹配类型的 size0 供检测。标志物仍是原属性，偷取可能误带其他 Buff；只在严格受控环境用，清理优先按 ID 定向驱散。知识库编写者于 2026-11-03 确认。
- 无夜的历史测试中，取反描述在 Buff 图标详情里合并，在饰品中分开；汉化可能只写“不包含”而省略阈值。原例没说明合并的 X 是否相同；不同阈值不要默认会合并（第 245 条 P4510–4511）。证据、字段名与数量推导见专题 11。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
原版／DLC `dlc/580100_crimson_court/features/crimson_court/shared/buffs/crimson_court.buffs.json:528`，`cc_trinket_speed_vs_vamps`，只摘录Rule字段。

```json
{"rule_type":"monster_type_count_min","is_false_rule":false,"rule_data":{"float":1,"string":"vampire"}}
```

# 来源与可信度
- 整合版 Buff Rules!B55:F56。专题 11、28；迂回表第 3、32、33、138、284 条。 本地配置案例检查与社区实测补充；知识库编写者2026-09-19关于连续set后计数例外与死而不僵set阻断的补充（size0-set-count-20260919、size0-set-dead-20260919），详见 Mechanics/28-spawn、生命反馈与size0执行链.md。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`32`（打标存档第 869、871 行，游戏 Build 未核实）。
