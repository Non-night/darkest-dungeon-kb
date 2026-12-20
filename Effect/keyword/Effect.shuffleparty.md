# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.shuffleparty
# 分类
扩展/专项字段
# 参数类型
无参数
# 参数约束
- 直接写字段名，后面不补 `1`。自带群体范围，真实与虚拟道具均能触发。AOE 调用时要核对重复次数。
# 固定值 / 参数候选
- 无参数
# 语义
- 对群体执行乱位。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 群体扰乱忽略位移施加率和位移抗性，早于同层定身；仍看自身概率。整合版 Effects!C34 说要过位移抗性的段落已划删除线。 见专题 03 四种扰乱及第 223 条 P3502–3613。
- 知识库编写者补充：目前确认的 Effect 自带对群效果只有 `.shuffleparty`；其他 Effect 不得仅凭名称或参数推断为自动对群，必须核对 `.target` 和调用方目标集合。
# 常见错误
- 把 `.instant_shuffle 1` 的数字参数照搬给无参数的 `.shuffleparty`、`.shuffletarget`。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:390`
```darkest
effect: .name "Shuffle Party 1" .target "target" .shuffleparty  .chance 80%  .on_hit true .on_miss false .apply_once true .can_apply_on_death true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:224`
```darkest
effect: .name "Midnight Minuet 1" .target "performer" .shuffleparty  .chance 100%  .on_hit true .on_miss false .apply_once true .can_apply_on_death true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:391`
```darkest
effect: .name "Shuffle Party 2" .target "target" .shuffleparty  .chance 90%  .on_hit true .on_miss false .apply_once true .can_apply_on_death true
```

# 来源与可信度
- 整合版 Effects!A107:D107
- Oni 校对版 Effects!A88
- 原版 effects/base.effects.darkest:384,390，专题 89。
- 配置定位：`effects/base.effects.darkest:390`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[89-道具Effect调用时序与位移扰乱边界](../../Mechanics/89-道具Effect调用时序与位移扰乱边界.md)、[02-target与群攻重复](../../Mechanics/02-target与群攻重复.md)
