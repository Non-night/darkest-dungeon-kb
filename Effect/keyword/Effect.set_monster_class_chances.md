# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.set_monster_class_chances
# 分类
扩展/专项字段
# 参数类型
按候选排列的数值列表
# 参数约束
- 与 `.set_monster_class_ids` 一一对应，原版单候选也可写 `1.0`。
# 固定值 / 参数候选
- 按候选排列的数值列表
# 语义
- 为 set 变身的每个候选填写抽取数值。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 单一候选的配置不能区分绝对概率和相对权重。不要据此套用 `.summon_chances` 的多候选规则。
# 常见错误
- 用不同的顺序排列小类 ID 与抽取数值。
# 代码案例
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:326`
```darkest
effect: .name "grow_seedling_red" .target "target" .chance 100% .set_monster_class_ids seedling_red_D .set_monster_class_chances 1.0 .set_monster_class_reset_hp true .set_monster_class_reset_buffs false .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:322`
```darkest
effect: .name "grow_seedling_grey" .target "target" .chance 100% .set_monster_class_ids seedling_grey_D .set_monster_class_chances 1.0 .set_monster_class_reset_hp true .set_monster_class_reset_buffs false .on_hit true .on_miss true .queue true .apply_once true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:323`
```darkest
effect: .name "grow_seedling_black" .target "target" .chance 100% .set_monster_class_ids seedling_black_D .set_monster_class_chances 1.0 .set_monster_class_reset_hp true .set_monster_class_reset_buffs false .on_hit true .on_miss true .queue true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A188:D188
- Oni 校对版 Effects!A167
- 整合版 Effects!A186:D194，各项的实例以本字段配置定位为准。
- 配置定位：`dlc/735730_color_of_madness/effects/color_of_madness.effects.darkest:322`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
