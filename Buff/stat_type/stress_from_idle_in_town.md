# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

stress_from_idle_in_town
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 完整 Buff JSON 可留空，也可用下列官方拼法；不据此扩展 Effect 简写。
# 固定值 / 参数候选
- `STRESS_AMOUNT`（完整 Buff JSON）
# 语义
- 过周时给留在名册中、没出征且没参加建筑活动的闲置英雄增加压力。酒馆、教堂、疗养院等活动中的英雄不算闲置。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`81`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 结构表限定使用通用型 Rule，不用只在施术或受术瞬间成立的 Rule。
# 引擎行为（重要）
- 官方 `QUIRK_antsy_D` 写 20 点，不是活动副作用概率。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `dlc/735730_color_of_madness/shared/buffs/com.buffs.json:551`，`QUIRK_antsy_D`，只摘录属性字段。

```json
{"stat_type":"stress_from_idle_in_town","stat_sub_type":"STRESS_AMOUNT","amount":20}
```
# 来源与可信度
- 整合版 Buff Types!A107:E107。 第 246 条 P4534–4539，KKU 过周对照；见专题 30。
