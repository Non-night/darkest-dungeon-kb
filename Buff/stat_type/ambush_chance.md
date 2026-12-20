# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

ambush_chance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正队伍扎营后遇到夜袭的概率。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`40`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 结构表限定使用通用型 Rule，不用只在施术或受术瞬间成立的 Rule。
# 引擎行为（重要）
- 常规夜袭、剧情或专属夜袭须按各自触发条件处理，不由本项推出必定拦截所有夜袭。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
只示意主副类型；完整定义还须填写数值 `amount`、Rule 等字段。

```json
{"stat_type":"ambush_chance","stat_sub_type":""}
```
# 来源与可信度
- 整合版 Buff Types!A41:E45。专题 101。
