# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.trigger_limit_maximum_increase
# 分类
扩展/专项字段
# 参数类型
单个整数
# 参数约束
- 参数为单个整数，表示饰品可触发次数增加量的上限。
- 按原例用 `.target this_trinket`。新版 `.set_trigger_limit` 支持另一槽位，不足以证明本项也支持。
- 需要随机区间时与 `.trigger_limit_minimum_increase` 同时填写。
# 固定值 / 参数候选
- 单个整数
# 语义
- `.trigger_limit_maximum_increase <n>`：规定本次增加饰品可触发次数时，最多增加多少。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原生描述与减少次数使用同类短语格式；增加量 1–6 改成 12–34，整项多 2 字节。见专题 100 第 25.2 节 F112–F113。
- 官方组合最小值 `1` 与该字段 `6` 会随机增加 `1` 至 `6` 次可触发次数。
# 常见错误
- 把本次增减量的区间边界看成剩余次数的上下限。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:2`
```darkest
effect: .name "On Combat End This Trinket Trigger Limit increase"  .target "this_trinket" .curio_result_type "positive" .chance 100% .trigger_limit_minimum_increase 1 .trigger_limit_maximum_increase 6 .on_hit true .on_miss true .queue true .is_trigger_effect true
```

# 来源与可信度
- 整合版 Effects!A233:D233
- 整合版 Effects!A232:D233 的增加量区间与专题 48 的剩余次数说明。
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:2`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[47-饰品条目定义与装备Buff](../../Mechanics/47-饰品条目定义与装备Buff.md)
