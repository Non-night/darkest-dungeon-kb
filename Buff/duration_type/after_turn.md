# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

after_turn
# 分类
Buff `duration_type`
# 参数类型
固定字符串
# 参数约束
- 这是 12 个已知合法 `duration_type` 之一；不要使用合法表以外的值，非法值的引擎结果当前未确认。
- 与数值字段 `duration` 配合。
# 语义
- 个人回合结束后，持续时间减 1。
# 作用范围
- 可写在 Buff 定义的 `duration_type` 中；Effect 使用对应字段 `.buff_duration_type`。
- Effect 引用 Buff 时，Effect 的 `.duration` / `.buff_duration_type` 会覆盖 Buff 定义中的对应字段。
# 引擎行为（重要）
- 正常扣减事件：个人回合结束后，持续时间减 1。
- 迄今未发现它与 `round` 不等同的情况，目前按等效处理。
- 知识库编写者 2026-11-08 实测：回合结束附魔 `turn_end_additional_effect_ids` 先触发，再扣减 `round` 或 `after_turn`。只剩 1 回合的自疗附魔或抑制 Buff 此时仍有效。两者的同一时序施加先后与类型组合已测，分时序施加未测。
- Win64 Build 28385，英雄按 End Turn：原生燃烧结算、衰减 → 个人回合结束附魔 → 本类 Buff 扣时。只剩 1 回合的硬减伤仍能挡住这一跳，回合末治愈则已来不及。未比较两种扣时彼此的先后，见[专题 17](../../Mechanics/17-Buff持续时间类型与实际清除.md)。
- Win64 Build 28385：英雄在未击杀攻击中自施单阶段 `after_turn_attack` 型 AD，完成效果早于个人回合结束附魔，两者内部 Effect 均为 `.queue false`。有一次在附魔清除 AD 识别 Buff、施加回合末识别 Buff 后，本类附魔载体和硬减伤仍各剩 1 回合，随后才到期。见[专题 17](../../Mechanics/17-Buff持续时间类型与实际清除.md#未击杀攻击中的燃烧actordot回合结束附魔与扣时)。
- 若 Buff 在当前行动者的技能期间施加给其自身，`duration 1` 会在该技能结束后的本次个人回合结束时减至 0，与 `round 1` 相同。
- 所受增减益持续时间修正或错误跳过回合结束可能改变实际结果；只有明确使用这些极端机制时再单独检查。
- 持续类型只规定正常扣减事件；`remove_if_not_active`、`remove_on_battle_complete` 和 Buff 源的自动清除仍可能使 Buff 提前消失。
# 常见错误
- 把 `round` 当成整轮；`round` 是正常个人回合结束，`after_round` 才是战斗整轮结束。
- 只依据 `duration` 与 `duration_type` 推算真实存续时间，忽略 Buff 自身移除参数和 Buff 源。
# 来源与可信度
- 主术语表 `Buff Durations`。 原表简述：个人回合结束之后。
- 逐类型触发时机、覆盖规则与清除边界按已整理的社区测试结论记录。 原表备注：after_turn在绝大部分情况下与round效果是一致的
- 详见：[Mechanics/17-Buff持续时间类型与实际清除.md](../../Mechanics/17-Buff持续时间类型与实际清除.md)
