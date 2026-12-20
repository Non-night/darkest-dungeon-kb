# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.clearDotStress
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`。
- 只有参数为 `1` 时才清除目标的持续压力；参数为 `0` 时等同于未填写该关键字。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.clearDotStress 1`：清除当前 Effect 目标的持续压力。
- `.clearDotStress 0`：不产生清除效果。
# 作用范围
- 清除对象是当前 Effect 的最终目标。
# 引擎行为（重要）
- 第 165 条还列出闪回开始来源。转移能移走不能常规治愈的恐惧，两条路径分开判断。
- 某些特定 Buff 源的持续压力不能被该字段清除，例如部分扎营型来源。
- 只有 `.clearDotStress 1` 才清除持续压力，写 `0` 等同于未写。
# 常见错误
- 将 `.clearDotStress 0` 当作会清除持续压力。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1941`
```darkest
effect: .name "laudanum" .target "performer" .item 1 .chance 100% .clearDotStress 1
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:16`
```darkest
effect: .name "district_laudanum_override" .target "performer" .item 1 .duration 3 .chance 100% .clearDotStress 1 .buff_ids laudanum2_stress_buff
```

# 来源与可信度
- 整合版 Effects!A76:D76
- Oni 校对版 Effects!A58
- 原版 Effect：`DarkestDungeon\effects\base.effects.darkest:1941`。
- 知识库编写者补充的 `.clearDotStress` 参数语义说明。
- 配置定位：`effects/base.effects.darkest:1941`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)
