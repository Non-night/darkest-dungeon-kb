# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

damage_received_percent
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 保留 `stat_sub_type` 字段，填 `""`。
# 固定值 / 参数候选
- `""`（空字符串）。
# 语义
- 修正持有者实际承受的伤害。正值易伤，负值硬减；与防御分开。可影响直伤、真伤、反伤、流血、腐蚀、原生燃烧和已确认的地图伤害。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`28`。
- `amount` 正值：减益；负值：增益；零值：增益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- Win64 Build 28385，英雄按 End Turn：本属性合计为 `-1` 时，`combat_end 1`、`round 1`、`after_turn 1` 都把这次原生燃烧的扣血从 13 降到 0，燃烧仍从 13 层衰减到 6 层。两种按个人回合计时的硬减伤在本跳之后才到期。见[专题 17](../../Mechanics/17-Buff持续时间类型与实际清除.md)。
- Win64 Build 28385：英雄在未击杀攻击中自施单阶段 `after_turn_attack` 型 AD（内部 `.queue false`）。本属性合计为 `-1` 时，即使只剩 `round 1` 或 `after_turn 1`，仍挡住 13 点原生燃烧和 AD 的 `.health_damage 17 .damage_type bleed`，随后才到期。`combat_end 1` 对照也扣 0 HP，且硬减伤保留。见[专题 17](../../Mechanics/17-Buff持续时间类型与实际清除.md#未击杀攻击中的燃烧actordot回合结束附魔与扣时)。
- Build 28385：已在死门时，陷阱、饥饿和徒手破障碍的伤害被压到 0，不会因此致死；不包括死门心衰等直接死亡。整合版 D51 的地图旧说法不适用于这三项。
- 做弱／强魔免时，用同一持有者的常驻 −M 和条件取反 +M 两条本属性相抵，副类型留空，不是 `combat_stat_multiply` 的副类型。Rule 的有效判定范围、清理及易伤干扰见[专题 71](../../Mechanics/71-魔免写法与DOT负向边界.md)。
- 对受此乘区修正的战斗伤害，英雄和怪物的最终伤害均以 0 为下限。合计所受伤害修正达到或低于 -100% 时，伤害压至 0；超额硬减不会回血。怪物侧的旧回血观察已由知识库编写者于 2026-10-08 更正，具体修复版本未知。详见：[战斗外伤害与硬减](../../Mechanics/58-战斗外伤害与硬减.md)。
- 直伤公式最后乘以 `(1 + 目标 damage_received_percent)`。该乘区在 AWR 后计算，因此 AWR 中给攻击目标施加临时易伤可以干涉本次直伤。
- 普通攻击、伤害或暴击 Buff 在 AWR 才施加时通常无法回头修改选定目标时已经完成的本次面板计算。详见：[伤害公式与 AWR 易伤](../../Mechanics/32-伤害公式与AWR易伤.md)。
# 常见错误
- 将超额硬减当作治疗，或将完全硬减推广到所有致死路径。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:255`，`LeperDMGVuln`，只摘录属性字段。

```json
{"stat_type":"damage_received_percent","stat_sub_type":"","amount":0.25}
```
# 来源与可信度
- 整合版 Buff Types!A51:E51。专题 17、27、32、58、59、71、72。
