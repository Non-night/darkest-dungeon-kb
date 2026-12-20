"""Conditional probability margins, not a simulation of active Rules or event dispatch."""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from .assets import number

PERFORMER = set('performer performer_group performer_group_other performer_adjacent_random '
                'performer_adjacents performer_adjacent_front performer_adjacent_behind'.split())
META = set('name target chance duration on_hit on_miss queue has_description description_tooltip_id '
           'can_apply_on_death can_crit_heal crit_doesnt_apply_to_roll source_heal_type '
           'suppress_resist_popup swap_source_and_target individual_target_actor_rolls '
           'apply_once buff_source_type buff_duration_type buff_is_clear_debuff_valid '
           'dot_irresistible dotSource skill_instant'.split())
BUFF = {'buff_ids', 'buff_type', 'buff_sub_type', 'buff_amount'}
CHANNELS = {'stun': 'stun', 'daze': 'stun', 'dotBleed': 'bleed', 'dotPoison': 'poison',
            'dotShuffle': 'move', 'pull': 'move', 'push': 'move', 'shuffletarget': 'move'}
NATIVE = set(CHANNELS) | {'disease'}
PURE = set('heal stress dotHpHeal dotStress dotBurn cure_bleed cure_poison cure_burn '
           'shuffleparty instant_shuffle'.split())
STAT = {'stun': 'stun_chance', 'bleed': 'bleed_chance', 'poison': 'poison_chance',
        'move': 'move_chance', 'debuff': 'debuff_chance', 'death_blow': 'deathblow_chance',
        'trap': None, 'disease': None}


def classify(row):
    keys = set(row.fields)
    if 'force_resist_type' in keys:
        return 'forced' if row.get('force_resist_type') in STAT else 'unresolved'
    if keys & {'guard', 'clearguarded', 'clearguarding'}:
        return 'exempt'
    if keys & NATIVE:
        return 'native_resist'
    if keys & {'buff_ids', 'buff_type'} and row.get('target') not in PERFORMER:
        return 'possible_buff_resist'
    if keys - META - PURE - BUFF or not (keys & (PURE | {'buff_ids', 'buff_type'})):
        return 'unresolved'
    return 'no_resist'


def channel(row, kind):
    if kind == 'forced':
        return row.get('force_resist_type')
    if kind == 'possible_buff_resist':
        return 'debuff'
    if kind == 'native_resist':
        payloads = set(row.fields) & NATIVE
        if len(payloads) == 1:
            return CHANNELS.get(next(iter(payloads)))
    return None


def baseline(row, kind, spec, issues, failures):
    """Compare to independent design intent, never to a value inferred from the gate."""
    expected = spec.get('normal')
    if (not isinstance(expected, dict) or set(expected) != {'chance', 'type', 'forced', 'crit'}
            or type(expected['crit']) is not bool or type(expected['forced']) is not bool
            or expected['type'] not in STAT):
        issues.append('normal_resist needs normal: chance, type, forced and crit')
        return None
    actual = channel(row, kind)
    if kind == 'no_resist':
        failures.append('normal resistance requested on a resistance-free payload')
    elif actual is None:
        issues.append('unmodelled native resistance formula or mixed payload')
    elif actual != expected['type'] or expected['forced'] != (kind == 'forced'):
        failures.append('resistance type or force policy differs from design')
    if kind == 'possible_buff_resist':
        # Conservative classification is NOT evidence that debuff resistance actually applies.
        issues.append('project must establish actual debuff resistance for this caller and target')
    if kind == 'native_resist':
        if row.get('dot_irresistible') == 'true' and any(k.startswith('dot') for k in row.fields.keys() & NATIVE):
            failures.append('normal DOT target resistance bypassed')
    if expected['crit'] != (row.get('crit_doesnt_apply_to_roll') != 'true'):
        failures.append('crit roll policy differs from design')
    return number(expected['chance'])


def index(db):
    drivers = defaultdict(list)
    matches = defaultdict(set)
    candidates = set()

    def add(bid, buff, src, owned):
        stat = buff.get('stat_type')
        if stat not in {*STAT.values(), 'effect_chance'} or not stat:
            return
        drivers[bid].append((buff, src))
        if stat == 'effect_chance':
            name = buff.get('stat_sub_type')
            if not isinstance(name, str) or not name:
                db.errors.append(f'{src}: missing effect_chance subtype')
                return
            matches[name].add(bid)
            if owned or name in db.owned_effects:
                candidates.add(name)
    for bid, defs in db.buff_defs.items():
        for buff, src, owned in defs:
            add(bid, buff, src, owned)
    for name, row in db.effects.items():
        if row.get('buff_type'):
            add('@' + name, dict(stat_type=row.get('buff_type'), stat_sub_type=row.get('buff_sub_type'),
                amount=row.get('buff_amount'), rule_type=None), row.source, name in db.owned_effects)
    return drivers, matches, candidates


