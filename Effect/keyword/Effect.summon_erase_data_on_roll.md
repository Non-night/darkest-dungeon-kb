# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.summon_erase_data_on_roll
# 分类
召唤
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- 原版写 `true`。现有资料未说明清理的是哪份数据，不能由此确定多抽是否放回。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 召唤抽选相关开关。原版增援 `stall_summon_A` 显式启用。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版 `stall_summon_A/B/C` 每次请求两只，候选各两种，权重相同。配置本身不能说明是否允许重复抽中。
# 常见错误
- 只看字段名便保证多抽不会重复。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1920`
```darkest
effect: .name "stall_summon_A" .target "performer" .chance 100% .summon_count 2 .summon_can_spawn_loot false .summon_erase_data_on_roll true .summon_monsters cultist_brawler_A cultist_witch_A .summon_chances 1.0 1.0 .on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1921`
```darkest
effect: .name "stall_summon_B" .target "performer" .chance 100% .summon_count 2 .summon_can_spawn_loot false .summon_erase_data_on_roll true .summon_monsters cultist_brawler_B cultist_witch_B .summon_chances 1.0 1.0 .on_hit true .on_miss false .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1922`
```darkest
effect: .name "stall_summon_C" .target "performer" .chance 100% .summon_count 2 .summon_can_spawn_loot false .summon_erase_data_on_roll true .summon_monsters cultist_brawler_C cultist_witch_C .summon_chances 1.0 1.0 .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A151:D151
- Oni 校对版 Effects!A132
- 原版 effects/base.effects.darkest:1920–1922。整合版 Effects!C151 只说“似乎已被废弃”。
- 配置定位：`effects/base.effects.darkest:1920`。
- 相关专题：[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)
