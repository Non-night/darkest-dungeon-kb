# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.shuffletarget
# 分类
扩展/专项字段
# 参数类型
无参数
# 参数约束
- 直接写字段名，后面不补 `1`。真实道具与虚拟道具都不能实际触发此单体乱位。
# 固定值 / 参数候选
- 无参数
# 语义
- 对单体执行乱位。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 道具需要立即乱位时，可用已确认的 `.instant_shuffle 1`，注意其跳过移动过程的差别。
- 单体扰乱三层都扣位移抗性。AWR 和 `queue false` 计施术者位移施加率，按引用顺序；`queue true` 不计施加率且早于同层 `.buff_ids`。同层先定身，后单体扰乱。 见专题 03 四种扰乱及第 223 条 P3502–3613。
# 常见错误
- 把 `.instant_shuffle 1` 的数字参数照搬给无参数的 `.shuffleparty`、`.shuffletarget`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:398`
```darkest
effect: .name "Disorient 2" .target "target" .shuffletarget	.chance 110% .on_hit true .on_miss false	.apply_once true .can_apply_on_death true
```
- 游戏本体：`DarkestDungeon\effects\mode.effects.darkest:19`
```darkest
effect: .name "Ancestor Shuffle" 	.target "target" 	.shuffletarget .chance 150%		.on_hit true .on_miss false .apply_once true .can_apply_on_death true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:304`
```darkest
effect: .name "Vis Shuffle Self" 	.target "performer" .shuffletarget .chance 400%		.on_hit true .on_miss true 	.apply_once true .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A106:D106
- Oni 校对版 Effects!A87
- 原版 effects/base.effects.darkest:384,390，专题 89。
- 配置定位：`effects/base.effects.darkest:384`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[89-道具Effect调用时序与位移扰乱边界](../../Mechanics/89-道具Effect调用时序与位移扰乱边界.md)、[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)
