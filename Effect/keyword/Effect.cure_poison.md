# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.cure_poison
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`；只有 `.cure_poison 1` 才有效。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.cure_poison 1`：治愈目标的腐蚀。
- `.cure_poison 0`：无效。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 第 165 条：只剩负腐蚀时不能单独治愈；有正值腐蚀实例则可一起清掉正负量，不看合计。另见专题 70。
- 单独出现且写为 `0` 时一定无效；不要依赖其与其他 `cure` 字段组合时的未确认边界。
- 治愈腐蚀不判定任何抗性。施术者持有的 `cure_poison_chance` 与本 Effect 的 `.chance` 直接加算；`amount: 1` 对应 100 个百分点。
- 原表观察：同一 Effect 行内 `.cure_poison 1` 与 `.cure_disease 1` 同时出现时，无论两者先后，疾病与腐蚀治愈均可生效。这只记录该同行组合；不推广到分行、`.cure`、`.cure_burn` 或其他字段。迂回表第115条P1818–P1819/X2320–X2321，知识库编写者于2026-11-04确认补入。
- 只有 `.cure_poison 1` 有效；单独写 `0` 时无效。
- 第115条原表例外：与 `.cure_disease 1` 同一 Effect 行时，二者无论先后均观察为生效；不推广到 `.cure`、`.cure_burn` 或分行。
# 常见错误
- 将 `.cure_poison 0` 当作会治愈腐蚀。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1929`
```darkest
effect: .name "antivenom" .target "performer" .item 1 .chance 100% .cure_poison 1
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:7`
```darkest
effect: .name "district_antivenom_override" .target "performer" .item 1 .duration 3 .chance 100% .cure_poison 1 .buff_ids antivenom2_blight_resist_buff
```

# 来源与可信度
- 整合版 Effects!A72:D72
- Oni 校对版 Effects!A57
- 知识库编写者补充的 `.cure_*` 参数与单独写假时的生效条件说明。
- 配置定位：`effects/base.effects.darkest:1929`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)
