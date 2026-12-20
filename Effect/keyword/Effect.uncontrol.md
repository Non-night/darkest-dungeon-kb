# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.uncontrol
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 目标选被控制者。解除心控与捕获释放分开处理。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.uncontrol 1` 对被控制者解除心控。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 要改的是被控制的单位。使用 `.swap_source_and_target true` 前后要核对实际受术者。
- 对被控英雄显式解除与受击后自动解除不同。不结束回合的技能前置解控有卡死记录，回合开始 Act-Out 自解则会立刻结束当前回合。见专题 22。
# 常见错误
- 试图用解除心控释放捕获容器中的英雄。
# 代码案例
以下为 Mod 写法示例。行为依据见上文与来源。
- Mod「浊心斯卡蒂--Skadi the corrupting heart」：`effects\red_sikadi.effects.darkest:156`
```darkest
effect: .name "uncontrol 1" .target "target" .chance 500% .uncontrol 1 .on_hit true .on_miss true
```
- Mod「「刻俄柏」Ceobe Class」：`effects\Ceobe.effects.darkest:91`
```darkest
effect: .name "Ceobe Uncontrol" .target "performer" .chance 10000% .uncontrol 1 .on_hit true .on_miss true .queue false .has_description false .apply_once true
```
- Mod「「森蚺」Eunectes Class」：`effects\Eunectes.effects.darkest:93`
```darkest
effect: .name "Eunectes Uncontrol" .target "performer" .chance 10000% .uncontrol 1 .on_hit true .on_miss true .queue false .has_description false .apply_once true
```

# 来源与可信度
- 整合版 Effects!A128:D128
- Oni 校对版 Effects!A109
- 相关专题：[22-心控机制](../../Mechanics/22-心控机制.md)
