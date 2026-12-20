# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

cure_poison_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 持有者作为施术者，修正其治愈目标腐蚀的成功率。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`49`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 同类治愈不能按实例逐条指定，治愈修正不阻止用偷取转移。
- 这是施术者侧修正：Buff 持有者释放含 `.cure_poison` 的相关 Effect 时，该 Buff 的 `amount` 与 Effect 自身的 `.chance` 直接加算；不是提高持有者被其他单位治愈腐蚀的概率。
- `amount: 1` 对应 100 个百分点，`amount: 0.1` 对应 10 个百分点。
- 腐蚀治愈不判定任何抗性；合算后的成功率不会再扣除目标的某种治愈抗性。该结论只针对治愈判定，不改变对应 DOT 的施加抗性。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
属性参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"stat_type":"cure_poison_chance","stat_sub_type":"","amount":0.1}
```
# 来源与可信度
- 整合版 Buff Types!A134:E139。专题 19、66。
