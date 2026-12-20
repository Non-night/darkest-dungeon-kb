# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.unstun
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 眩晕用 `.unstun 1`，迷乱用 `.undaze 1`。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.unstun 1` 解除目标的眩晕。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 在技能中先眩晕再迷乱，与先解除眩晕再迷乱是不同的状态顺序；眩晕期间免疫迷乱。
# 常见错误
- 把官方译名“晕眩”（daze）和眩晕（stun）的解除字段对调。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2060`
```darkest
effect: .name "Clear Stunned Target" .target "target" .chance 100% .unstun 1	.on_hit true .on_miss true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:685`
```darkest
effect: .name "FlareClear 1" .target "performer_group_other" .chance 100% .unstun 1 .untag 1  .on_hit true .on_miss true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A81:D81
- Oni 校对版 Effects!A63
- 配置定位：`effects/base.effects.darkest:685`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[09-initiative行动点](../../Mechanics/09-initiative行动点.md)