def cases(values):
    if not isinstance(values, list) or not values:
        raise ValueError('both on and off need at least one active-set case')
    for value in values:
        if isinstance(value, list):
            value = {'active': value}
        if not isinstance(value, dict) or set(value) - {'active', 'net'}:
            raise ValueError('expected {active:[...], net:[min,max]}')
        active = value.get('active')
        if not isinstance(active, list) or not all(isinstance(x, str) and x for x in active):
            raise ValueError('active must list driver IDs, including repeated instances if stacked')
        net = value.get('net')
        if net is not None:
            if not isinstance(net, list) or len(net) != 2 or number(net[0]) > number(net[1]):
                raise ValueError('invalid other modifiers minus resistance interval')
            net = tuple(map(number, net))
        yield active, net


def check_one(db, name, spec, drivers, matches):
    result = {'effect': name, 'status': 'unresolved', 'problems': [], 'cases': [],
              'matched': sorted(matches[name])}
    issues, failures = result['problems'], []
    row = db.effects.get(name)
    if not row:
        issues.append('missing Effect in selected environment')
        return result
    kind = classify(row)
    resist = kind in ('possible_buff_resist', 'native_resist', 'forced') or 'force_resist_type' in row.fields
    result.update(source=row.origins, target=row.get('target'), kind=kind)
    issues.extend(row.uncertain)
    if kind in ('unresolved', 'exempt'):
        issues.append('unmodelled or chance-exempt payload')
    # A single additive net interval cannot certify unrelated sub-effects or a
    # special native formula. A valid forced pre-check is a separate path.
    if kind == 'native_resist':
        if (channel(row, kind) is None or set(row.fields) - META - NATIVE
                or 'shuffletarget' in row.fields or row.get('dot_irresistible') == 'true'):
            issues.append('unmodelled, mixed or timing-dependent native resistance path')
    if kind == 'possible_buff_resist' and set(row.fields) - META - BUFF:
        issues.append('mixed or unknown Buff payload; check each probability path')
    if row.get('skill_instant') == 'true' or {'keyStatus', 'monsterType'} & row.fields.keys():
        issues.append('special instant probability')
    flag = row.get('crit_doesnt_apply_to_roll', 'false')
    if flag not in ('true', 'false'):
        issues.append('invalid crit flag')
    ignore = flag == 'true'
    shifts = {Decimal(0)}
    if not ignore:
        shifts.update(db.rules.values())
        if not db.rules or db.rule_errors:
            issues.append('missing or invalid effect_crit_roll_mod; see environment')
    result.update(crit_disabled=ignore, roll_mods=sorted(shifts))
    implicit = spec is None
    if implicit and len(matches[name]) > 1:
        # No guessing which Rules coincide. Give project code a complete inventory plus
        # counterfactual empty/singleton thresholds, never an inferred on/off contract.
        result['inventory'] = {}
        base = number(row.get('chance', 1))
        for bid in sorted(matches[name]):
            group = []
            for buff, src in drivers[bid]:
                amount = number(buff['amount'])
                group.append(dict(source=src, amount=amount,
                                  hard_risk=resist and abs(amount) <= 10,
                                  small=abs(amount) <= 5,
                                  alone_min=base + amount - max(shifts),
                                  alone_max=base + amount - min(shifts)))
            result['inventory'][bid] = group
        result['status'] = 'candidate'
        result['base_range'] = [base - max(shifts), base - min(shifts)]
        issues.append('need project on/off sets for multiple modifiers')
        return result
    if implicit or spec == 'single':
        if len(matches[name]) != 1:
            issues.append('need project on/off sets; multiple or no matching modifiers')
            return result
        bid = next(iter(matches[name]))
        if len(drivers[bid]) != 1:
            issues.append('ambiguous driver ID')
            return result
        spec = {'on': [[bid]], 'off': [[]]}
        if number(drivers[bid][0][0]['amount']) < 0:
            spec['on'], spec['off'] = spec['off'], spec['on']
    if not isinstance(spec, dict) or set(spec) - {'on', 'off', 'size0', 'drivers', 'on_intent', 'normal'}:
        raise ValueError('unknown gate plan keys')
    if type(spec.get('size0', False)) is not bool:
        raise ValueError('size0 must be boolean')
    intent = spec.get('on_intent', 'guaranteed' if kind == 'no_resist' else None)
    result['on_intent'] = intent
    expected = None
    if intent == 'normal_resist':
        expected = baseline(row, kind, spec, issues, failures)
        result['normal'] = spec.get('normal')
    elif intent != 'guaranteed' or 'normal' in spec:
        issues.append('declare on_intent: guaranteed or normal_resist; normal only for normal_resist')
    branches = [(side, ids, net) for side in ('on', 'off') for ids, net in cases(spec.get(side))]
    used = {bid for _, ids, _ in branches for bid in ids}
    gate_ids = spec.get('drivers', sorted(used))
    if not isinstance(gate_ids, list) or not gate_ids or not set(gate_ids) <= used:
        raise ValueError('gate drivers must be present in declared cases')
    unused = matches[name] - used
    if unused:
        issues.append('other same-name modifiers: ' + ', '.join(sorted(unused)[:4]))
    amounts = {}
    result['drivers'] = {}
    for bid in sorted(used):
        if len(drivers[bid]) != 1 or len(db.buff_defs.get(bid, [])) > 1:
            issues.append(f'{bid}: missing/ambiguous modifier')
            continue
        b, src = drivers[bid][0]
        stat = b['stat_type']
        if stat == 'effect_chance':
            if b['stat_sub_type'] != name:
                failures.append(f'{bid}: wrong Effect name')
        elif STAT.get(channel(row, kind)) != stat or (kind != 'forced' and row.get('shuffletarget')):
            issues.append(f'{bid}: cannot establish category rate for this payload')
        if b.get('rule_type') == 'skill' or (b.get('rule_type') == 'always' and b.get('is_false_rule')):
            issues.append(f'{bid}: Rule may not grant the declared amount')
        if bid.startswith('@') and bid[1:] in db.effects:
            issues.extend(db.effects[bid[1:]].uncertain)
        amount = number(b['amount'])
        amounts[bid] = amount
        result['drivers'][bid] = {'amount': amount, 'source': src}
        if bid in gate_ids and resist and abs(amount) <= 10:
            failures.append(f'{bid}: possible resistance requires |amount| > 10')
    if set(amounts) != used:
        return result
    small = any(abs(amounts[x]) <= 5 for x in gate_ids)
    result['small'] = small
    base = number(row.get('chance', 1))
    for side, ids, net in branches:
        p = base + sum(amounts[x] for x in ids)
        case = {'side': side, 'active': ids, 'base_plus_active': p, 'net': net}
        result['cases'].append(case)
        if side == 'on' and intent == 'normal_resist':
            # Only the artificial gate may be cancelled. Ordinary active rates, the
            # target's resistance and the native crit roll remain on both sides.
            restored = base + sum(amounts[x] for x in ids if x in gate_ids)
            case.update(restored_chance=restored, expected_chance=expected,
                        matches_baseline=None if expected is None else restored == expected)
            if expected is not None and restored != expected:
                failures.append(f'on: restored {restored}, expected normal chance {expected}')
            if net is not None:
                case['threshold_range'] = [p + net[0] - max(shifts), p + net[1] - min(shifts)]
            continue
        if side == 'on' and intent != 'guaranteed':
            case['meets_bound'] = None
            continue
        if resist and net is None:
            issues.append('need bounds on other application rates minus resistance')
            case['meets_bound'] = None
            continue
        low, high = net or (0, 0)
        worst = p + (low - max(shifts) if side == 'on' else high - min(shifts))
        strict_margin = resist and spec.get('size0', False)
        ok = (worst >= (10 if strict_margin else 1) if side == 'on' else
              worst <= -10 if strict_margin else worst < 0)
        case.update(worst=worst, meets_bound=ok)
        if not ok:
            failures.append(f'{side}: worst={worst} violates branch margin')
    result['problems'] = list(dict.fromkeys(failures + issues))
    if implicit:
        result['status'] = 'candidate'
    elif failures:
        result['status'] = 'violation'
    elif not issues and not db.errors and not db.notes:
        result['status'] = ('small_scope_only' if small else
                            'normal_resist_scope_only' if intent == 'normal_resist' else 'scope_only')
    return result


