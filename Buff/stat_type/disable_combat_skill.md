# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

disable_combat_skill
# 分类
Buff `stat_type`；2026-11-05 新增
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- `stat_sub_type` 必填要禁用的技能 ID，不填技能属性或 Buff ID。
# 固定值 / 参数候选
- 按上面的用途填写副类型。
# 语义
- 按技能 ID 禁用。把持有者身上指向同一技能 ID 的有效 `amount` 正负求和。合计大于 0 才禁用该技能；小于或等于 0 不禁用。
## 存档数字 ID 与 amount 默认分类
- 新版说明未列出该主类的存档数字 ID 和默认增减益分类。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 例如同一技能 ID 下，+2 与 −1 合计 +1，仍禁用；+1 与 −1 正好抵消为 0，或 +1 与 −2 合计 −1，都不禁用。
- 与按技能属性禁用的 `disable_combat_skill_attribute` 判定阈值相同，不能据此推断两种禁用可以交叉抵消。
- 可按技能 ID 实现冷却、解锁，不受按属性禁用时定义模式的旧问题影响。知识库编写者在 Steam Win64 Build 28385 的 Mod 中实际验证了同一技能 ID 的正负值抵消到 0 后不再禁用。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"disable_combat_skill","stat_sub_type":"<技能 ID>","amount":1}
```
# 来源与可信度
- 整合版 2026.12.14 Buff Types!A81:E81、新版功能文档 B072–B073（字段与用法）；知识库编写者确认并在 Steam Win64 Build 28385 的 Mod 中实际验证正负相抵，见本条 amount_confirmation。专题 96。
