# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.control
# 分类
扩展/专项字段
# 参数类型
持续的整轮数
# 参数约束
- 参数是单个数字；原版使用整数表示持续轮数。
- 该数值用于表示心控持续的战斗整轮数，不应按个人小回合理解。
# 固定值 / 参数候选
- 持续的整轮数
# 语义
- `.control <rounds>`：使目标进入心控，并持续指定数量的战斗整轮。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 第 203 条：战斗外心控会黑屏，继续可能导致死亡、不能编队或崩溃。原表还警告不要用英雄施加心控。第 271、272 条的受击解控、死门分歧和持续整轮对照见专题 22。
- `.control 2` 表示持续 `2` 个战斗整轮，而不是 `2` 个个人小回合。
- 心控目标为英雄；对怪物使用时无效。
- 让 AI 实际调用无动画翻页技能会卡死回合。带无动画切换的英雄技能必须排除 AI 选用（`combat_skill:` 写 `.ai_valid false`），用移动技能承载脱战返回也一样。此字段不阻止 `.battle_complete_combat_skill_id` 的脱战调用。
- 官方 AI 通常不选官方移动；当前站位没有其他可用技能或移动写了 `.is_continue_turn true` 时仍可能选用，已有被魅惑后无限移动的案例。知识库编写者 2026-11-28 更正了 11-03 的绝对说法。槽位与字段适用范围见专题 61。
- 旧版心控迂回：改为调用虚拟道具切换模式。原表观察到一次 item 越界黑屏，未观察到其他副作用；这个办法不解决自主行动卡死。见迂回表第 38 条 P944–946/X1102–1104、第 58 条 P1177/X1379，知识库编写者 2026-11-03 确认。
- 被心控英雄不计入敌方 rank。给怪物配置心控能力时要检查增援逻辑，见下一项的无尽任务特例。
- 农场无尽任务非 Boss 房间配置具有心控能力的怪物时，被心控英雄不计为敌方怪物、不会占用敌方 rank；农场进度条增援仍会执行，不受常规阻止拖延增援的代码控制。在迂回表第36条所述心控与进度条增援叠加场景中，必定触发 rank 溢出，最终导致存档卡死、无法正常继续。因此不要在这类非 Boss 房间配置心控，不能以普通防增援配置保证安全。 Windows Steam 版的副本内存档可在完整备份后尝试 `-forcetown`。会丢失本次出征进度并过周，回城后须移除启动项。它需要存档仍能读取，未确认可恢复这里的增援溢出。心控或捕获状态还可能造成回城后无法编队。详见专题 22。 证据：迂回表第36条 P914/X1070–P915/X1071；知识库编写者于2026-11-03确认原表所述配置必定卡死，并补充恢复方式边界。
# 常见错误
- 将 `.control 2` 当作持续两个个人小回合。
- 对怪物使用 `.control` 并期待产生心控。
- 允许具有心控能力的怪物在未检查增援逻辑的情况下参与可能溢出 rank 的战斗。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1710`
```darkest
effect: .name "siren_control 1" .target "target" .chance 70% .control 2 .on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1711`
```darkest
effect: .name "siren_control 2" .target "target" .chance 70% .control 2 .on_hit true .on_miss false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1712`
```darkest
effect: .name "siren_control 3" .target "target" .chance 70% .control 2 .on_hit true .on_miss false
```

# 来源与可信度
- 整合版 Effects!A125:D125
- Oni 校对版 Effects!A106
- 官方移动与 AI：知识库编写者 2026-11-28 更正。脱战返回：岩姐核验，按来源对话时最新官方未修改 64 位在线版，未注明数值构建号。旧英雄的无限移动案例未注明版本。
- 原版 Effect：`DarkestDungeon\effects\base.effects.darkest:1710-1712`。
- 社区迂回测试记录：`暗黑地牢迂回代码整理2026-08-04-1833.docx`，心控持续时间专题（段落 6671-6679）。
- 社区术语表对 `.control` 的心控对象与已知风险说明。
- 配置定位：`effects/base.effects.darkest:1710`。
- 相关专题：[61-官方移动按钮与技能定义组合](../../Mechanics/61-官方移动按钮与技能定义组合.md)、[76-无动画友方技能与skill-instant限制](../../Mechanics/76-无动画友方技能与skill-instant限制.md)、[22-心控机制](../../Mechanics/22-心控机制.md)
