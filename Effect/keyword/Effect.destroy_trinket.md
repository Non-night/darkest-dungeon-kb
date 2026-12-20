# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.destroy_trinket
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 参数类型为字符布尔；使用 `true` 或 `false`。
- 同一逻辑 Effect 的 `.target` 必须为 `this_trinket`。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 参数为 `true` 时，销毁发起该 Effect 的饰品。
- 参数为 `false` 时，不启用销毁效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- `this_trinket` 指触发该 Effect 的饰品。佩戴者和另一装备槽不是同一个对象。
- 饰品 Trigger 的原生描述直接取词条，不套用 .gain_trinket 格式化短语的 63 字节上限。见专题 100 第 25.2 节 F113。
# 常见错误
- 把销毁发起饰品当成扣一次触发次数。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:9`
```darkest
effect: .name "Hero Killed Destroy this Trinket"  .target "this_trinket" .curio_result_type "positive" .chance 100% .destroy_trinket true .on_hit true .on_miss true .queue true .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A255:D255
- Fire’s Edge Modding Features 无夜译注表。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:9`。
- 相关专题：[48-饰品AdditionalEffects触发与顺序](../../Mechanics/48-饰品AdditionalEffects触发与顺序.md)、[47-饰品条目定义与装备Buff](../../Mechanics/47-饰品条目定义与装备Buff.md)
