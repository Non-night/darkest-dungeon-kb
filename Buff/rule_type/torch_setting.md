# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

torch_setting
# 分类
通用型（条件型）
# 参数类型
`rule_type` 是固定字符串，`rule_data.float` 为数值，`rule_data.string` 为字符串。
# 参数约束
- `float` 写 0，`string` 填 `torch_settings_data_table[].data.id`，不要默认取外层 `key`。
- 两个参数槽都要保留，未使用的槽分别写 `0` 和 `""`。
# 固定值 / 参数候选
- 参数片段：`{"float": 0, "string": "<torch_id>"}`（示例，不是枚举）。
# 语义
- [高度可信] Win64 Build 28385。按当前最高非空槽选中的火把设置 `data.id` 判断火炬类型。任务用外层 `key` 查表，Rule 比较的是内层 `id`，不比较数值亮度；按明暗分段用 `lightbelow` 或 `lightabove`。
# 作用范围
- 通用型（条件型） Rule。检查对象和判定时点见上文；Rule 成立不等于所选 `stat_type` 能在该时点参与结算。
# 引擎行为（重要）
- [有效判定范围](../buff_schema.md#rule-的有效判定范围与三值逻辑)：`is_false_rule: true` 翻转普通 `true` 和 `false`；缺少有效判定上下文时为 `null`，取反仍不激活。
# 常见错误
- 混淆 Rule 失效与 Buff 被移除；后者还要核对 `remove_if_not_active`、来源及持续时间。
# 代码案例
Rule参数示例，非完整 Buff；尖括号中的引用须替换成项目实际 ID。

```json
{"rule_type":"torch_setting","is_false_rule":false,"rule_data":{"float":0,"string":"<torch_id>"}}
```

# 来源与可信度
- 整合版 Buff Rules!B42:F42（2026.12.14 版亦复核该行）；[火炬查表和四槽优先级](../../Mechanics/52-压力伤害计算与精准加压.md#任务查表与火炬规则)。Win64 Build 28385 原版农庄六项均显式写 `id` 且与 `key` 同名，单凭这六项不能区分两者。

- [存档 `rule` 编号](../../Mechanics/93-Buff%20rule存档内ID与rule_type对照.md)：`41`（打标存档第 701、703 行，游戏 Build 未核实）。
