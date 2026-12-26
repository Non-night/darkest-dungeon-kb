# actor_base_class 的目标判定

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 已确认结论

`actor_base_class` 是进攻型（施术）Rule。**目标型 Rule 若在某项 Effect 属性的结算中参与判断，则看该 Effect 的最终目标**。即使进攻技能选中敌人，其中给队友的 Effect 仍按队友的职业 ID 判定。修饰技能层的属性则看当前技能目标，不能把“随 Effect 目标”用于所有属性。size0、act_out、饰品调用的 Effect 也可用这个条件；要查实际施术者和受术者。见迂回表第 61 条 P1197–1201/X1403–1407 和[专题 79](79-进攻向rule与防御向buff边界.md)。

```json
{
  "rule_type":"actor_base_class",
  "is_false_rule":false,
  "rule_data":{"float":0.0,"string":"hero_id"}
}
```

## 限制

`actor_base_class` 查实际目标的职业或怪物大类，不是「排除自己」的开关。Win64 Build 28385 英雄自用治疗技能实测：施术者以本职业 ID 修饰 `effect_chance`，`.target target` 与 `.target performer` 指向本人时都成立，指向前方十字军时不成立。不能拿自己的职业 ID 当作必不生效的条件；同职业不等于同一单位。

迂回表第 79 条 P1334–1339/X1586–1592（构建号未注明）：给各单位施加针对指定英雄的极低 `stun_chance` 后，队友和怪物不能眩晕该英雄，该英雄仍能自晕。DR287 在 Build 28385 复现了职业条件未压住自晕的一侧，未复测旧例的队友或怪物施晕。不能从自晕结果推出「目标是本人，Rule 一定失效」。见[两组实测对读](#自晕对照effect_chance-与-stun_chance)。

该 Rule 不能在防御型（受术者）Buff 上生效；不能因为技能目标栏写了敌方站位，就把所有同技能的友方 Effect 都当作敌方目标判定。`true/false/null` 三态及取反规则仍按通用 Rule 语义处理。

## 自用技能的目标 Rule 对照

**[高度可信] 目标是本人，不等于目标不存在。** 2026-12-22，知识库编写者在 Win64 Build 28385 用临时改造的自用治疗技能实测。二号位测试英雄自用一次，一号位为十字军。施术者身上的 `effect_chance` 按指定 Effect 的**最终目标**判定；技能未选外部目标也不妨碍本次 `actor_base_class` 匹配自己。不是原版职业自带行为。

**读表**：T = `.target target`（本次为自己），P = `.target performer`（自己），F = `.target performer_adjacent_front`（前方队友）。同一条件分别测试原条件与 `is_false_rule: true`，只见原条件结果记「真」，只见取反结果记「假」，均未出现记「双空」，没有设置该对照记「—」。**T 和 P 共有的项目结果一致。**

| 判定项（本次参数） | T | P | F |
|---|---|---|---|
| `actor_base_class` = 本职业 ID | 真 | 真 | 假 |
| `actor_base_class` = `crusader` | — | — | 真 |
| `target_in_rank` = 1（二号位） | 真 | 真 | 假 |
| `target_in_rank` = 0（一号位） | 假 | — | 真 |
| `target_hpabove` = 0.01、`target_hpbelow` = 1 | 真 | 真 | 真 |
| `actorStatus` = `tagged`、`bleeding`、`poisoned`、`burning` | 真 | 真 | 假 |
| `target_is_burning`、`target_is_stealthed` | 真 | 真 | 假 |
| `target_is_guarding`（我守队友时） | 真 | 真 | 假 |
| `target_is_guarded`（队友守我时） | 真 | 真 | 假 |
| `target_is_vampire`、`is_target_corpse` | 假 | 假 | 假 |
| `actorStatus` = `stunned`、`dazed`、`virtued`、`afflicted` | 假 | 假 | 假 |
| `monsterSize` ≥ 1、`monsterType` = `man` | 双空 | 双空 | 双空 |

- 原技能净化后，给本人挂标记、流血、腐蚀、燃烧和潜行，读完移除。守护分两个窗口建立、读取、解除：我守队友时，队友的 `target_is_guarded` 为真；队友守我时，队友的 `target_is_guarding` 为真。画面上守护短暂出现后消失符合清理顺序，不是判定失败。另用持有者 Rule 对照；这不是 `has_buff` 查 `guarded` 的测试。
- 血病、小尸体与四种未具备的状态只测到普通假，证明本次取反可用，不等于测过阳性。两项怪物条件在**两个英雄**上均双空，与[三值模型](../Buff/buff_schema.md#rule-的有效判定范围与三值逻辑)的无有效上下文表现相符，不能说成「只有对自己失效」，也不靠双空断言内部返回值。生命比例不是等号边界实验。
- 复核方式：普通 `.queue false`，原条件和取反各指向不同的具名结果 Effect，基础 `.chance -2000%`、`.crit_doesnt_apply_to_roll true`、不强制过抗；各由相应 `effect_chance`（`amount: 40`，即 +4000 个百分点）放行。判据是**指定单位实际得到的无条件结果 Buff**，不是概率门是否挂上。先核对三条无条件基准与末尾标记，再读正反结果。一次施放，不把重复观察当多次复现。
- 范围只到这里的英雄、自用技能和 `effect_chance`。不外推怪物自用、攻击直伤、群体、反击、饰品、其他施加率，也未测自用技能与其他调用间的刷新时点。

## 自晕对照：effect_chance 与 stun_chance

**[高度可信] 同为 Win64 Build 28385，同一个目标类 Rule 在一个概率属性上能筛自身，不代表另一属性也能照搬。** 自用治疗测试用 `effect_chance` 按名称放行具名结果 Effect：自选 `target` 和 `performer` 都能以 `actor_base_class` 匹配本人职业；指定前方十字军时，查施术者职业只有取反成立，改查十字军职业则成立。DR287 测的是另一条路径：用 `stun_chance` 降低原生眩晕的施加率，职业条件没有压住自晕。

**DR287，2026-12-22（UTC），单英雄自晕测试。** 每格为「自晕 / 有效施放」，共 50 次。测试英雄持有下表的 Buff，并且也是自晕 Effect 的最终目标。

| 施术者持有的 `stun_chance` | 攻击 AWR | 攻击 `queue true` | 攻击 `queue false` | 友方 `performer` | 友方 `target` 选自己 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `always`，`amount: 0` | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| `always`，`amount: -40` | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 |
| `actor_base_class` 匹配本人职业，`amount: -40` | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| `actor_base_class` 改查十字军职业，`amount: -40` | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |
| `actor_base_class` 匹配本人职业后取反，`amount: -40` | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |

- 攻击初始选中四号位 C 型骸骨神射手，零直伤，自晕 Effect 一律指向 `performer`；AWR 为 `.apply_with_result true .queue false`。友方两路都以普通 `queue true` 执行，技能实际选自己，没有独立 AWR。
- 各路固定 `.chance 2000% .stun 1 .apply_once true .crit_doesnt_apply_to_roll true .on_hit true .on_miss true`，未强制过抗。使用不结束回合的技能，每次先清理再挂本组修正，其他修正和抗性保持一致，无自晕的样本也以独立标志确认技能已经施放。表中的 amount 是游戏文件中的原值。该组还记录了眩晕未排队的提示；对应的零修正基线仍可自晕，提示不能解释职业条件为何未阻断自晕。
- **用法：** DR287 的 `actor_base_class` 条件型 `stun_chance` 不可当作可靠的自晕开关。表中三种职业条件的结果相同，并没有证实 Rule 返回真、假或无有效上下文，也没有定位在哪一步没用到修正。两组测试的英雄、结果 Effect 和部分时序不同，不是同条件只换 `stat_type` 的对打。是否可在这五条自晕路径上用有职业条件的 `effect_chance` 直接修饰该眩晕 Effect，不是本次已测结论。


