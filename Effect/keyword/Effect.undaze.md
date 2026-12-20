# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.undaze
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 迷乱用 `.undaze 1`，眩晕用 `.unstun 1`。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.undaze 1` 解除目标的迷乱。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 迷乱在行动开始时起效。若要避免本次推迟，需在该判定前清理。
# 常见错误
- 把官方译名“晕眩”（daze）和眩晕（stun）的解除字段对调。
# 代码案例
以下为 Mod 写法示例。行为依据见上文与来源。
- Mod「Daze Framework」：`effects\daze.effects.darkest:119`
```darkest
effect: .name "daze_clear_halo" .target "performer" .skill_instant true .undaze 1 .on_hit true .on_miss true .has_description false
```
- Mod「Daze Dependency」：`effects\daze_framework.effects.darkest:75`
```darkest
effect: .name "daze_framework_clear_halo" .target "performer" .skill_instant true .undaze 1 .on_hit true .on_miss true .has_description false
```
- Mod「Daze Dependency」：`effects\daze_framework.effects.darkest:76`
```darkest
effect: .name "daze_framework_clear_halo_group" .target "performer_group" .skill_instant true .undaze 1 .on_hit true .on_miss true .has_description false
```

# 来源与可信度
- 整合版 Effects!A229:D229
- Oni 校对版 Effects!A208
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[09-initiative行动点](../../Mechanics/09-initiative行动点.md)
