# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.kill
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 直接杀死零血不死的阶段怪可能跳过主动变身和后续掉落。普通 size0 自灭优先按实际类型使用 `.kill_enemy_types`。即使没有崩溃风险也不推荐用 `.kill 1` 自灭：结算较慢，未替换全局死亡音效时每个自灭单位各响一声。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.kill 1` 直接处决目标，可绕过不可直接受伤。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 触发击杀型 AD 的已测条件更窄。目标须在技能范围内，`.kill 1` 须位于 AWR 且攻击技能伤害修正不能为 -100%。
- 第 166 条对英雄同一 Effect 配治疗有假死记录，拆为两条不能复现。治疗受阻就会真死，另有卸装、清行动和 AD 副作用，见专题 10。
- kill 1 可绕过 can_be_damaged_directly=false；纯 kill 满容器同步释放变为空形态，与直伤先杀满容器后由延迟 kill 补杀空形态不同。直接 kill 后置状态风险仍须核对。[高度可信] Win64 Build 28385／旧 Win32 V0；详见 Mechanics/83-Captor容器捕获崩溃边界.md。
- 仅当 `.kill_enemy_types` 在当前调用环境失效、不适用或设计确实要求时，才考虑用 `.kill 1` 自灭。
- 迂回表第 181 条：size-1 因 DOT 死亡变为另一 size-1，若由 .change_class_effects 召唤的 size-0 用 .kill 1 自灭，原测试中会崩溃。
# 常见错误
- 未核对最终目标与零血不死特例就把处决和真伤等同。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:29`
```darkest
effect: .name "kill_self" .target "performer" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:33`
```darkest
effect: .name "kill_self_queued" .target "performer" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue true
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:35`
```darkest
effect: .name "kill_target" .target "target" .chance 100% .kill 1 .on_hit true .on_miss true .apply_once true .queue false .apply_with_result true
```

# 来源与可信度
- 整合版 Effects!A122:D122 D181
- Oni 校对版 Effects!A103
- 迂回表第 181、275 条。
- 配置定位：`effects/base.effects.darkest:29`。
- 相关专题：[10-最后一杀与非直伤击杀](../../Mechanics/10-最后一杀与非直伤击杀.md)、[28-spawn、生命反馈与size0执行链](../../Mechanics/28-spawn、生命反馈与size0执行链.md)、[83-Captor容器捕获崩溃边界](../../Mechanics/83-Captor容器捕获崩溃边界.md)
