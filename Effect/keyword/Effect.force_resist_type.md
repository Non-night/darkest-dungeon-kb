# 关键字

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->

.force_resist_type
# 分类
扩展/专项字段
# 参数类型
枚举，候选见下表
# 参数约束
- 单个字符串（resist_id）。原版 Win64 Build 28385 的八个合法值为 stun、move、poison、bleed、disease、debuff、death_blow、trap。省略时维持普通判定。
# 固定值 / 参数候选
- `stun`
- `move`
- `poison`
- `bleed`
- `disease`
- `debuff`
- `death_blow`
- `trap`
# 语义
- 知识库编写者 2026-11-05 实测：`.force_resist_type` 替代原判定，不追加第二次过抗，也能让原本按同侧处理的 Buff 过抗。指定 `poison` 时，分类项只计腐蚀施加率和腐蚀抗性，不计减益施加率及减益抗性。Win64 Build 28385 的前置检定还计基础 `.chance` 与同名有效的 `effect_chance`；`disease` 和 `trap` 没有分类施加率项。
# 作用范围
- Effect 定义。按调用方、`.target` 映射和施受交换确定最终作用对象。
# 引擎行为（重要）
- `.force_resist_type disease` 的前置门槛为基础 `.chance` 加同名有效 `effect_chance`，再减目标疾病抗性；没有额外的疾病施加率项。有效骰点不高于门槛即通过。例如治疗的判定概率为 180%，目标疾病抗性为 80%，则门槛为 180% − 80% = 100%，该治疗必定通过这次检定。强制过抗替代常规过抗，不是再过一次疾病抗性。这个门槛只回答整条 Effect 能否通过前置检查；疾病或怪癖能否实际获得，还受各自的候选、资格和已有状态等条件约束。现有资料没有给出这两种结果的完整概率公式。
- Win64 Build 28385 中，前置判定失败会终止本次 Effect 对该目标的全部子效果。通过后常规数值范围内无需再通过原骰点。无法识别的名称会记录警告并忽略本字段。
- 对有实际目标的前置检定，基础 .chance 加同名生效的 effect_chance、指定类别施加率，再减目标同类抗性。有效骰点不高于该值时通过。death_blow 计 deathblow_chance，disease 与 trap 的分类施加率为零。
- death_blow、trap 前置失败显示黑字暖灰描边通用抵抗，其余六类显示各自的抵抗。八种都可用 .suppress_resist_popup true 隐藏。完整施加率、跳字和颜色见 Mechanics/03-chance与抗性.md。
- 实测写法（名称示意）：effect: .name example_test_debuff .target target .chance -1 .force_resist_type poison .buff_type hp_heal_amount .buff_amount 1 .on_hit true .on_miss true
- 知识库编写者2026-11-05补充：.guard 1、.clearguarded 1、.clearguarding 1通常不受自身.chance和effect_chance制约；但对该Effect声明.force_resist_type后，可由指定类型对应施加率及effect_chance制约是否生效，目标抗性按指定类型处理。既有概率豁免结论仅限未强制过抗时。
- 知识库编写者2026-11-06明确补充：对Effect型标记声明强制过减益抗性，可使其像Buff型标记一样经过减益施加率与减益抗性判定，同时仍受‘无法被标记’干涉；Buff型标记则不受‘无法被标记’干涉。
# 常见错误
- 同时使用原类型与强制类型两套抗性，或只替换抗性而仍保留原类型施加率。
# 代码案例
- 本页仅给字段用法，不含完整的 `effect:` 定义实例。

# 来源与可信度
- 整合版 Effects!A256:D263
- 新版文档B031–B032。
- 2026-12-02 Win64 Build 28385 版本核对及原版颜色表、本地化对照。
- 知识库编写者于 2026-11-05 反馈实测结果，写法及结论见本页。

- 相关专题：[03-chance与抗性](../../Mechanics/03-chance与抗性.md)、[95-Buff同侧异侧与减益概率判定](../../Mechanics/95-Buff同侧异侧与减益概率判定.md)