def audit_gates(db, plan=None):
    """Plans supply intent and reachable combinations, never copies of runtime amounts."""
    plan = {} if plan is None else plan
    if not isinstance(plan, dict) or set(plan) - {'ordinary', 'single', 'gates'}:
        raise ValueError('plan keys: ordinary, single, gates')
    declared = plan.get('gates', {})
    if not isinstance(declared, dict) or any(not isinstance(v, dict) for v in declared.values()):
        raise ValueError('gates must map exact names to case objects')
    specs = dict(declared)
    for key in ('single', 'ordinary'):
        names = plan.get(key, [])
        if not isinstance(names, list):
            raise ValueError(f'{key} must be a list')
        for name in names:
            if not isinstance(name, str) or not name or name in specs:
                raise ValueError(f'invalid or duplicate intent: {name}')
            specs[name] = key
    drivers, matches, candidates = index(db)
    results = []
    for name in sorted(candidates | specs.keys()):
        spec = specs.get(name)
        if spec == 'ordinary':
            if name not in candidates or name not in db.effects:
                raise ValueError(f'stale ordinary exclusion: {name}')
            results.append({'effect': name, 'status': 'excluded_ordinary'})
            continue
        try:
            row = check_one(db, name, spec, drivers, matches)
        except (KeyError, TypeError, ValueError, ArithmeticError) as e:
            row = {'effect': name, 'status': 'unresolved', 'problems': [str(e)]}
        results.append(row)
    return results
