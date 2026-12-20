# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.requires_burning_target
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
- 参数为 `true` 时，该 Effect 仅能对处于燃烧状态的目标生效。
- 参数为 `false` 时，不启用上述燃烧目标条件。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 知识库编写者确认（2026-11-04）：同一Effect同时写 .swap_source_and_target true 与 .requires_burning_target true 时，燃烧条件检查的是交换前的原始target，即交换后成为施术者的那个单位；不是原施术者（交换后的受术者）。这只确认该组合的检测对象，不推断内部执行时点，也不推广至其他requires条件或Buff Rule。
# 常见错误
- 把关闭燃烧条件看成启用相反条件。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A242:D242
- Fire’s Edge Modding Features 无夜译注表。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
