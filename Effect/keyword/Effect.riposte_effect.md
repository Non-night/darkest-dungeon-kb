# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.riposte_effect
# 分类
反击
# 参数类型
一个附加 Effect ID
# 参数约束
- 一个反击 Buff 只能有一个副类型；同一条／同名逻辑 Effect 中不能靠多个 `.riposte_effect` 构造多个附带 Effect。
- 多参数形式的现有测试记录为只有第一个参数生效。
# 固定值 / 参数候选
- 一个附加 Effect ID
# 语义
- 给 `.riposte 1` 生成的反击第一要素（`stat_type: riposte`）指定副类型，填反击时要调用的 Effect ID。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 反击技能本体与反击 Buff 的附加入口出现同一个 Effect ID 时，反击只触发一次。`riposte` Rule 对技能本体和附带入口的适用范围见专题 14。
- 不同 Effect 各产生一条反击 Buff，可以分别触发不同的附带 Effect。相同 ID 同时出现在 `.riposte_effect` 与 `riposte_skill: .effect` 时只触发一次。
- 指定反击 Buff 的副类型；不同 Effect 生成的多个反击 Buff 可以在反击时分别触发各自的附带 Effect。
# 常见错误
- 把开启反击、指定附带 Effect 与定义 `riposte_skill:` 当成同一件事。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:19`
```darkest
effect: .name "Riposte Example"  .target "performer" .curio_result_type "positive" .chance 100% .riposte 1 .riposte_on_hit_chance_add 100% .riposte_on_miss_chance_add 100% .on_hit true .on_miss true .duration 2 .damage_low_add 0.01 .damage_high_add 0.01 .attack_rating_add 0.01 .crit_chance_add 5% .riposte_effect "Wyrd Bleed 5"
```

# 来源与可信度
- 整合版 Effects!A94:D94
- Oni 校对版 Effects!A75
- 配置定位：`effects/base.effects.darkest:19`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)、[92-附魔自附魔时序与 AWR 边界](../../Mechanics/92-附魔自附魔时序与%20AWR%20边界.md)
