# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.clearvirtue
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 参数使用数字布尔 `0` 或 `1`。
- 只有参数为 `1` 时才清除目标的美德；参数为 `0` 时等同于未填写该关键字。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.clearvirtue 1`：清除当前 Effect 目标的美德。
- `.clearvirtue 0`：不产生清除效果。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 清除美德后目标压力值保持不变；若压力高于 `100`，目标会暂时处于压力高于 100 但既无美德也无折磨的状态。
- 压力高于 100 时清除，下一次受压先复位至 `100`，再重判美德／折磨。第 236 条例：130 压力清除后仍是 130，下次受压弹出 −30 加压。减压后仍不低于 100 时是否也重判，未确认。
- `.clearvirtue` 是否本质上等同于驱散美德源，尚未确认。
# 常见错误
- 将 `.clearvirtue 0` 当作会清除美德。
- 假定清除美德会自动把压力降为 `100` 或 `0`。
- 在未确认美德源驱散等价性的前提下，把 `.clearvirtue` 当作通用 Buff 源清除工具。
# 代码案例
以下为 Mod 写法示例。行为依据见上文与来源。
- Mod「Exaelus' Arduous Edition Mod」：`effects\arduous_boss.effects.darkest:675`
```darkest
effect: .name "ARD_ORACLE_FINALCVIRT" .target "target" .chance 999% .clearvirtue 1 .on_hit true .on_miss false .queue true
```
- Mod「无夜的原版饰品重置」：`effects\Trinkets_Remake.effects.darkest:49`
```darkest
effect: .name "ARIA_BOX_clear_virtue" .target performer .chance 10% .clearvirtue 1 .on_hit true .on_miss true .apply_once true .queue true .has_description false
```
- Mod「The Abigail Williams Class」：`effects\AbigailWilliams.effects.darkest:1992`
```darkest
effect: .name "SAW_1st_reset_virtue" .target "target_group" .chance 10000% .clearvirtue 1 .on_hit true .on_miss true .has_description false .apply_once true .queue true
```

# 来源与可信度
- 整合版 Effects!A217:D217
- Oni 校对版 Effects!A196
- 社区迂回测试记录：`暗黑地牢迂回代码整理2026-08-04-1833.docx`，第 236 条 KKU 对照 P4324–4327/X5655–5658。
- 知识库编写者补充的 `.clearvirtue` 参数与美德机制说明。
- 相关专题：[21-美德与压力机制](../../Mechanics/21-美德与压力机制.md)
