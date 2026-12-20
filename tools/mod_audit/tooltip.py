"""Topic 100: byte budgets before each truncation, not a universal UI renderer."""
from __future__ import annotations

import re
from collections import defaultdict
from decimal import ROUND_HALF_UP
from .assets import COMMON_ORDER, number

OPEN = re.compile(r'\{colour_start\|[^{}\r\n]+\}')
END = '{colour_end}'
LEGACY = {'upgrade_discount', 'quirk_tag_evolution_duration'}
LIMITS = {'effect': 255, 'modern': 255, 'legacy': 127, 'mode_name': 63,
          'buff_bar': 255, 'camp_selection': 511, 'mode': 255, 'common': 511, 'final': 511}


def slots(text):
    """Count already expanded text; neither convert LF to CRLF nor globally collapse %% ."""
    return len(OPEN.sub('0' * 9, text).replace(END, '0' * 4).encode('utf-8'))


def stage(kind, size):
    cap = LIMITS[kind]
    if size is None:
        return dict(kind=kind, size=None, cap=cap, retained=None, overflow=None)
    if not isinstance(size, int) or size < 0:
        raise ValueError('expected nonnegative size')
    kept = min(size, cap)
    if kind == 'modern':
        kept = min(kept + 1, cap)
    if kind == 'legacy':
        kept += 1
    return dict(kind=kind, size=size, cap=cap, retained=kept, overflow=size > cap)


def join(sizes):
    if any(x is None for x in sizes):
        return None
    return sum(sizes) + max(0, sum(x > 0 for x in sizes) - 1)


def pipeline(common, modes):
    """Inputs are fully expanded block costs. Include one LF between non-empty blocks."""
    base = stage('common', common)
    panel = [base['retained']]
    battle, blocks = {}, {}
    for mode, (label, body) in modes.items():
        title, delta = stage('mode_name', label), stage('mode', body)
        blocks[mode] = {'name': title, 'body': delta}
        panel.extend((title['retained'], delta['retained']))
        battle[mode] = stage('final', join([base['retained'], delta['retained']]))
    if not battle:
        battle['default'] = stage('final', base['retained'])
    return dict(common=base, modes=blocks, HeroPanel=stage('final', join(panel)), Battle=battle)


def buckets(items, per_line=0):
    """Pairs (bucket, rendered item bytes). One counter shared across non-empty buckets."""
    if per_line < 0:
        raise ValueError('negative condense unsupported')
    totals, separators, counter = defaultdict(int), 0, 0
    for key, size in items:
        if type(size) is not int or size < 0:
            raise ValueError('unresolved or invalid item size; cannot calculate bucket separators')
        if not size:
            continue
        if totals[key]:
            counter += 1
            sep = 3 if per_line and counter % per_line else 1
            totals[key] += sep
            separators += sep
        totals[key] += size
    return dict(totals), separators


def format_buff(text, buff):
    """Skill application only. A tray can show a different value or literal text."""
    stat = buff['stat_type']
    if '%d' not in text:
        # An unsupported integer format is not a fixed, already expanded string.
        if re.search(r'%(?:[0-9$.+-]*[dsifgu])', text) or ('%%' in text and stat in LEGACY):
            return None
        return text
    residue = text.replace('%%', '')
    if residue.count('%d') != 1 or '%' in residue.replace('%d', ''):
        return None
    value = number(buff['amount'])
    if stat == 'combat_stat_add' and buff.get('stat_sub_type') == 'attack_rating':
        value *= 100
    elif stat == 'upgrade_discount':
        value *= -100
    elif stat != 'quirk_tag_evolution_duration' or abs(value % 1) == number('.5'):
        return None
    return text % int(value.to_integral_value(rounding=ROUND_HALF_UP))


def tray_format_warnings(db, lang, effect):
    """Spot a known tray hazard even when the skill replaces the whole Effect."""
    if effect.get('skill_instant') == 'true':
        return
    for bid in effect.many('buff_ids'):
        defs = db.buff_defs.get(bid, ())
        if len(defs) != 1:
            continue
        buff = defs[0][0]
        key = buff.get('description_tooltip_id')
        if (not key or buff.get('has_description') is False
                or buff.get('stat_type') != 'combat_stat_add'
                or buff.get('stat_sub_type') != 'attack_rating'):
            continue
        text = db.entries.get((lang, key))
        if (text and re.search(r'(?<!%)%[+]d', text)
                and buff.get('amount') is not None and number(buff['amount']) > 0):
            yield (f'Buff tray {bid} ({key}): %+d printed literally in the tested ACC case; '
                   'use +%d only for positive totals (topic 16)')


