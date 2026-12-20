# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.description_tooltip_id
# 分类
扩展/专项字段
# 参数类型
一个本地化条目 ID
# 参数约束
- 单个字符串（本地化Entry ID）。
# 固定值 / 参数候选
- 一个本地化条目 ID
# 语义
- Effect 的 `.description_tooltip_id` 以指定本地化文本替换该 Effect 自动生成的描述。
- 即使 Effect 写 `.has_description false`，本字段仍生效。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 必须与Buff JSON同名字段分开：Buff amount占位符与合并／堆叠不能直接套用Effect。
- 2026-11-17技能路径已确认本字段自定义单项保留255个UTF-8字节，不含NUL；公共聚合及最终511，模式聚合255。单项先裁，后段容量不能救回已丢正文。
- 该研究未验证本字段与Buff相同的数值契约，也未覆盖饰品Trigger等其他调用方。完整边界见Mechanics/100-技能描述容量拼接排版与面板战斗可见性.md。
# 常见错误
- 以为 `.has_description false` 会一并隐藏 `.description_tooltip_id` 的自定义文字。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A264:D264
- 新版《Darkest Dungeon Modding Update | Feature List》；知识库编写者2026-11-05要求采纳，文档优先。
- 原文 B037, B038。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
