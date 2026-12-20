"""Small state primitives for independent project assertions. Not a combat engine."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass


@dataclass(eq=False)
class Instance:
    owner: object
    buff: dict
    source: object
    clock: str
    remaining: int | None
    active: bool = True

    @property
    def bid(self):
        return self.buff['id']


class State:
    """Stable actor IDs, not ranks. The caller supplies Rule results and resolved timers."""
    def __init__(self, assets):
        self.assets = assets
        self.units = defaultdict(list)
        self.trace = []

    def ids(self, owner):
        return [it.bid for it in self.units[owner]]

    def _clear(self, it):
        targets = set(it.buff.get('clear_buffs_on_rule_active', []))
        if not targets or not it.active:
            return
        kept = []
        for old in self.units[it.owner]:
            if old.bid in targets:
                self.trace.append(('clear', it.owner, it.bid, old.bid, old.source))
            else:
                kept.append(old)
        self.units[it.owner] = kept

    def add(self, owner, bid, *, source, clock, remaining=None, active=None):
        defs = self.assets.buff_defs.get(bid, [])
        if len(defs) != 1:
            raise ValueError(f'missing or ambiguous Buff {bid}')
        buff = defs[0][0]
        if active is None:
            if buff.get('rule_type') != 'always':
                raise ValueError(f'project must evaluate Rule for {bid}')
            active = not buff.get('is_false_rule', False)
        if clock not in ('none', 'till_removed') and (type(remaining) is not int or remaining <= 0):
            raise ValueError('pass a resolved positive duration for a timed instance')
        item = Instance(owner, buff, source, clock, remaining, active)
        self.trace.append(('apply', owner, bid, source))
        if not active and buff.get('remove_if_not_active'):
            return None
        earlier = self.units[owner].copy()
        self.units[owner].append(item)
        self._clear(item)  # the arriving clearer acts even if an older one will remove it
        for old in earlier:
            if not self.units[owner] or self.units[owner][-1] is not item:
                break
            if old.active and bid in old.buff.get('clear_buffs_on_rule_active', []):
                self._clear(old)
        return item if item in self.units[owner] else None

    def set_active(self, item, active):
        if item not in self.units[item.owner]:
            raise ValueError('instance no longer present')
        item.active = active
        if not active and item.buff.get('remove_if_not_active'):
            self.units[item.owner].remove(item)
        else:
            self._clear(item)

    def apply_ids(self, effect, owner, resolve):
        """Call only after eligibility, target mapping, chance and order are settled."""
        row = self.assets.effects[effect]
        if row.uncertain or row.get('buff_type') or not row.many('buff_ids'):
            raise ValueError(f'not an unambiguous named buff_ids list: {effect}')
        for bid in row.many('buff_ids'):
            self.add(owner, bid, **resolve(row, owner, bid))

    def hooks(self, owner, field):
        """Snapshot eligible listeners only. Project decides dispatch and cancellation order."""
        if not field.endswith('additional_effect_ids'):
            raise ValueError('expected an additional_effect_ids field')
        return [(it, eid) for it in self.units[owner] if it.active for eid in it.buff.get(field, [])]

    def advance(self, event, owner=None):
        """One resolved counter decrement, after any earlier effects. No implicit cleanup."""
        if event not in ('before_turn', 'after_turn', 'after_round', 'combat_end', 'quest_end',
                         'quest_complete', 'quest_not_complete'):
            raise ValueError(f'unsupported clock: {event}')
        if (event in ('before_turn', 'after_turn')) != (owner is not None):
            raise ValueError('specify one actor for personal turns only')
        for actor in ([owner] if owner is not None else list(self.units)):
            for it in self.units[actor].copy():
                if it.clock == event or (event == 'after_turn' and it.clock == 'round'):
                    it.remaining -= 1
                    if it.remaining == 0:
                        self.trace.append(('expire', actor, it.bid, it.source))
                        self.units[actor].remove(it)
