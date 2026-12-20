# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.skips_endless_wave_curio
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 农庄 `start_endless` 写 `.target global .skips_endless_wave_curio true`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 用于奇物触发后跳过无尽模式的波次。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 该实例是无尽模式的奇物入口，其他场景的效果未明确。
# 常见错误
- 把农庄波次间奇物选项推到一般随机副本奇物。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:225`
```darkest
effect: .name start_endless .target "global" .chance 100% .skips_endless_wave_curio true .on_hit true .on_miss false .queue true .curio_result_type "none"
```

# 来源与可信度
- 整合版 Effects!A212:D212
- Oni 校对版 Effects!A191
- 农庄 color_of_madness.effects.darkest:225。
- 配置定位：`dlc/735730_color_of_madness/effects/color_of_madness.effects.darkest:225`。
