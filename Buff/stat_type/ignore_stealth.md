# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

ignore_stealth
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 允许选择潜行目标，不移除潜行。新版可按 Rule 决定是否忽略潜行。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`73`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 新版功能文档2026-11-05
- 知识库编写者补充：道具使用一定会打断技能选中状态；因此文档所述点击技能后条件变化但选择未刷新的窗口，不包括中途已使用道具的情况。
- 技能选择时读取条件；选定后改变火光可能不刷新潜行可选性，需改选技能刷新。不会解除潜行或扩张技能其他合法目标条件。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:992`，`ignore_stealth`，只摘录属性字段。

```json
{"stat_type":"ignore_stealth","stat_sub_type":"","amount":1}
```
# 来源与可信度
- 整合版 Buff Types!A85:E85。专题 14、96。
