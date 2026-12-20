# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.riposte_validate
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 农庄原版 `Farmer Riposte On` 确有 `.riposte_validate false`。要让攻击技能无法被反击，直接在技能上写 `.can_be_riposted false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 原表将它解释为反击检查开关，又注明此用法已弃用。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版保留了显式关闭的实例，不能据此证明打开后仍有旧表的作用。
# 常见错误
- 把此开关当作进攻技能的 `.can_be_riposted`。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:55`
```darkest
effect: .name "Farmer Riposte On" .target "target"  .chance 100% .riposte 1 .riposte_validate false .riposte_on_hit_chance_add 100% .riposte_on_miss_chance_add 100% .duration 2 .on_hit true .on_miss true .damage_low_multiply -40% .damage_high_multiply -40% .crit_chance_add 0%
```

# 来源与可信度
- 整合版 Effects!A218:D218
- Oni 校对版 Effects!A197
- 整合版 Effects!C218 与农庄 color_of_madness.effects.darkest:55。保留配置实例，独立行为不明。
- 配置定位：`dlc/735730_color_of_madness/effects/color_of_madness.effects.darkest:55`。
- 相关专题：[31-英雄标签、同队限制、死门与技能选择](../../Mechanics/31-英雄标签、同队限制、死门与技能选择.md)、[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
