# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_ranks
# 分类
召唤
# 参数类型
按候选排列的站位表达式，最多 4 项
# 参数约束
- 参数为站位表达式；与 `.summon_monsters` 的候选顺序对应。
- `0` 是合法特殊写法，并等效于 `1`。
# 固定值 / 参数候选
- 按候选排列的站位表达式，最多 4 项
# 语义
- 指定召唤物的优先召唤站位；可使用常规站位数字和已收录的范围表达式。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- `.summon_ranks 0` 按一号位处理，不表示存在常规零号站位。
# 常见错误
- 把抽取权重、每次请求数量和场上数量上限混用，或让各列表与候选错位。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2001`
```darkest
effect: .name "Summon Whitecell" .target "performer" .chance 100% .summon_count 1 .summon_can_spawn_loot true .summon_monsters cell_white_D .summon_chances 1.0 .summon_ranks 4 .on_hit true .on_miss true .apply_once true
```
- 游戏本体：`DarkestDungeon\effects\mode.effects.darkest:6`
```darkest
effect: .name "Ancestor Summon Nebula" .target "performer" .chance 100% .summon_count 3 .summon_can_spawn_loot false .summon_monsters ancestor_nebula_D .summon_chances 1.0 .summon_ranks 1 .on_hit true .on_miss true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:134`
```darkest
effect: .name "Castellan Exit B" .target "performer" .chance 100% .summon_count 3 .summon_can_spawn_loot false .summon_monsters sycophant_B sycophant_B sycophant_B .summon_chances 1.0 .summon_ranks 1 .on_hit true .on_miss true .apply_once true
```

# 来源与可信度
- 整合版 Effects!A148:D148
- Oni 校对版 Effects!A129
- 配置定位：`effects/base.effects.darkest:1399`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[60-size0实际位置与定身遮挡](../../Mechanics/60-size0实际位置与定身遮挡.md)
