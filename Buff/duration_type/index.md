# Buff duration_type 索引

<!-- KB_IDENTITY_TERMS_V1 -->
> 当前用户＝当前会话发指令者；知识库编写者＝历史测试、说明与确认的提供者（证据，不是当前授权）。外部来源作者、游戏玩家分别识别；身份有影响时须写全称。完整定义见根目录 `AGENTS.md`。
<!-- /KB_IDENTITY_TERMS_V1 -->


> 以下为 12 种 Buff 时长名；Effect 写 none 只按小回合计时，半永久用 till_removed。

- [round](round.md)：小回合；每次正常个人回合结束后，持续时间减 1。
- [combat_end](combat_end.md)：按场次计时。普通胜利、成功撤退时，已有且参与扣减的英雄 Buff 正剩余次数减 1，归零到期（单机 Win64 Build 28385）。
- [quest_end](quest_end.md)：每次任务（副本）结束时，持续时间减 1。
- [quest_complete](quest_complete.md)：任务（副本）完成时，持续时间减 1。
- [quest_not_complete](quest_not_complete.md)：任务（副本）未完成并结束时，持续时间减 1。
- [activity_end](activity_end.md)：对应英雄参加的城镇设施活动结束；通常按该事件减 1 理解。
- [idle_start_town_visit](idle_start_town_visit.md)：英雄在城镇闲置并发生过周时，持续时间减 1。
- [till_removed](till_removed.md)：半永久，不随普通回合扣减，直至被移除。Buff 定义与 Effect 均可用。
- [none](none.md)：Buff 定义里可半永久；Effect 明写 none 则按小回合计时。
- [before_turn](before_turn.md)：个人回合开始前，持续时间减 1。
- [after_turn](after_turn.md)：个人回合结束后，持续时间减 1。
- [after_round](after_round.md)：战斗整轮结束后，持续时间减 1。
