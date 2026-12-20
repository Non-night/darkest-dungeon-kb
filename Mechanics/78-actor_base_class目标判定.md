# actor_base_class 的目标判定

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


## 已确认结论

`actor_base_class` 是进攻型（施术）Rule。**修饰 Effect 层的属性时，看该 Effect 的最终目标**。即使进攻技能选中敌人，其中给队友的 Effect 仍按队友的职业 ID 判定。修饰技能层的属性则看当前技能目标，不能把“随 Effect 目标”用于所有属性。size0、act_out、饰品调用的 Effect 也可用这个条件；要查实际施术者和受术者。见迂回表第 61 条 P1197–1201/X1403–1407 和[专题 79](79-进攻向rule与防御向buff边界.md)。

```json
{
  "rule_type":"actor_base_class",
  "is_false_rule":false,
  "rule_data":{"float":0.0,"string":"hero_id"}
}
```

## 限制

`actor_base_class` 是检查目标的进攻向 Rule。若 `rule_data.string` 填的是 Buff 持有者的职业 ID 或怪物大类 ID，且 Effect 的最终目标正是持有者本人，Rule 不生效。换成另一个同职业或同大类单位时，按该单位重新判定；同 ID 不等于同一个单位。

迂回表第 79 条 P1334–1339/X1586–1592：给所有单位施加针对某指定英雄的极低 `stun_chance`，队友和怪物无法眩晕该英雄，该英雄却仍能眩晕自己。这里失效的是本次修饰，不是 Buff 被移除。

该 Rule 不能在防御型（受术者）Buff 上生效；不能因为技能目标栏写了敌方站位，就把所有同技能的友方 Effect 都当作敌方目标判定。`true/false/null` 三态及取反规则仍按通用 Rule 语义处理。
