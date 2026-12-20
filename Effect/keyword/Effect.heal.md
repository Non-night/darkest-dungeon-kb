# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.heal
# 分类
扩展/专项字段
# 参数类型
一个治疗量
# 参数约束
- `.heal 0` 不执行。要经过治疗流程且结果为 0，可先压低所受治疗，再给正值治疗。与减压同行时把 `.healstress` 写在前。
# 固定值 / 参数候选
- 一个治疗量
# 语义
- 按固定基础值治疗最终目标。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 百分比修正先结算，固定值修正在后，正治疗向上取整。用治疗复位怪物生命时另查专题 53。
- Effect 只跟一个固定值。区间治疗写在 Info 友方技能上；技能 `.heal 30 20` 固定取前值 30，不交换上下限。见专题 27。
- 同一行 .heal 或 .heal_percent 与 .buff_ids 并存时，先治疗再施加 Buff，不看两者书写先后。要按提高后的上限回血须拆成不同 Effect 并先执行增益。见专题 27 第 238 条对照。
# 常见错误
- 同一行先写 `.heal` 再写 `.healstress`，导致固定生命治疗不生效。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:499`
```darkest
effect: .name "Transform_HealSelf_1" .target "performer" .curio_result_type "positive" .chance 100% .heal 5		.on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:500`
```darkest
effect: .name "Transform_HealSelf_2" .target "performer" .curio_result_type "positive" .chance 100% .heal 6		.on_hit true .on_miss false	.queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:501`
```darkest
effect: .name "Transform_HealSelf_3" .target "performer" .curio_result_type "positive" .chance 100% .heal 7		.on_hit true .on_miss false	.queue true
```

# 来源与可信度
- 整合版 Effects!A65:D65
- Oni 校对版 Effects!A50
- 整合版 Effects!C65、D51 与迂回表第 114 条。 区间写法对照：整合版 Info & Art!E34。
- 配置定位：`effects/base.effects.darkest:334`。
- 相关专题：[27-治疗源与真吸血](../../Mechanics/27-治疗源与真吸血.md)、[53-最大生命值变化、当前生命与死门边界](../../Mechanics/53-最大生命值变化、当前生命与死门边界.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
