# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.max_hp_add
# 分类
Buff/战斗属性
# 参数类型
一个数值
# 参数约束
- 常规简写配 `.combat_stat_buff 1`。战斗属性先加后乘。
# 固定值 / 参数候选
- 一个数值
# 语义
- 按固定量增减最大生命。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 上限降低到当前生命以下，英雄立即跟随，怪物要等治疗复位。上限本身的变化不触发生命反馈。
# 常见错误
- 把最大生命改变当成直接按同一数值治疗或扣除当前生命。
# 代码案例
以下为 Mod 写法示例。行为依据见上文与来源。
- Mod「Surtr Class」：`effects\Surtr.effects.darkest:139`
```darkest
effect: .name "Surtr_T1_STAT" .target "performer" .chance 100% .buff_duration_type combat_end .duration 1 .combat_stat_buff 1 .max_hp_add 5 .damage_low_multiply 0.05 .damage_high_multiply 0.05 .on_hit true .on_miss false .queue true .has_description false
```

# 来源与可信度
- 专题 14 战斗属性简写与加算、乘算顺序。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)、[53-最大生命值变化、当前生命与死门边界](../../Mechanics/53-最大生命值变化、当前生命与死门边界.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
