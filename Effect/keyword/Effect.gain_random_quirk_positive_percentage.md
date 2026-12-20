# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.gain_random_quirk_positive_percentage
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 参数为单个整数，按百分比填写正面怪癖出现概率；官方实例为 `75`。
# 固定值 / 参数候选
- 单个整数
# 语义
- 获得一个随机怪癖；参数为该怪癖是正面怪癖（黄癖）的概率百分比。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版写 `75`，意思是随机得到的怪癖有 75% 为正面。触发该 Effect 的概率另看 `.chance`。
# 常见错误
- 混淆抽取怪癖的正负类别与指定某个怪癖 ID。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:3`
```darkest
effect: .name "On Quest Complete Gain a random Quirk"  .target "performer" .curio_result_type "positive" .chance 100% .gain_random_quirk_positive_percentage 75 .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A236:D236
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:3`。
