# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.instant_shuffle
# 分类
扩展/专项字段
# 参数类型
原版实例为 `1`
# 参数约束
- 写 `.instant_shuffle 1`。真实和虚拟道具均可触发。
# 固定值 / 参数候选
- 原版实例为 `1`
# 语义
- 立即改变站位，跳过乱位的移动过程。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 与 `.shuffletarget` 的道具行为不同，不能依名字把两者当成同一套调用。
- 瞬间扰乱忽略位移施加率和位移抗性，早于同层定身；仍看自身概率。 见专题 03 四种扰乱及第 223 条 P3502–3613。
# 常见错误
- 把 `.instant_shuffle 1` 的数字参数照搬给无参数的 `.shuffleparty`、`.shuffletarget`。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:537`
```darkest
effect: .name instant_shuffle .target target .instant_shuffle 1 .chance 75% .on_hit true .on_miss true .can_apply_on_death false .queue true
```

# 来源与可信度
- 整合版 Effects!A108:D108
- Oni 校对版 Effects!A89
- 庭院 crimson_court.effects.darkest:537。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:537`。
- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[89-道具Effect调用时序与位移扰乱边界](../../Mechanics/89-道具Effect调用时序与位移扰乱边界.md)