def options(row):
    if not row:
        return {}
    return {k: row.get(k) for k in row.fields if k.startswith('condensed_tooltip')}


def stats(skill, lang, issues):
    # Topic 100 §7 fixed Simplified Chinese samples, marginal LF excluded here.
    fields = skill.fields
    extra = set(fields) - set(('id level effect launch target valid_modes type atk dmg crit is_crit_valid '
                               'is_stall_invalidating generation_guaranteed per_battle_limit '
                               'self_target_valid').split()) - set(options(skill))
    extra = sorted(x for x in extra if not x.endswith('_effects'))
    if extra:
        issues.append('other skill fields: ' + ','.join(extra))
    costs = []
    if {'type', 'atk', 'crit', 'dmg'} & fields.keys():
        if lang != 'schinese' or skill.get('type') not in ('melee', 'ranged'):
            issues.append('unresolved native skill stats')
            return None
        issues.append('stat costs conditional on topic 100 Simplified Chinese samples')
        if skill.get('condensed_tooltip_type') != 'true':
            costs.append(19)
        lines = []
        for key in ('atk', 'dmg', 'crit'):
            value = number(skill.get(key, 0)) * 100
            if not value:
                continue
            if key == 'crit' and skill.get('is_crit_valid') == 'false':
                issues.append('crit visibility unresolved')
            digits = str(abs(int(value)))
            if key != 'crit' and value != int(value):
                issues.append('noninteger native rounding')
            lines.append(({'atk': 15, 'dmg': 17, 'crit': 19}[key]) + len(digits))
        if lines:
            costs.append(join(lines) + (2 * (len(lines) - 1) if skill.get('condensed_tooltip_stats') == 'true' else 0))
    return join(costs)


def render_block(db, lang, refs, n, issues, warnings):
    records, parts = [], []
    unknown = False
    for name in refs:
        e = db.effects.get(name)
        if not e:
            issues.append('missing Effect ' + name)
            unknown = True
            continue
        issues.extend(e.uncertain)
        warnings.extend(tray_format_warnings(db, lang, e))
        heading = e.get('target') == 'performer' and e.get('skill_instant') != 'true' and not (
            {'keyStatus', 'monsterType'} & e.fields.keys())
        bucket = 'self' if heading else 'plain'
        choices = []
        if e.get('description_tooltip_id'):
            choices.append(('effect', e.get('description_tooltip_id'), None))
        elif e.get('has_description') == 'false':
            continue
        elif e.many('buff_ids'):
            for bid in e.many('buff_ids'):
                defs = db.buff_defs.get(bid, [])
                if len(defs) != 1:
                    issues.append('missing/ambiguous Buff ' + bid)
                    unknown = True
                    continue
                buff = defs[0][0]
                if buff.get('has_description') is False:
                    continue
                key = buff.get('description_tooltip_id')
                if key:
                    choices.append(('modern', key, buff))
                elif buff.get('stat_type') in LEGACY:
                    choices.append(('legacy', 'buff_stat_tooltip_' + buff['stat_type'] + '_' + buff['stat_sub_type'], buff))
                else:
                    issues.append('native Buff ' + bid)
                    unknown = True
            issues.append('Buff category/Rule/probability wrappers: ' + name)
            unknown = True
        elif (lang == 'schinese' and e.get('target') == 'target' and e.get('pull') == '2'
              and 1 <= number(e.get('chance', 1)) <= 2 and n == 0):
            issues.append('pull cost conditional on Simplified Chinese three-digit chance sample')
            records.append(dict(effect=name, source=e.source, kind='sample_pull', retained=52))
            parts.append(('plain', 52))
            continue
        else:
            issues.append('native Effect ' + name)
            unknown = True
        for carrier, key, buff in choices:
            text = db.entries.get((lang, key))
            if text is not None:
                if buff is not None:
                    text = format_buff(text, buff)
                elif re.search(r'%%|%[0-9$.+-]*[dsifgu]|\{[^}]+\}', OPEN.sub('', text).replace(END, '')):
                    text = None
            if text is None:
                issues.append('missing/ambiguous Entry or unsupported formatting: ' + str(key))
                unknown = True
            elif lang == 'schinese' and carrier == 'effect':
                plain = OPEN.sub('', text).replace(END, '').lstrip()
                if heading and plain.startswith(('自身：', '自身:')):
                    warnings.append('possible repeated performer heading: ' + name)
                if e.get('target') not in ('performer', 'target'):
                    issues.append('other target grouping: ' + name)
            rec = stage(carrier, slots(text) if text is not None else None)
            rec.update(effect=name, entry=key, source=e.source, buff=buff['id'] if buff else None)
            records.append(rec)
            if rec['retained'] is not None:
                parts.append((bucket, rec['retained']))
    totals, inside = buckets(parts, n)
    sep = inside + max(0, len(totals) - 1)
    heads = 0
    if 'self' in totals:
        if lang == 'schinese':
            heads = 10
        else:
            unknown = True
        issues.append('performer grouping conditional on F66/F67')
    if n and len(totals) > 1:
        issues.append('mixed condense buckets/titles')
        unknown = True
    return dict(items=records, custom_subtotal=sum(r.get('size') or 0 for r in records if 'entry' in r),
                headers=heads if not unknown else None, separators=sep if not unknown else None,
                estimate=None if unknown else join(list(totals.values())) + heads)


