# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.requires_status
# 分类
扩展/专项字段
# 参数类型
单个字符串（keyStatus ID）
# 参数约束
- 单个字符串（keyStatus ID）。
# 固定值 / 参数候选
- 单个字符串（keyStatus ID）
# 语义
- 类似 requires_burning_target，检查目标是否具有所指定 keyStatus，如 bleeding。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 这是 Effect 前置条件，不是 Buff rule_type。是否检查 swap 前后对象及多功能 Effect 的作用粒度，文档未说明，不从 requires_burning_target 的专项结论直接外推。
# 常见错误
- 把 Effect 前置条件写成 Buff 的 Rule 字段。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A244:D249
- 新版《Darkest Dungeon Modding Update | Feature List》；知识库编写者2026-11-05要求采纳，文档优先。
- 原文 B033, B034。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
