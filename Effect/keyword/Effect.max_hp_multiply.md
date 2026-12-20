# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.max_hp_multiply
# 分类
Buff/战斗属性
# 参数类型
一个比例数值
# 参数约束
- 常规简写配 `.combat_stat_buff 1`。战斗属性先加后乘。
# 固定值 / 参数候选
- 一个比例数值
# 语义
- 按比例调整最大生命。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 比例修正以加算之后的最大生命为基数。上限降低到当前生命以下，英雄立即跟随，怪物要等治疗复位。上限本身的变化不触发生命反馈。
- 怪物难度加血与普通百分比修正先加算，不独立相乘。专题 53 第 290 条例：10 点基础、难度 +20%、最大生命 +100000%，结果 10012。
- 新版生命反馈size-0必须添加battle_modifier: .ignore_hp_scale true；可50血启动、最大HP提高至100不回血后继续，无需极小HP稀释。0.99/0.01空Effect sentinel仍须保留。
# 常见错误
- 把最大生命改变当成直接按同一数值治疗或扣除当前生命。
# 代码案例
以下为 Mod 写法示例。行为依据见上文与来源。
- Mod「无夜的原版饰品重置」：`effects\TR_hidden_trinkets.effects.darkest:6`
```darkest
effect: .name "NONTR_torch_of_flesh_qs0_hp_1" .target performer .combat_stat_buff 1 .max_hp_multiply 499900% .on_hit true .on_miss true
```
- Mod「「素质极高的正道骑士（+老祖强化）」」：`effects\STRANGE.effects.darkest:2145`
```darkest
effect: .name "ripper_max_hp" .target "performer" .chance 100% .combat_stat_buff 1 .max_hp_multiply 25% .duration -1 .on_hit true .on_miss false
```
- 社区 Mod Effect 配置对照（只作写法参考）
```darkest
effect: .name "JK_MHP_Debuff_A"  .target "target" .chance 120% .duration 1 .buff_duration_type combat_end .combat_stat_buff 1 .max_hp_multiply -0.20 .on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A54:D61
- Oni 校对版 Effects!A41
- 专题 14 战斗属性简写与加算、乘算顺序。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)、[53-最大生命值变化、当前生命与死门边界](../../Mechanics/53-最大生命值变化、当前生命与死门边界.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
