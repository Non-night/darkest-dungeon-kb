# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_carry_over_hp_min_percent
# 分类
扩展/专项字段
# 参数类型
一个生命比例
# 参数约束
- 作用于 set 变身。死亡变身同用途的 `death_class: .carry_over_hp_min_percent` 是另一个字段。
# 固定值 / 参数候选
- 一个生命比例
# 语义
- 给 set 变身继承的生命规定最低比例。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- size-0 spawn 内 set 的列表延续与生命/Buff 继承配置是不同问题；A→B 示例中腐蚀保留不证明任何配置都保留。省略默认值及 set 瞬间的 hp_reaction 触发细节未由本次补充确认。
# 常见错误
- 混淆 set 变身的生命继承下限与 `death_class:` 的 `.carry_over_hp_min_percent`。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A191:D191
- Oni 校对版 Effects!A170
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
