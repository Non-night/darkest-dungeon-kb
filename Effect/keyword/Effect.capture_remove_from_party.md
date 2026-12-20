# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.capture_remove_from_party
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 原版 CaptureHag 写 1，CaptureBosun 省略该字段。该选项控制捕获后是否留在队列。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- 与 `.capture 1` 配合，写 `1` 使被捕获者暂时离开队列。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 捕获后的囚犯、容器承伤与释放的细节见专题 83。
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

# 来源与可信度
- 整合版 Effects!A139:D139
- Oni 校对版 Effects!A120
- 配置定位：`effects/base.effects.darkest:1614`。
- 相关专题：[83-Captor容器捕获崩溃边界](../../Mechanics/83-Captor容器捕获崩溃边界.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
