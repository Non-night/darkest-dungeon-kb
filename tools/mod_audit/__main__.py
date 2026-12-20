"""python -B -X utf8 -m tools.mod_audit --help"""
import argparse
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
from xml.etree.ElementTree import ParseError

from .assets import Assets, read_json
from .gates import audit_gates
from .tooltip import tooltip


def report(args):
    full = args.only != 'gates'
    # A focused tooltip check should not inherit fold gaps from unrelated skills.
    # Reference checks (including --only all) still cover the entire Mod.
    db = Assets(args.root, args.game, args.compat, skills=full,
                skill_filter=args.skill if args.only == 'tooltips' else None)
    result = dict(scope=[str(p) for p in db.layers], files=db.files,
                  errors=db.errors, notes=db.notes, unresolved_refs=[], gates=[], tooltips=[])
    if args.only in ('all', 'refs'):
        result['unresolved_refs'] = list(db.references())
        if not db.owned_effects and not db.owned_buffs and not db.headers:
            db.notes.append('no target Info, Effect or Buff sources')
    if args.only in ('all', 'gates'):
        result['rules'] = db.rules
        result['rule_errors'] = db.rule_errors
        result['gates'] = audit_gates(db, read_json(args.plan) if args.plan else None)
    if args.only in ('all', 'tooltips'):
        languages = args.lang or sorted({lang for lang, key in db.entries if lang}) or ['schinese']
        for key in db.skills:
            if args.skill and key[2] not in args.skill:
                continue
            for language in languages:
                result['tooltips'].append(tooltip(db, key, language))
        if args.skill:
            for missing in set(args.skill) - {k[2] for k in db.skills}:
                db.notes.append('missing requested skill: ' + missing)
        if not result['tooltips'] and args.only == 'tooltips':
            db.notes.append('no supported skill found')
    gs = Counter(row['status'] for row in result['gates'])
    ts = Counter(row['status'] for row in result['tooltips'])
    result['counts'] = dict(gates=gs, tooltips=ts)
    if db.errors or gs['violation'] or ts['overflow']:
        code = 1
    elif db.notes or result['unresolved_refs'] or gs['candidate'] or gs['unresolved'] or ts['unresolved']:
        code = 2
    elif gs['small_scope_only']:
        code = 3
    else:
        code = 0
    result['exit'] = code
    return result


def summary(data):
    print('roots (union):', ' | '.join(data['scope']))
    print('files:', data['files'], 'gates:', dict(data['counts']['gates']),
          'tooltips:', dict(data['counts']['tooltips']))
    if 'rules' in data:
        print('effect_crit_roll_mod:', sorted({str(x) for x in data['rules'].values()}),
              'files:', len(data['rules']), 'invalid:', len(data['rule_errors']))
    for key in ('errors', 'notes', 'unresolved_refs', 'rule_errors'):
        for value in data.get(key, [])[:3]:
            print(key, value)
    for kind in ('violation', 'unresolved', 'candidate', 'small_scope_only'):
        rows = [row for row in data['gates'] if row['status'] == kind]
        for row in rows[:2]:
            print(kind, row['effect'], '; '.join(row['problems'][:2]))
    for kind in ('overflow', 'unresolved', 'xml_scope_only'):
        seen = set()
        for row in data['tooltips']:
            key = (row['skill'], row['language'])
            if row['status'] != kind or key in seen or len(seen) >= 6:
                continue
            seen.add(key)
            print(kind, *key, 'level(code)', row['level'], 'custom', row['common']['custom_subtotal'],
                  'common(estimate)', row['costs']['common']['size'],
                  '; '.join((row['overflow'] + row['warnings'] + row['unresolved'])[:2]))
    print('Sampled output. --json for all cases. Static scope only; exit:', data['exit'])


def main():
    parser = argparse.ArgumentParser(description='Offline Mod inspection, no game execution or file writes')
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--game', type=Path, required=True, help='installation, never a mods collection')
    parser.add_argument('--compat', type=Path, action='append', default=[], help='repeat for explicit dependencies')
    parser.add_argument('--only', choices=['all', 'gates', 'refs', 'tooltips'], default='all')
    parser.add_argument('--plan', type=Path, help='project-owned gate intents JSON')
    parser.add_argument('--skill', action='append', help='limit tooltip analysis to this exact skill ID')
    parser.add_argument('--lang', action='append', help='limit tooltip analysis to this language')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    if args.plan and args.only not in ('all', 'gates'):
        parser.error('--plan requires gates or all')
    try:
        result = report(args)
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError, ParseError) as e:
        result = {'errors': [str(e)], 'exit': 2}
    if args.json:
        print(json.dumps(result, default=lambda v: float(v) if isinstance(v, Decimal) else str(v),
                         ensure_ascii=False, allow_nan=False))
    elif 'counts' in result:
        summary(result)
    else:
        print('Unable to evaluate:', *result['errors'])
    return result['exit']


if __name__ == '__main__':
    raise SystemExit(main())
