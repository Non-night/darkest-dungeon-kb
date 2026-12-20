# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

starving_damage_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 按比例修正持有者挨饿时受到的伤害。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`22`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 结构表限定使用通用型 Rule，不用只在施术或受术瞬间成立的 Rule。
# 引擎行为（重要）
- 不改变食物消耗；Build 28385 已在死门时完全硬减也能阻止被压成 0 的饥饿伤害致死。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:12818`，`TRINKET_NOSTARVEDMG`，只摘录属性字段。

```json
{"stat_type":"starving_damage_percent","stat_sub_type":"","amount":-1}
```
# 来源与可信度
- 整合版 Buff Types!A41:E45。专题 58、101。
