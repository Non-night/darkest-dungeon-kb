# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

upgrade_discount
# 分类
Buff `stat_type`
# 参数类型
`stat_type`、`stat_sub_type` 为字符串，`amount` 为数值。
# 参数约束
- 自由副类型。用于升级时填相应类别；用于文本时填与本地化键对应的后缀。
# 固定值 / 参数候选
- 按上面的用途填写副类型。
# 语义
- 按副类型修正装备或技能升级折扣。也可用不存在的自定义副类型挂接本地化文本。
## 存档数字 ID 与 amount 默认分类
- 存档 `stat_type` 数字 ID：`23`。
- `amount` 正值：增益；负值：减益；零值：减益。
- [默认分类与来源对照](../stat_type_amount_classification.md)不等同于实际利害或施加时的抗性判定。
# 作用范围
- 本页说明完整 Buff 定义。Effect 简写的主副类型另按[简写规则](../../Mechanics/14-Effect数值参数与简写Buff.md)核对。
# 引擎行为（重要）
- `armour` 护甲、`weapon` 武器、`combat_skill` 战斗技能、`camping_skill` 扎营技能；折扣文本的自动负号、计数和字节限制见专题 16、100。
- 相应来源可在扎营时清除；若数值显示自带负号，可前置两个字面负号拼成一排短横（迂回表第 268 条 P5022）。见专题 15、49。
- 这是常见的自定义 Buff 描述方案：通过 `stat_sub_type` 拼接 `buff_stat_tooltip_upgrade_discount_<自定义后缀>`，实际本地化对象是该副类型对应的 ID，而不是 Buff 的主 ID。社区习惯上常让自定义 Buff ID 与副类型后缀保持一致，便于追踪，但这只是命名约定。
- `upgrade_discount` 格式化数值前自动带负号。需要破折号样式时，可在文本中再写两个字面负号。原版 `localization/miscellaneous.string_table.xml` 的护甲、武器升级费用（英文 262–263 行、简中 40762–40763 行）均用 `%-d%%`。自动负号是该折扣项的显示行为，不是通用格式语法。详见专题 16。
- 副本中英雄／怪物 Buff 栏详情，仅在 Buff 原本能合并的前提下：本类型不携带附魔时纯文本和计数文本均可合并；文本 Buff 自身携带附魔时不合并。暴击源可与技能源合并且覆盖其普通图标，事件源与技能源不合并；不以原本图标相同为前提，特殊源内部规则本次未测。暂按所有附魔类型处理，未逐类确认；其他界面不作结论。需逐条显示时可直接在附魔 Buff 上写文本。九封2026-11-17报告及知识库编写者长期使用确认，见 Mechanics/16-loc与loc2本地化覆盖优先级.md。
- 技能中折扣正文格式化后保留 127 个 UTF-8 字节，再追加空格；普通饰品同为 127 字节，不追加该空格。Buff 栏正文与真实计时后缀合计 255 字节。其他阶段和调用方见专题 16、100。
- 按消费者保留UTF-8字节计，颜色头9、尾4，源CRLF2、原生LF1；数值展开后计数，%%仅实际格式化为单%时计1。upgrade_discount具名样本为round(-100*amount)，不能推广全部格式参数。
- 实机样本、单项核对、条件推导和配方的适用范围见[专题 100](../../Mechanics/100-技能描述容量拼接排版与面板战斗可见性.md)。
- Rule 不可能直接控制这条自定义文本是否显示；Rule 只影响 Buff/Effect 的实际生效或生命周期，不能把 Rule 结果当作本地化显示开关。需要条件化文本时，必须通过不同 Buff/Effect 的存在与清理等间接路径实现。
- Buff承载的技能自定义文本须保留描述显示；这不适用于新版Effect自身.description_tooltip_id，后者即使Effect.has_description false仍显示。实际挂载且不需进入技能描述的Buff可按用途隐藏。
- 不要仅为隐藏自动描述而把有明显玩家可读意义的普通 Buff 默认写成 `has_description: false`；本方案属于有明确自定义文本引用时的例外设计。
# 常见错误
- 不要省略 `stat_sub_type` 键；空字符串与省略字段不是同一种写法。
# 代码案例
原版／DLC `shared/buffs/base.buffs.json:8019`，`QUIRK_weapon_UPGRADEDISCOUNT_B`，只摘录属性字段。

```json
{"stat_type":"upgrade_discount","stat_sub_type":"weapon","amount":0.2}
```
# 来源与可信度
- 整合版 Buff Types!A46:E50。专题 16、100；整合版 Buff Types!D46。
