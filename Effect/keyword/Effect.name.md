# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.name
# 分类
核心流程
# 参数类型
一个非空字符串
# 参数约束
- 含空格或制表符要加双引号。通常用简短的 ASCII 字母、数字、下划线，避免不同定义误用同名。
# 固定值 / 参数候选
- 一个非空字符串
# 语义
- Effect 的定义名，其他文件按同一个 ID 引用。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 同名分行时每行都要写 `.target`。同名行可合并，需独立执行的效果可改用不同 ID。
# 常见错误
- 引用拼写不一致，或给含空白的名称漏写双引号。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:57`
```darkest
effect: .name "Push 3D" .target "target" .push 3	.chance 130%	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:54`
```darkest
effect: .name "Push 3A" .target "target" .push 3 	.chance 100%	.on_hit true .on_miss false .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:55`
```darkest
effect: .name "Push 3B" .target "target" .push 3 	.chance 110%	.on_hit true .on_miss false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A3:D3
- Oni 校对版 Effects!A3
- Effect 定义基础与专题 18，知识库编写者 2026-11-05 确认分行目标要求。
- 配置定位：`effects/base.effects.darkest:13`。
- 相关专题：[18-Effect同名与分行](../../Mechanics/18-Effect同名与分行.md)
