# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.dotShuffle
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 新版判定计入施术者的位移施加率 `move_chance`。真实和虚拟道具均可触发。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.dotShuffle 1` 施加延迟扰乱，属于 Effect 型 DOT。
- Effect 型延迟扰乱现在受到施术者位移施加率 Move Chance 加成。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 三层施加扰乱 DOT 都按引用顺序。这里的时序指施加，不是当场乱位。第 223 条 P3605 不计施加率的说法已被 2026-11-05 的更新取代。 见专题 03 四种扰乱及第 223 条 P3502–3613。
- 写有有效 DOT 的 Effect 通常同时写 `.can_apply_on_death true`；漏写会产生红字报错。
- 新版 Effect 型延迟扰乱 `.dotShuffle` 现在计算施术者的位移施加率（Move Chance／move_chance）加成；目标位移抗性的既有判定保留。旧版“不计算施术者位移施加率”不再作为新版规则。Buff 型 `shuffle_dot` 仍按已有 Buff 型 DOT 规则：跨侧计算减益施加率与减益抗性，同侧及已确认的特殊 target 例外照常适用；本次更新没有改写 Buff 型。来源：新版功能文档 B023–B024；知识库编写者2026-11-05要求采纳。旧版依据为迂回表第80条 P1342–P1344/X1596–X1599，仅保留为历史版本记录。
- Win64 Build 28385 核验：同一逻辑 Effect 行的多个 DOT 字段至多生成一种，优先级为腐蚀 > 流血 > 燃烧 > 恐惧 > 延迟扰乱 > 愈合，与书写顺序无关。常规抗性及分类施加率另按非零的 `.dotPoison > .dotBleed > .dotShuffle` 查找。迂回表第113条（P1745、P1754–P1755、P1764–P1765、P1770、P1783–P1792、P1794–P1798/X2211–X2291，知识库编写者 2026-11-04 确认）列出除燃烧外的五项，版本核对补足燃烧位置。Buff 型 DOT 按各自定义处理；`.buff_ids` 可按多参数分行。标记和潜行不受此互斥限制。详见 Mechanics/66-负数DOT与不可治愈边界.md。
# 常见错误
- 把多种原生 DOT 同写到一个逻辑 Effect，以为每种都会生成。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:381`
```darkest
effect: .name "CC Shuffle DoT" .target "target" .chance 155%  .dotShuffle 1 .duration 2	.on_hit true .on_miss false .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A103:D103
- Oni 校对版 Effects!A84
- 新版《Darkest Dungeon Modding Update | Feature List》 内含原文及段落定位；知识库编写者于2026-11-05明确要求入库，文档优先。 原文 B023–B024。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:381`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[89-道具Effect调用时序与位移扰乱边界](../../Mechanics/89-道具Effect调用时序与位移扰乱边界.md)、[66-负数DOT与不可治愈边界](../../Mechanics/66-负数DOT与不可治愈边界.md)、[96-新版Modding更新Buff技能地牢饰品怪癖](../../Mechanics/96-新版Modding更新Buff技能地牢饰品怪癖.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[40-Effect防红字配套字段](../../Mechanics/40-Effect防红字配套字段.md)
