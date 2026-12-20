# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.has_description
# 分类
扩展/专项字段
# 参数类型
字符布尔（`true`、`false`）
# 参数约束
- `false` 隐藏自动描述。Effect 自己的 `.description_tooltip_id` 正文仍可显示。
# 固定值 / 参数候选
- `false`
- `true`
# 语义
- 控制本条 Effect 的自动描述，默认显示。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 技能、饰品事件前缀、扎营外层和 Buff 载体的可见性要分别判断。
# 常见错误
- 以为 `.has_description false` 会一并隐藏 `.description_tooltip_id` 的自定义文字。
- 原样保留的旧字段 `.clearguard` 不在现行 Effect 字段表中。仅参照 `.has_description`，不要整行照用。
# 代码案例
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1468`
```darkest
effect: .name "Clear Guard Target" .target "target" .chance 100% .clearguarding 1 .clearguarded 1 .on_hit true .on_miss true .has_description false
```
- 原样保留的旧字段 `.clearguard` 不在现行 Effect 字段表中。仅参照 `.has_description`，不要整行照用。
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:4`
```darkest
effect: .name "Clear Guard" .target "performer" .chance 100% .clearguard 1 .on_hit true .on_miss true .can_apply_on_death false .queue false .has_description false
```
- 游戏本体：`DarkestDungeon\effects\base.effects.darkest:1470`
```darkest
effect: .name "Clear Guard Self" .target "performer" .chance 100% .clearguarding 1 .clearguarded 1 .on_hit true .on_miss true .has_description false
```

# 来源与可信度
- 整合版 Effects!A195:D195
- Oni 校对版 Effects!A174
- 配置定位：`effects/base.effects.darkest:622`。
- 相关专题：[16-loc与loc2本地化覆盖优先级](../../Mechanics/16-loc与loc2本地化覆盖优先级.md)、[100-技能描述容量拼接排版与面板战斗可见性](../../Mechanics/100-技能描述容量拼接排版与面板战斗可见性.md)
