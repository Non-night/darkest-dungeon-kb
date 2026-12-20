# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.swap_source_and_target
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 先按调用者和 `.target` 确定对象，再交换施受双方。只交换已有对象，不新增目标。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 交换本条 Effect 的施术者与目标，社区称“反向 Effect”。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 死亡门仍检查 `.target` 映射的单位，交换后它成为施术者。
# 常见错误
- 先交换施受双方再去选目标。先完成目标映射，然后逐一交换。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:624`
```darkest
effect: .name "Antiq ProtectMe Guard" .target "target" .swap_source_and_target true .chance 100% .guard 1 .on_hit true .on_miss true .duration 2
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:237`
```darkest
effect: .name "Courtesan ProtectMe Guard" .target "target" .swap_source_and_target true .chance 100% .guard 1 .on_hit true .on_miss true .duration 2
```

# 来源与可信度
- 整合版 Effects!A121:D121
- Oni 校对版 Effects!A102
- 配置定位：`effects/base.effects.darkest:624`。
- 相关专题：[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[91-target_enemy_rank站位检测语义](../../Mechanics/91-target_enemy_rank站位检测语义.md)、[95-Buff同侧异侧与减益概率判定](../../Mechanics/95-Buff同侧异侧与减益概率判定.md)
