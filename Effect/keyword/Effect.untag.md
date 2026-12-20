# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.untag
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 这里清理单位标记。站位记号另用 `.clear_rank_target`。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.untag 1` 清除目标的标记。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- `.tag 0` 只是不施加标记，不等于清掉目标已有的标记。
# 常见错误
- 用 `.tag 0` 清标记。清除目标标记用 `.untag 1`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1787`
```darkest
effect: .name "Clear Marked Target" .target "target" .chance 100% .untag 1	.on_hit true .on_miss true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:685`
```darkest
effect: .name "FlareClear 1" .target "performer_group_other" .chance 100% .unstun 1 .untag 1  .on_hit true .on_miss true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A78:D78
- Oni 校对版 Effects!A60
- 配置定位：`effects/base.effects.darkest:685`。
- 相关专题：[20-站位参数表达式](../../Mechanics/20-站位参数表达式.md)
