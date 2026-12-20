# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.can_apply_on_corpse
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数类型为字符布尔；官方 DLC 存在 `true` 写法。
- 此字段对一般尸体的独立作用仍未确认。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 目标死而不僵时，必须在同一 Effect 显式写 `.can_apply_on_death true .can_apply_on_corpse true`。若交换施受，检查交换后的施术者，即原 `.target` 映射单位。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 普通尸体与死而不僵不同。攻击技能击杀后继续作用于新生成的尸体，见 `.can_apply_on_death`。
- 知识库编写者2026-10-01提供通用 Effect 黑盒结论；狗贼二段式二号机召唤是依赖死亡门的专门例外，两个字段必须均省略或均false。
- 知识库编写者2026-10-01确认：所有Effect的死亡门均看 `.target` 映射出的最终检查单位；没有同时显式写 `.can_apply_on_death true .can_apply_on_corpse true` 时，死而不僵目标不生效。若 `.swap_source_and_target true`，实际检查的是交换后施术者，即原 `.target` 单位。两个 true 显式写出只放行这项检查，其他条件仍须满足。狗贼二段式靠死亡阻断二号机召唤，不能放行。
# 常见错误
- 把普通尸体、死而不僵或技能击杀后刚生成的尸体混作同一条件。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:124`
```darkest
effect: .name "On attack hit Burn"  .target "target" .curio_result_type "positive" .chance 100% .dotBurn 3 .dot_irresistible true .on_hit true .on_miss false .queue true .is_trigger_effect true .can_apply_on_death true .can_apply_on_corpse true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:123`
```darkest
effect: .name "On attack hit Burn 2"  .target "target" .curio_result_type "positive" .chance 100% .dotBurn 2 .dot_irresistible true .on_hit true .on_miss false .queue true .is_trigger_effect true .can_apply_on_death true .can_apply_on_corpse true
```

# 来源与可信度
- 整合版 Effects!A268:D268
- 专题 28，知识库编写者 2026-09-30、10-01 分别确认召唤和 set、通用死而不僵目标判定。
- 无夜译注补充：英文原表无此字段。
- 官方 Runaway Effect 的 `.can_apply_on_corpse true` 实例。
- 知识库编写者2026-09-30提供死而不僵目标的召唤/set双字段专项测试。
- 配置定位：`dlc/4964110_fires_edge/features/runaway/effects/runaway.effects.darkest:123`。
- 相关专题：[10-最后一杀与非直伤击杀](../../Mechanics/10-最后一杀与非直伤击杀.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
