# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.health_damage_blocks
# 分类
扩展/专项字段
# 参数类型
一个层数
# 参数约束
- 原版最多叠加 2 层。通常取整后伤害至少 1 才耗一层，穿格挡的伤害类型另算。
# 固定值 / 参数候选
- 一个层数
# 语义
- 给目标增加护体格挡层数。
- 常说的蛇皮、格挡、护体格挡、蛇鳞通常指这个效果。讨论道具时也可能指 `snake_scale`。（知识库编写者 2026-09-24、10-26 确认）
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 原版全局文件规定护体格挡可叠加上限为2层。
# 常见错误
- 把无视防御当成无视格挡。能否穿格挡还要看伤害类型。
# 代码案例
- 官方 DLC `702540_shieldbreaker`：`DarkestDungeon\dlc\702540_shieldbreaker\effects\shieldbreaker.effects.darkest:74`
```darkest
effect: .name "SB Aegis" .target performer .chance 100% .health_damage_blocks 2 .on_hit true .on_miss false .queue true
```
- 官方 DLC `702540_shieldbreaker`：`DarkestDungeon\dlc\702540_shieldbreaker\effects\shieldbreaker.effects.darkest:149`
```darkest
effect: .name "snake_scale" .target target .chance 100% .health_damage_blocks 1 .on_hit true .on_miss false .queue true
```
- 官方 DLC `702540_shieldbreaker`：`DarkestDungeon\dlc\702540_shieldbreaker\effects\shieldbreaker.effects.darkest:140`
```darkest
effect: .name "add_health_damage_block_performer" .target performer .chance 100% .health_damage_blocks 2 .on_hit true .on_miss false .queue true
```

# 来源与可信度
- 整合版 Effects!A200:D200
- Oni 校对版 Effects!A179
- 知识库编写者术语确认（2026-09-24）：“护体格挡”指 `.health_damage_blocks`。
- 配置定位：`dlc/702540_shieldbreaker/effects/shieldbreaker.effects.darkest:74`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[69-正负穿甲与防御边界](../../Mechanics/69-正负穿甲与防御边界.md)
