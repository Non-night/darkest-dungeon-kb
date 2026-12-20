# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.affliction_blockable_chance
# 分类
扩展/专项字段
# 参数类型
单个数值（整数、小数或带 `%` 的数值）
# 参数约束
- 仅接受一个数值参数，可写整数、小数或带 `%` 的数值。
- Effect 参数必须大于 `0` 才会实际产生折磨阻挡概率。
- 所有能出现的折磨，都必须在 `reaction_act_outs` 中提供 `id` 为 `block_effect` 且 `chance > 0` 的条目；当前不确定任意正数是否均可，保守写法为 `1`。
- 除非已补全所有可能随机到的折磨，或为全部英雄提供完整的自定义折磨体系，否则禁止使用本字段。
# 固定值 / 参数候选
- 单个数值（整数、小数或带 `%` 的数值）
# 语义
- `.affliction_blockable_chance <chance>`：目标处于支持阻挡 effect 的折磨状态时，本 effect 被该折磨阻挡而不生效的概率。
# 作用范围
- 用于 Effect 定义行。
- 配套定义位于 `shared\trait\*.trait_library.json` 或 `shared\trait\trait_library.json`；未采用全英雄自定义折磨时，检查所有能出现的折磨，包括自然生成和英雄指定。
# 引擎行为（重要）
- 本体八条折磨定义（含 test）和庭院 berserk 的 block_effect.chance 为 0；疯狂之色 color_madness 为 0.33。必须覆盖所有可出现项，未补齐时使用本字段可能崩溃。
- Trait 侧 `block_effect.chance` 必须大于 `0`；是否必须等于 `1` 尚未确认，创作时应写 `1`。
- Effect 参数小于等于 `0` 不会产生折磨阻挡；其不会导致崩溃的结论目前仅为推测。
- 检查所有可出现的折磨（含条件生成与英雄指定），不能只筛 generate_chance_modifier > 0。
# 常见错误
- 未修改原版折磨，也未建立完整自定义折磨体系，却直接使用本字段。
- 只补充部分可能随机到的折磨。
- 将 Trait 侧 `block_effect.chance` 保持为 `0`，或使用尚未验证的非 `1` 正数。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A157:D157
- Oni 校对版 Effects!A138
- 本体折磨见 shared/trait/trait_library.json 第 80、162、244、326、405、487、568、651 行；庭院及疯狂之色另列。
- 数值边界：Effect 参数大于 `0` 才会实际产生阻挡；小于等于 `0` 的不崩溃结论目前仅为推测。
- 相关专题：[13-文件覆盖、逆序覆盖与同ID合并](../../Mechanics/13-文件覆盖、逆序覆盖与同ID合并.md)
