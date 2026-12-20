# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.remove_vampire
# 分类
扩展/专项字段
# 参数类型
数字布尔（`0`、`1`）
# 参数约束
- 解药使用 `1`。随机治愈一种疾病另用 `.cure_disease 1`，该路径也可能抽到猩红诅咒。
# 固定值 / 参数候选
- `0`
- `1`
# 语义
- `.remove_vampire 1` 专门移除猩红诅咒，普通疾病保留。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- 猩红诅咒的扎营移除限制不妨碍解药的专用 Effect。
# 常见错误
- 把它当成治疗所有普通疾病的手段。
# 代码案例
- 官方 DLC `580100_crimson_court`：`DarkestDungeon\dlc\580100_crimson_court\features\crimson_court\effects\crimson_court.effects.darkest:16`
```darkest
effect: .name "the_cure" .target "performer" .curio_result_type "positive" .chance 100% .remove_vampire 1  .on_hit true .on_miss true .queue true
```

# 来源与可信度
- 整合版 Effects!A142:D142
- Oni 校对版 Effects!A123
- 配置定位：`dlc/580100_crimson_court/features/crimson_court/effects/crimson_court.effects.darkest:16`。
- 相关专题：[19-Effect性质不够确定](../../Mechanics/19-Effect性质不够确定.md)、[49-扎营技能文件、通用专属分类与图标](../../Mechanics/49-扎营技能文件、通用专属分类与图标.md)
