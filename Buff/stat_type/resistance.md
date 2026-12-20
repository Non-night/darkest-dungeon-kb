# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

resistance
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 必填抗性类别。须填写下列候选之一。
# 固定值 / 参数候选
- `stun`：眩晕
- `move`：位移
- `poison`：腐蚀
- `bleed`：流血
- `disease`：疾病
- `debuff`：减益
- `death_blow`：死亡抗性（死抗）
- `trap`：陷阱
# 语义
- 修正持有者对所选类别的抗性，不是施术者的施加率。英雄除疾病、死抗以外的六项每级增加 10 个百分点，范围 0%～500%；疾病 0%～95%，死抗 0%～87%。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`11`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- 英雄 Info 以 0 级为基准。有效范围不是文件值域，抗性修正之间可以抵消。各类过抗、陷阱解除与死门判定分别见专题 03、50、63。
- 原版出本疾病判定读取结算时仍生效的疾病抗性；出本前喝圣水能降低得病概率。异侧 Buff 施加通常判减益抗性，同侧不判；`.force_resist_type` 可替换判定类别。
# 常见错误
- 副类型必须与本主类匹配，注意大小写。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:642`，`STUNRECOVERYBUFF`，只摘录属性字段。

```json
{"stat_type":"resistance","stat_sub_type":"stun","amount":0.5}
```
# 来源与可信度
- 整合版 Buff Types!A27:E34。专题 03、50、63、95、101。
