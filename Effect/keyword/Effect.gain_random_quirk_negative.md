# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.gain_random_quirk_negative
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数类型为字符布尔；使用 `true` 或 `false`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 参数为 `true` 时，必定获得一个随机负面怪癖（红癖）。
- 参数为 `false` 时，不启用上述保证负面怪癖的效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- `true` 固定的是负面类别，具体怪癖仍随机选择。
# 常见错误
- 混淆抽取怪癖的正负类别与指定某个怪癖 ID。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:4`
```darkest
effect: .name "On Quest Complete Gain a negative Quirk"  .target "performer" .curio_result_type "positive" .chance 100% .gain_random_quirk_negative true .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A237:D237
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:4`。
