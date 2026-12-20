# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.gain_loot
# 分类
扩展/专项字段
# 参数类型
单个字符串（战利品表 ID；文档示例带引号）
# 参数约束
- 参数为战利品表 ID 字符串；原文写法为 `.gain_loot "example_loot_table_id"`，不是物品 ID 或装备饰品 ID。
# 固定值 / 参数候选
- 单个字符串（战利品表 ID；文档示例带引号）
# 语义
- 战斗中或战斗成功结束时可从指定表抽取战利品，计入本场战后结算。
- 战斗中抽取的战利品不是即时入包；普通战斗外调用不触发。
# 作用范围
- Effect 参数，目标仍按调用方与 `.target` 共同确定；文档未指定额外强制目标类型。
- 战斗完成时的结算与已经脱战后的普通调用要区分。
# 引擎行为（重要）
- 水月实测的胜利入口是饰品 Trigger `battle_finished_successfully_additional_effects` 或 Buff 附魔 `battle_finished_successfully_additional_effect_ids` 之一，具体入口未确认。
- 逍逍客实测：英雄侧三种死亡附魔（`was_killed_additional_effect_ids`、`was_killed_all_heroes_additional_effect_ids`、`was_killed_all_monsters_additional_effect_ids`）直接调用 `.gain_loot` 均未见对应掉落。
- 文档未说明撤退／战败时是否保留、重复触发／AOE 次数、与战后面板容量和其他战利品修正的关系。
# 常见错误
- 用物品 ID 代替战利品表 ID。
- 把战斗完成时的成功案例当作脱战后也能直接发物品的依据。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A240:D240
- 战斗成功结束时的结算：水月实测，知识库编写者于 2026-12-16 转述并限定入口范围。英雄侧死亡附魔：逍逍客实测，试过 `.target performer` 和 `.target target`，见聊天记录 16:04:49–16:09:27。两次测试的游戏 Build 均未核实。
- 新版《Darkest Dungeon Modding Update | Feature List》 内含原文及段落定位；知识库编写者于2026-11-05明确要求入库，文档优先。
- 原文 B019–B020。
- 相关专题：[96-新版Modding更新Buff技能地牢饰品怪癖](../../Mechanics/96-新版Modding更新Buff技能地牢饰品怪癖.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[45-Loot表结构、权重与筛选条件](../../Mechanics/45-Loot表结构、权重与筛选条件.md)
