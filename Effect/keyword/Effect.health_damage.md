# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.health_damage
# 分类
扩展/专项字段
# 参数类型
一个伤害量
# 参数约束
- `.health_damage 0` 不执行。`0.001` 会进入伤害流程，常规条件下取整为 0 且不消耗格挡，易伤可将其放大。
# 固定值 / 参数候选
- 一个伤害量
# 语义
- 对最终目标造成固定基础值的真伤。无视常规防御（PROT），仍受承伤倍率和护体格挡影响。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 穿透看 `.damage_type`。`bleed`、`poisoned`、`burn`、`captor` 绕过格挡，`captor`、`death`、`heartattack` 可穿怪物不可直接受伤，仍过不了零血不死。
- 饰品击杀 Trigger 不因真伤击杀触发。击杀型 ActorDot 不同：死者在本次攻击的技能目标内，真伤在 AWR 或普通 `queue false` 造成击杀时可触发，`queue true` 已太晚。最后一杀还要检查提前脱战。
- Win64 Build 28385：英雄在未击杀攻击中自施的单阶段 `after_turn_attack` 型 AD（内部 `.queue false`），以 `.health_damage 17 .damage_type bleed` 对本人造成真伤，仍受 `damage_received_percent` 硬减伤修正。即使只剩 1 回合，−100% 硬减伤仍能挡住本次真伤。见[专题 17](../../Mechanics/17-Buff持续时间类型与实际清除.md#未击杀攻击中的燃烧actordot回合结束附魔与扣时)。
- 容器致死须核对调用方、AWR/queue 与最终目标是否在 skill_targets 内；直伤为0或直伤较高均不单独保证安全，反击AWR已核验同样有吞容器风险。[高度可信] Win64 Build 28385／旧 Win32 V0；详见 Mechanics/83-Captor容器捕获崩溃边界.md。
- 知识库编写者进一步确认：captor、death、heartattack 三种类型真伤均不能越过 death_class.can_die_from_damage=false（零血不死）。所以声明零血不死仍是相对安全的保护，不能由穿 can_be_damaged_directly=false 推出能穿零血不死。此确认与上述免疫例外分属不同开关；不把结论扩展为免疫 kill、外部处决／回收链或所有崩溃。该历史测试的精确构建号未记录。
- 真伤的 queue 时序会影响击杀型 ActorDot 是否来得及结算。
- 知识库编写者于2026-10-08确认：因真伤死亡的怪物不会触发英雄击杀 Trigger，也不参与流血/腐蚀 DOT 的最后成功施加者击杀 Trigger 归属判定；燃烧致死同样不会触发击杀 Trigger。
- 知识库编写者于2026-10-10给出设计建议：非 Size-0 怪物的真伤无特殊设计时通常声明 `.damage_type attack`；若要求无视护体格挡则使用 `bleed`、`poisoned` 或 `burn` 之一。该建议基于容器 Bug 规避推测，不能当作已确认的修复方案；Size-0 不适用，需按具体链条单独判断。
- 生命反馈 size-0 的 size0Spawner 流程中，实际真伤必须排在初始最大生命扩展、回满与第二次最大生命扩展之后；反击或饰品被命中 Trigger 中仍需遵守 size-0 与 `.health_damage` 的已知风险。
# 常见错误
- 把无视防御当成无视格挡。能否穿格挡还要看伤害类型。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:545`
```darkest
effect: .name test_health_damage_1 .target target .chance 100% .health_damage 5 .on_hit true .on_miss true .queue true
```
- 官方 DLC `735730_color_of_madness`：`DarkestDungeon\dlc\735730_color_of_madness\effects\color_of_madness.effects.darkest:170`
```darkest
effect: .name "Thing Consume Self 1" .target "performer" .chance 100% .health_damage 5 .on_hit true .on_miss false .queue true .apply_once true
```
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:546`
```darkest
effect: .name test_health_damage_2 .target target .chance 100% .health_damage 10 .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A181:D181
- Oni 校对版 Effects!A161
- 整合版 Effects!C181 对击杀的概述须按迂回表第 275 条 P5154–5156/X6732–6734 区分。格挡看专题 69，容器看专题 83。
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:335`。
- 相关专题：[10-最后一杀与非直伤击杀](../../Mechanics/10-最后一杀与非直伤击杀.md)、[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[69-正负穿甲与防御边界](../../Mechanics/69-正负穿甲与防御边界.md)、[83-Captor容器捕获崩溃边界](../../Mechanics/83-Captor容器捕获崩溃边界.md)、[17-Buff持续时间类型与实际清除](../../Mechanics/17-Buff持续时间类型与实际清除.md)
