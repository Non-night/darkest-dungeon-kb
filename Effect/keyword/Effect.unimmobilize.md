# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.unimmobilize
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 解禁锢会作用于当时的状态。定时清理要防止误清后来施加的禁锢。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.unimmobilize 1` 解除目标的禁锢（定身）。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 模拟限时定身时，可以让同概率获得的附魔在对应回合结束时清理。若中途已换成一次新的定身，这样会误清新状态。
# 常见错误
- 定时解除时忽略中途解除并重新施加的另一段禁锢。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2079`
```darkest
effect: .name "unimmobilize" .target "target" .chance 100% .unimmobilize 1 .on_hit true .on_miss false	.queue false
```

# 来源与可信度
- 整合版 Effects!A124:D124
- Oni 校对版 Effects!A105
- 配置定位：`effects/base.effects.darkest:2079`。
- 相关专题：[60-size0实际位置与定身遮挡](../../Mechanics/60-size0实际位置与定身遮挡.md)