def tooltip(db, key, lang):
    actor, header, name, level = key
    skill = db.skills[key]
    art = db.art.get(key) or db.art.get((*key[:3], None))
    issues, warnings = list(skill.uncertain), []
    cfg, alt = options(skill), options(art)
    if art:
        issues.extend(art.uncertain)
    if any(cfg.get(k) != v for k, v in alt.items()):
        issues.append('Art-only/conflicting condense; estimate uses Info')
    n = int(cfg.get('condensed_tooltip_effects_per_line', 8 if cfg.get('condensed_tooltip_effects') == 'true' else 0))
    if n < 0:
        issues.append('unsupported negative condense')
        n = 0
    if n or len(skill.origins) > 1 and cfg:
        issues.append('verify condensed group assignment and load order')
    stat = stats(skill, lang, issues)
    body = render_block(db, lang, skill.many('effect'), n, issues, warnings)
    # The fold has excluded common rows. Partial item costs are not panel totals.
    if COMMON_ORDER in skill.uncertain:
        body['estimate'] = None
    diffs, modes = {}, {}
    for field, refs in skill.fields.items():
        if not field.endswith('_effects') or field == 'condensed_tooltip_effects':
            continue
        mode = field[:-8]
        key_id = 'str_skill_mode_info_' + mode
        title = db.entries.get((lang, key_id))
        block = render_block(db, lang, refs, n, issues, warnings)
        diffs[mode] = block
        modes[mode] = (None if title is None else slots(title), block['estimate'])
        issues.append('verify active mode, panel name and order: ' + mode)
    parts = pipeline(join([stat, body['estimate']]), modes)
    over = []
    for label, obj in [('common', body), *diffs.items()]:
        for rec in obj['items']:
            if rec.get('overflow'):
                over.append(f"{label}: {rec['entry']} {rec['size']}/{rec['cap']}")
    for label, obj in [('common', parts['common']), ('HeroPanel', parts['HeroPanel']), *parts['Battle'].items()]:
        if obj['overflow']:
            over.append(f"{label}: {obj['size']}/{obj['cap']}")
    for mode, obj in parts['modes'].items():
        for label, rec in obj.items():
            if rec['overflow']:
                over.append(f"{mode}.{label}: {rec['size']}/{rec['cap']}")
    # Never turn a known partial sum into an all-clear for an unknown total.
    for label, obj in [('common', body), *diffs.items()]:
        cap = 511 if label == 'common' else 255
        if obj['estimate'] is None and sum(x.get('retained') or 0 for x in obj['items']) > cap:
            warnings.append(f'{label}: known items alone exceed {cap}')
    return dict(skill=name, header=header, level=level, language=lang, source=skill.origins,
                art=alt, info=cfg, common=body, stats=stat, deltas=diffs, costs=parts,
                overflow=over, unresolved=list(dict.fromkeys(issues)), warnings=list(dict.fromkeys(warnings)),
                status='overflow' if over else 'unresolved' if issues or warnings else 'xml_scope_only')
