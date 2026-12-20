# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.unstealth
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 解除已存在的潜行，与技能无视潜行的 `.ignore_stealth` 分开。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.unstealth 1` 使目标显踪，解除潜行。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- `.ignore_stealth` 允许技能选择潜行者，不负责移除目标的潜行。
# 常见错误
- 把技能无视潜行当成移除潜行。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2152`
```darkest
effect: .name "Destealth" .target "target" .chance 100% .unstealth 1 .on_hit true .on_miss false
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:80`
```darkest
effect: .name "Destealth Performer" .target "performer" .chance 100% .unstealth 1 .on_hit true .on_miss false .apply_once true
```

# 来源与可信度
- 整合版 Effects!A197:D197
- Oni 校对版 Effects!A176
- 配置定位：`effects/base.effects.darkest:2152`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
