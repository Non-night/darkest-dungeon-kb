# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.clear_riposte
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`。
- 只有参数为 `1` 时才清除目标的反击；参数为 `0` 时等同于未填写该关键字。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.clear_riposte 1`：清除当前 Effect 目标的反击。
- `.clear_riposte 0`：不产生清除反击的效果。
# 作用范围
- 清除对象是当前 Effect 的最终目标。
# 引擎行为（重要）
- 只对 Effect 形式建立的反击有效；对由 Buff 三要素建立的反击无效。
# 常见错误
- 将 `.clear_riposte 0` 当作会清除反击。
- 认为该字段可以清除由 Buff 三要素建立的反击。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2145`
```darkest
effect: .name clear_riposte_target .target "target" .chance 100% .clear_riposte 1 .on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2146`
```darkest
effect: .name clear_riposte_performer .target "performer" .chance 100% .clear_riposte 1 .on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A95:D95
- Oni 校对版 Effects!A76
- 原版 Effect：`DarkestDungeon\effects\base.effects.darkest:2145-2146`。
- 知识库编写者补充的 `.clear_riposte` 参数语义说明。
- 配置定位：`effects/base.effects.darkest:2145`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
