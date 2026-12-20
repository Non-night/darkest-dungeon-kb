# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

stress_on_miss
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 完整 Buff JSON 可留空，也可用下列官方拼法；不据此扩展 Effect 简写。
# 固定值 / 参数候选
- `STRESS_AMOUNT`（完整 Buff JSON）
# 语义
- 持有者的技能被闪避时自身加压。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`80`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 官方 `QUIRK_perfectionist_D` 写 5 点，不是 5% 或 +500%。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:538`，`QUIRK_perfectionist_D`，只摘录属性字段。

```json
{"stat_type":"stress_on_miss","stat_sub_type":"STRESS_AMOUNT","amount":5}
```
# 来源与可信度
- 整合版 Buff Types!A106:E106。
