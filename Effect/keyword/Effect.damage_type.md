# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.damage_type
# 分类
扩展/专项字段
# 参数类型
一个伤害类型 ID，可带引号
# 参数约束
- 只接受一个字符串参数，可加引号或不加引号。
- Win64 Build 28385 有下列 20 个类型。非法字符串导致加载错误。旧 Win32 V0 未列 `burn`。
# 固定值 / 参数候选
- `unknown`
- `trap`
- `obstacle`
- `hunger`
- `attack`
- `bleed`
- `healing`
- `poisoned`
- `captor`
- `ddexit`
- `townexit`
- `death`
- `heartattack`
- `theblood`
- `effect`
- `quirkevolutiondeath`
- `reflect`
- `riposte`
- `additionaleffect`
- `burn`
# 语义
- 指定 `.health_damage` 或 `.health_damage_percent` 的伤害类型，默认为 `effect`。类型参与格挡、不可直接受伤、死亡变身和燃烧扩散等判定。
# 作用范围
- 该字段描述伤害类型，不是伤害来源类型；需要来源信息时另行填写 `.damage_source_type` 与 `.damage_source_data`。
- 例如虫卵造成的伤害可使用 `.damage_type attack` 并配套来源数据，使其伤害归因到指定来源。
# 引擎行为（重要）
- 引号不是参数内容的一部分；带引号和不带引号均可。
- 技能直伤为 `attack`，反击直伤为 `riposte`。实际 DOT 的伤害类型独立确定，不会被同行本字段改写。
- 伤害类型与伤害来源类型是两个独立字段；不要用其中一个代替另一个。
- captor/death/heartattack 类型真伤可绕过怪物 can_be_damaged_directly=false；captor 同时穿护体格挡，death/heartattack 不穿。切换 attack/bleed/poisoned/burn 不能修复晚真伤致死的容器Bug。[高度可信] Win64 Build 28385／旧 Win32 V0；详见 Mechanics/83-Captor容器捕获崩溃边界.md。
- 知识库编写者进一步确认：captor、death、heartattack 三种类型真伤均不能越过 death_class.can_die_from_damage=false（零血不死）。所以声明零血不死仍是相对安全的保护，不能由穿 can_be_damaged_directly=false 推出能穿零血不死。此确认与上述免疫例外分属不同开关；不把结论扩展为免疫 kill、外部处决／回收链或所有崩溃。该历史测试的精确构建号未记录。
- `bleed`、`poisoned`、`burn`、`captor` 免格挡。`captor`、`death`、`heartattack` 绕过不可直接受伤，仍受零血不死限制。
# 常见错误
- 使用未收录的自定义伤害类型。
- 将 `.damage_type` 与 `.damage_source_type` 混写，或误认为它们分别代表 Buff 源和治疗源。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:414`
```darkest
effect: .name hatch_health_damage_1 .target target .chance 100% .health_damage 15 .damage_type attack .damage_source_data countess_D .damage_source_type monster .on_hit true .on_miss true .queue true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:243`
```darkest
effect: .name "Thirsting Blade Self Atk On Miss" .target "performer" target .chance 100% .health_damage 5 .damage_type additionaleffect .damage_source_data "com_hel_thirsting_blade" .damage_source_type "trinket" .on_hit false .on_miss true .queue true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:415`
```darkest
effect: .name hatch_health_damage_2 .target target .chance 100% .health_damage 18 .damage_type attack .damage_source_data countess_D .damage_source_type monster .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A223:D223
- Oni 校对版 Effects!A202
- 专题 69 的 Win64 Build 28385 伤害类型表。旧 Win32 V0 未列 burn。
- 官方 DLC `DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:414` 使用 `.damage_type attack`。
- 官方 DLC `DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:243` 使用 `.damage_type additionaleffect`。
- 专题 69 的 2026-12-11 版本核验，Win64 Build 28385 与旧 Win32 V0。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:414`。
- 相关专题：[69-正负穿甲与防御边界](../../Mechanics/69-正负穿甲与防御边界.md)、[83-Captor容器捕获崩溃边界](../../Mechanics/83-Captor容器捕获崩溃边界.md)
