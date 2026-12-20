# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.guaranteed_town_event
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
- 参数为 `true` 时，将一个随机城镇事件加入队列。
- 参数为 `false` 时，不启用上述入队效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 当前资料尚未确认它在任务中的全部调用边界；不要据字段名扩展出指定事件 ID 或必定立即发生等语义。
- 随机城镇事件入队的基本说明来自 Fire’s Edge 表格；任务内调用边界尚未完全确认。
# 常见错误
- 把随机事件入队当成立即触发指定事件。
# 代码案例
- 官方 DLC `4964110_fires_edge`：`DarkestDungeon\dlc\4964110_fires_edge\effects\rd.effects.darkest:6`
```darkest
effect: .name "On Quest Complete Guaranteed Town Event"  .target "performer" .curio_result_type "positive" .chance 100% .guaranteed_town_event true .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A241:D241
- Fire’s Edge Modding Features 无夜译注表；原表对任务内行为保留疑问。
- 配置定位：`dlc/4964110_fires_edge/effects/rd.effects.darkest:6`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
