# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.requires_bsrc
# 分类
扩展/专项字段
# 参数类型
单个字符串（Buff来源ID）
# 参数约束
- 单个字符串（Buff来源ID）。
# 固定值 / 参数候选
- 单个字符串（Buff来源ID）
# 语义
- 检查目标是否具有指定 Buff Source；例如 bsrc_crit 用于检测暴击 Buff 来源。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 按来源检测，不是按某个 Buff ID；swap、来源中停用 Buff 的处理等细节未说明。
# 常见错误
- 把具体 Buff ID 当成 Buff 源 ID。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A250:D250
- 新版《Darkest Dungeon Modding Update | Feature List》；知识库编写者2026-11-05要求采纳，文档优先。
- 原文 B035, B036。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
