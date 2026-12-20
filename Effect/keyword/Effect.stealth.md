# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.stealth
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 负值 Buff 型潜行可抵消 Effect 型潜行。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.stealth 1` 赋予目标潜行。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 2026-12-11 对照：饰品静态 Buff 在个人回合开始对自己施加 `.stealth 1 .buff_duration_type after_round`，省略 `.duration` 时未见潜行，仅补 `.duration 1` 就正常生效。此组合要写时长，不能据此断定所有场合默认时长均为 0。
# 常见错误
- 在回合开始附魔施加的 `after_round` 潜行中省略时长。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2150`
```darkest
effect: .name "Stealth1" .target "target" .chance 100% .stealth 1 .on_hit true .on_miss false .duration 1
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2151`
```darkest
effect: .name "Stealth2" .target "target" .chance 100% .stealth 1 .on_hit true .on_miss false .duration 2
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:2154`
```darkest
effect: .name "stealth_self" .target "performer" .chance 100% .stealth 1 .on_hit true .on_miss false .duration 2
```

# 来源与可信度
- 整合版 Effects!A196:D196
- Oni 校对版 Effects!A175
- 知识库编写者 2026-12-11 实测，专题 14「潜行省略 .duration 的对照测试」。
- 配置定位：`effects/base.effects.darkest:2150`。
- 相关专题：[14-Effect数值参数与简写Buff](../../Mechanics/14-Effect数值参数与简写Buff.md)
