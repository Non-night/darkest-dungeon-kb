# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.capture
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 配好对应的空容器、满容器和释放条件。容器缺失或已满时再次使用捕获技能有崩溃风险。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.capture 1` 对当前目标发起捕获。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 巫婆的锅和狂信者的火刑架捕获后使英雄离队，船员勾锚则让英雄留在原队列。
# 常见错误
- 将捕获一律理解为移出队列。船员勾锚就保留被捕获者的位置。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1614`
```darkest
effect: .name "CaptureHag" .target "target" .chance 100% .capture 1 .capture_remove_from_party 1 .on_hit true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:435`
```darkest
effect: .name "Burn Hero 1" .target "target" .chance 100% .capture 1 .capture_remove_from_party 1 .on_hit true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1535`
```darkest
effect: .name "CaptureBosun" .target "target" .chance 100% .capture 1 .on_hit true .virtue_blockable_chance 100%
```

# 来源与可信度
- 整合版 Effects!A138:D138
- Oni 校对版 Effects!A119
- 原版 CaptureBosun 和 CaptureHag 见 effects/base.effects.darkest:1535,1614。
- 配置定位：`effects/base.effects.darkest:1535`。
- 相关专题：[83-Captor容器捕获崩溃边界](../../Mechanics/83-Captor容器捕获崩溃边界.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
