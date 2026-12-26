# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

combat_end
# 分类
Buff `duration_type`
# 参数类型
固定字符串
# 参数约束
- 这是 12 个已知合法 `duration_type` 之一；不要使用合法表以外的值，非法值的引擎结果当前未确认。
- 与数值字段 `duration` 配合。
# 语义
- 按场次计时。普通胜利、成功撤退时，已有且参与扣减的英雄 Buff 正剩余次数减 1，归零到期（单机 Win64 Build 28385）。
# 作用范围
- 可写在 Buff 定义的 `duration_type` 中；Effect 使用对应字段 `.buff_duration_type`。
- Effect 引用 Buff 时，Effect 的 `.duration` / `.buff_duration_type` 会覆盖 Buff 定义中的对应字段。
# 引擎行为（重要）
- 正常扣减事件：按场次计时。普通胜利、成功撤退时，已有且参与扣减的英雄 Buff 正剩余次数减 1，归零到期（单机 Win64 Build 28385）。
- [高度可信] 单机 Win64 Build 28385：英雄脱战时，若 Buff 实例实际 `duration_type` 为 `combat_end`，就跳过 `remove_on_battle_complete` 强制清除，写 `true` 也不提前删，与剩余场次无关。
- 推演：排除其他清除、来源失效、替换和重施，标记 true 和 false 两组都是 2 → 1、1 → 0。只看剩 1 场的 Buff 消失，不能证明强清生效。
- 不要把持续类型当成同名 Buff 源。JSON 双写 combat_end 和 remove_on_battle_complete: true 会有加载提示，不能只凭配置判断实例。
- 传送离场、脚本强制终止、脱战自动技能新挂是否赶上当次扣减另判。
- 对英雄而言，此例外不妨碍 `remove_if_not_active`、来源清除或定向驱散；其他对象的脱战清除另判。
# 常见错误
- 把 `round` 当成整轮；`round` 是正常个人回合结束，`after_round` 才是战斗整轮结束。
- 只依据 `duration` 与 `duration_type` 推算真实存续时间，忽略 Buff 自身移除参数和 Buff 源。
# 来源与可信度
- 主术语表 `Buff Durations`。 原表简述：每场战斗结束。
- [高度可信] 单机 Win64 Build 28385：英雄强清例外及正常胜利、成功撤退扣减。两组剩余场次对照为推演，非新增实测。
- 详见：[Mechanics/17-Buff持续时间类型与实际清除.md](../../Mechanics/17-Buff持续时间类型与实际清除.md)
