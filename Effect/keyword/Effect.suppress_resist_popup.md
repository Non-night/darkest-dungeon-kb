# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.suppress_resist_popup
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 字符布尔（true／false）。
# 固定值 / 参数候选
- `true`
- `false`
# 语义
- `.suppress_resist_popup true` 隐藏该 Effect 被抵抗时的 Pop／浮字。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 知识库编写者2026-11-05设计建议：特别适合协助机制而不参与常规数值的辅助 Buff，如二段式检测条件、逻辑门、寄存器等；不把用途限定为列举的例子。
- 配合 Buff JSON 的 `suppress_apply_poptext: true`（成功施加不出现增益／减益Pop，但单独使用仍会显示抵抗Pop），可以同时减少辅助 Buff 成功／抵抗分支的演出噪声，大幅优化演出。此字段只隐藏抵抗浮字，不负责隐藏成功浮字；成功分支应另用已确认方法。
- 不改变实际施加率、抗性、条件分支或Buff是否成功；不等于需要把所有常规数值Buff的抵抗信息都隐藏。
- Win64 Build 28385 中：恐惧普通掷骰失败会跳抵抗，本字段可隐藏。燃烧和愈合普通掷骰失败无抵抗跳字。若另有 .force_resist_type，八种前置失败跳字均可隐藏，包括 death_blow 和 trap 的通用抵抗。详见 Mechanics/03-chance与抗性.md 和 Mechanics/19-Effect性质不够确定.md。
# 常见错误
- 把隐藏抵抗跳字当成取消抗性判定。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A265:D265
- 新版《Darkest Dungeon Modding Update | Feature List》；知识库编写者2026-11-05要求采纳，文档优先。
- 原文 B039, B040。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
