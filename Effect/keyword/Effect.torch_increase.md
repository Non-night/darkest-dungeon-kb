# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.torch_increase
# 分类
扩展/专项字段
# 参数类型
一个亮度变化量
# 参数约束
- 受到 `torch_increase_percent` 修正。常规写 `.queue true`，其他时序有红字。
# 固定值 / 参数候选
- 一个亮度变化量
# 语义
- 提高火把亮度，数值为亮度点数。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 全局亮度可用 `.target global`。
- 普通火把的基础增亮量另查全局规则 torch_item_light_restore，默认 25。专题 52 区分物品、Effect 与特殊火把设置。
- 知识库编写者确认（2026-09-20）：本加减光 Effect 不在 queue true 时序会红字报错。无专门时序设计要求时显式写 .queue true；省略默认 false。明确需要其他时序时保留设计并说明红字代价，不能把这一建议套到亮度 Buff。
# 常见错误
- 把亮度增减与压力、颜色滤镜的变化量混用。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:317`
```darkest
effect: .name "Light 1" .target "global" .chance 100% .curio_result_type "positive" .torch_increase 6	.on_hit true .on_miss true .apply_once true .queue true
```
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\features\runaway\effects\runaway.effects.darkest:23`
```darkest
effect: .name "RW Firefly Torch 1" .target "performer" .chance 100% .torch_increase 4 .on_hit true .on_miss true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:318`
```darkest
effect: .name "Light 2" .target "global" .chance 100% .curio_result_type "positive" .torch_increase 10	.on_hit true .on_miss true .apply_once true .queue true
```

# 来源与可信度
- 整合版 Effects!A100:D100
- Oni 校对版 Effects!A81
- 配置定位：`effects/base.effects.darkest:317`。
- 相关专题：[04-queue与AWR](../../Mechanics/04-queue与AWR.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
