# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.performer_rank_target
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 实施技能需要 AI 按 `rank_target` 选位，并清理部署的记号。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.performer_rank_target 1` 给目标当前站位部署记号，换位后记号留在原位。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 实施技能不无视潜行时，记号位全潜行可阻止额外行动，常规回合则可能错位。
# 常见错误
- 混淆部署站位记号、AI 读取记号、清除记号与检查当前目标的站位。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2082`
```darkest
effect: .name "Rank Target Enemy 1" .target "target" .chance 100% .performer_rank_target 1 .on_hit true .on_miss true
```

# 来源与可信度
- 整合版 Effects!A169:D169
- Oni 校对版 Effects!A150
- 原版 effects/base.effects.darkest:2082，迂回表第 167 条。
- 配置定位：`effects/base.effects.darkest:2082`。
- 相关专题：[20-站位参数表达式](../../Mechanics/20-站位参数表达式.md)、[94-怪物 AI 机制与原版配置对照](../../Mechanics/94-怪物AI原表全量记录与补充说明.md)
