"""Synthetic, project-independent fixtures. No game installation or network needed."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

from .__main__ import report
from .assets import Assets, localizations, merge, number, parse, skill_levels
from .gates import audit_gates, classify
from .replay import State
from .tooltip import buckets, format_buff, pipeline, slots, stage, tooltip


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(content, str):
        content = json.dumps(content)
    path.write_bytes(content.encode('utf8'))


def buff(bid, **kw):
    return dict(id=bid, rule_type='always', **kw)


def driver(bid, amount, name='check'):
    return buff(bid, stat_type='effect_chance', stat_sub_type=name, amount=amount)


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.game, self.root, self.other = [self.home / n for n in ('game', 'target', 'compat')]
        self.rule(self.game, -.2)
        self.fx, self.bs = self.root / 'effects/a.effects.darkest', self.root / 'shared/buffs/a.buffs.json'
        self.info = self.root / 'heroes/a/a.info.darkest'
        self.xml = self.root / 'localization/text.string_table.xml'
        self.set_gate()

    def rule(self, folder, value):
        write(folder / 'shared/rules.json', {'effect_crit_roll_mod': value})

    def set_gate(self, base='-1', amount=2, extra='', target='performer', payload='.heal 1'):
        write(self.fx, f'effect: .name check .target {target} .chance {base} {payload} {extra}')
        write(self.bs, {'buffs': [driver('toggle', amount)]})

    def db(self, *refs):
        return Assets(self.root, self.game, refs)

    def check_gate(self, *refs, plan=None):
        return audit_gates(self.db(*refs), {'single': ['check']} if plan is None else plan)[0]

    def cli(self, plan, **kw):
        path = self.home / 'plan.json'
        write(path, plan)
        return report(SimpleNamespace(root=self.root, game=self.game, compat=[], only='gates', plan=path, **kw))


class Gates(Folder):
    def test_status_is_not_boolean_success(self):
        self.assertEqual(self.check_gate()['status'], 'small_scope_only')
        self.assertEqual(self.cli({'single': ['check']})['exit'], 3)
        self.assertEqual(self.cli({})['exit'], 2)
        self.assertEqual(self.check_gate(plan={'ordinary': ['check']})['status'], 'excluded_ordinary')
        self.set_gate(amount=5)
        self.assertEqual(self.check_gate()['status'], 'small_scope_only')
        self.set_gate(amount=6)
        self.assertEqual(self.check_gate()['status'], 'scope_only')

    def test_off_strict_negative_equality_and_percent_units(self):
        for p, status in [('-20%', 'violation'), ('-19.9%', 'violation'), ('-20.1%', 'small_scope_only')]:
            self.set_gate(p)
            self.assertEqual(self.check_gate()['status'], status)
        self.set_gate('100%', -1.2)
        self.assertEqual(self.cli({'single': ['check']})['exit'], 1)

    def test_all_scopes_and_crit_penalty(self):
        self.rule(self.game / 'dlc/d/features/f/modes/extra', -.25)
        self.rule(self.root / 'modes/m', -.3)
        self.rule(self.other, .2)
        self.rule(self.game / 'mods/unrelated', 100)
        self.rule(self.root / 'features/.hidden', 100)
        self.set_gate('-100%', amount=2, extra='.crit_doesnt_apply_to_roll false')
        self.assertEqual(self.check_gate()['status'], 'small_scope_only')
        r = self.check_gate(self.other)
        self.assertEqual(r['roll_mods'], list(map(number, ['-.3', '-.25', '-.2', 0, '.2'])))
        self.assertEqual(r['status'], 'violation')
        self.assertEqual(r['cases'][0]['worst'], number('.8'))
        self.set_gate('-100%', amount=2.2)
        self.assertEqual(self.check_gate(self.other)['status'], 'small_scope_only')
        self.set_gate('-.3')
        self.assertEqual(self.check_gate()['status'], 'violation')

    def test_disable_crit_is_the_only_bypass(self):
        write(self.other / 'shared/rules.json', {})
        self.assertEqual(self.check_gate(self.other)['status'], 'unresolved')
        self.set_gate('-.01', extra='.crit_doesnt_apply_to_roll true')
        self.assertEqual(self.check_gate(self.other)['status'], 'small_scope_only')
        self.set_gate('0', extra='.crit_doesnt_apply_to_roll true')
        self.assertEqual(self.check_gate()['status'], 'violation')
        self.set_gate('-.2')
        write(self.fx, self.fx.read_text() + '\neffect: .name check .target performer .crit_doesnt_apply_to_roll true')
        self.assertEqual(self.check_gate()['status'], 'small_scope_only')

    def test_performer_exemption_is_buff_only(self):
        for target in ['performer', 'performer_group', 'performer_group_other', 'performer_adjacents']:
            self.set_gate(target=target, payload='.buff_ids T')
            self.assertEqual(self.check_gate()['kind'], 'no_resist')
        for target in ['target', 'target_group', 'target_group_other', 'target_enemy_rank']:
            self.set_gate(target=target, payload='.buff_ids T')
            self.assertEqual(self.check_gate()['status'], 'violation')
            self.set_gate(target=target, payload='.dotHpHeal 2')
            self.assertEqual(self.check_gate()['kind'], 'no_resist')
        for payload in ('.dotBleed 1', '.stun 1', '.heal 2 .force_resist_type trap', '.buff_ids T .push 2'):
            self.set_gate(payload=payload)
            self.assertEqual(self.check_gate()['status'], 'violation')

    def test_resist_floor_and_final_bounds_are_independent(self):
        plan = {'gates': {'check': {'size0': True, 'on_intent': 'guaranteed', 'on': [{'active': ['toggle'], 'net': [-5, 0]}],
                                    'off': [{'active': [], 'net': [-5, 0]}]}}}
        for amount, expected in [(10, 'violation'), (25, 'violation'), (26, 'scope_only')]:
            self.set_gate('-11', amount, extra='.force_resist_type debuff')
            self.assertEqual(self.check_gate(plan=plan)['status'], expected)
        self.assertEqual(self.check_gate()['status'], 'unresolved')
        self.set_gate('11', -10, extra='.force_resist_type debuff')
        self.assertEqual(self.check_gate()['status'], 'violation')

    def test_resistance_intent_must_precede_the_on_check(self):
        self.set_gate('120%', -20, payload='.dotBleed 1')
        spec = {'on': [{'active': [], 'net': [-1, 0]}], 'off': [{'active': ['toggle'], 'net': [-1, 0]}]}
        plan = {'gates': {'check': spec}}
        r = self.check_gate(plan=plan)
        self.assertEqual(r['status'], 'unresolved')
        self.assertIsNone(r['cases'][0]['meets_bound'])
        spec['on_intent'] = 'guaranteed'
        self.assertEqual(self.check_gate(plan=plan)['status'], 'violation')
        spec['on_intent'] = 'normal_resist'
        self.assertEqual(self.check_gate(plan=plan)['status'], 'unresolved')
        spec['normal'] = dict(chance='120%', type='bleed', forced=False, crit=True)
        r = self.check_gate(plan=plan)
        self.assertEqual(r['status'], 'normal_resist_scope_only')
        self.assertEqual(r['cases'][0]['threshold_range'], [number('.2'), number('1.4')])
        spec['off'][0]['net'] = [0, 19]
        self.assertEqual(self.check_gate(plan=plan)['status'], 'violation')

    def test_normal_is_not_an_always_successful_effect(self):
        normal = dict(chance='120%', type='bleed', forced=False, crit=True)
        spec = dict(on_intent='normal_resist', normal=normal, size0=True,
                    on=[['toggle']], off=[{'active': [], 'net': [-5, 1]}])
        plan = {'gates': {'check': spec}}
        self.set_gate('-18.8', 20, payload='.dotBleed 1')
        self.assertEqual(self.check_gate(plan=plan)['status'], 'normal_resist_scope_only')
        for change in ['.force_resist_type poison', '.force_resist_type bleed',
                       '.crit_doesnt_apply_to_roll true', '.dot_irresistible true']:
            self.set_gate('-18.8', 20, extra=change, payload='.dotBleed 1')
            self.assertEqual(self.check_gate(plan=plan)['status'], 'violation', change)
        self.set_gate('-18.8', 40, payload='.dotBleed 1')
        self.assertEqual(self.check_gate(plan=plan)['status'], 'violation')

    def test_normal_preserves_other_modifiers(self):
        self.set_gate('120%', -20, payload='.stun 1')
        write(self.bs, {'buffs': [driver('toggle', -20), driver('ordinary_bonus', .1)]})
        spec = dict(on_intent='normal_resist', normal=dict(chance='120%', type='stun', forced=False, crit=True),
                    drivers=['toggle'], on=[[], ['ordinary_bonus']], off=[{'active': ['toggle'], 'net': [-5, 1]}])
        plan = {'gates': {'check': spec}}
        r = self.check_gate(plan=plan)
        self.assertEqual(r['status'], 'normal_resist_scope_only')
        self.assertEqual(r['cases'][1]['base_plus_active'], number('1.3'))
        self.assertEqual(r['cases'][1]['restored_chance'], number('1.2'))
        self.set_gate('120%', -20, target='target', payload='.buff_ids name')
        spec['normal']['type'] = 'debuff'
        spec['on'] = [[]]
        self.assertEqual(self.check_gate(plan=plan)['status'], 'unresolved')

    def test_same_files_different_open_intents(self):
        self.set_gate('-1100%', 12.5, target='target', payload='.dotBleed 1')
        spec = dict(on=[{'active': ['toggle'], 'net': ['-70%', '-70%']}],
                    off=[{'active': [], 'net': [-5, '.1']}])
        plan = {'gates': {'check': spec}}
        self.assertEqual(self.cli(plan)['exit'], 2)
        spec['on_intent'] = 'guaranteed'
        self.assertEqual(self.cli(plan)['exit'], 1)
        spec.update(on_intent='normal_resist', normal=dict(chance='150%', type='bleed', forced=False, crit=True))
        result = self.cli(plan)['gates'][0]
        self.assertEqual(result['status'], 'normal_resist_scope_only')
        self.assertEqual(result['cases'][0]['threshold_range'], [number('.8'), number('1')])
        self.assertTrue(result['cases'][1]['meets_bound'])
        spec['normal']['chance'] = '140%'
        self.assertEqual(self.cli(plan)['exit'], 1)

    def test_no_single_net_certificate_for_special_or_mixed_checks(self):
        spec = dict(on_intent='guaranteed', on=[{'active': ['toggle'], 'net': [-5, 0]}],
                    off=[{'active': [], 'net': [-5, 0]}])
        plan = {'gates': {'check': spec}}
        for payload in ['.disease x', '.dotBleed 1 .dotPoison 1', '.stun 1 .heal 1',
                        '.dotBleed 1 .dot_irresistible true', '.buff_ids T .unknown 1']:
            self.set_gate('-11', 20, target='target', payload=payload)
            self.assertEqual(self.check_gate(plan=plan)['status'], 'unresolved', payload)
        self.set_gate('-11', 20, target='target', payload='.heal 1 .force_resist_type disease')
        self.assertEqual(self.check_gate(plan=plan)['status'], 'scope_only')

    def test_native_category_driver_and_pure_shuffle(self):
        self.set_gate('120%', -20, payload='.dotPoison 1')
        write(self.bs, {'buffs': [buff('gate', stat_type='poison_chance', amount=-20)]})
        spec = dict(on_intent='normal_resist', normal=dict(chance='120%', type='poison', forced=False, crit=True),
                    on=[[]], off=[{'active': ['gate'], 'net': [-5, 1]}])
        self.assertEqual(self.check_gate(plan={'gates': {'check': spec}})['status'], 'normal_resist_scope_only')
        self.set_gate(payload='.instant_shuffle 1')
        self.assertEqual(self.check_gate()['kind'], 'no_resist')

    def test_multiple_matching_modifiers_and_stack_counts(self):
        write(self.other / 'shared/buffs/compat.buffs.json', {'buffs': [driver('suppress', -2)]})
        self.assertEqual(self.check_gate(self.other)['status'], 'unresolved')
        self.assertEqual(len(self.check_gate(self.other, plan={})['inventory']), 2)
        plan = {'gates': {'check': {'on': [['toggle'], ['toggle', 'toggle', 'suppress']],
                                    'off': [[], ['toggle', 'suppress']]}}}
        self.assertEqual(self.check_gate(self.other, plan=plan)['status'], 'small_scope_only')
        plan['gates']['check']['on'].append(['toggle', 'suppress'])
        self.assertEqual(self.check_gate(self.other, plan=plan)['status'], 'violation')

    def test_shorthand_and_ambiguous_layer(self):
        write(self.bs, {'buffs': []})
        write(self.fx, self.fx.read_text() + '\neffect: .name give .target performer .buff_type effect_chance '
              '.buff_sub_type check .buff_amount 200%')
        self.assertEqual(self.check_gate()['matched'], ['@give'])
        self.assertEqual(self.check_gate()['status'], 'small_scope_only')
        write(self.other / 'effects/a.effects.darkest', 'effect: .name check .target performer')
        self.assertEqual(self.check_gate(self.other)['status'], 'unresolved')

    def test_no_evidence_no_pass(self):
        for content in ('.guard 1', '.heal 3 .skill_instant true', '.unknown 0'):
            self.set_gate(payload=content)
            self.assertEqual(self.check_gate()['status'], 'unresolved')
        write(self.fx, '')
        self.assertEqual(self.check_gate()['status'], 'unresolved')
        with self.assertRaises(ValueError):
            self.db(self.other)


class FilesAndEvents(Folder):
    def test_focused_tooltip_is_not_blocked_by_another_skill_fold(self):
        write(self.info, 'combat_skill: .id bad .effect check\n'
              'combat_skill: .id bad .level 0 .target 2\n'
              'combat_skill: .id good .level 0 .target 2 .effect check')
        write(self.fx, 'effect: .name check .target target .description_tooltip_id T')
        write(self.xml, '<root><language id="schinese"><entry id="T">甲</entry></language></root>')
        args = SimpleNamespace(root=self.root, game=self.game, compat=[], only='tooltips',
                               lang=['schinese'], skill=['good'], plan=None)
        self.assertEqual(report(args)['exit'], 0)
        args.only = 'all'
        self.assertIn('bad: common header', report(args)['notes'][0])
        args.only, args.skill = 'tooltips', ['bad']
        self.assertEqual(report(args)['exit'], 2)

    def test_interleaved_row_does_not_discard_a_valid_tail(self):
        write(self.info, 'combat_skill: .id S .level 0 .target 2 .effect first\n'
              'combat_skill: .id S .launch 123\n'
              'combat_skill: .id S .level 1 .target 2 .effect second\n'
              'combat_skill: .id S .effect last')
        db = self.db()
        self.assertEqual([s.many('effect') for s in db.skills.values()],
                         [['first', 'last'], ['second', 'last']])
        self.assertTrue(all(s.uncertain and not s.get('launch') for s in db.skills.values()))
        self.assertIn('0 common .effect references', db.notes[0])

    def test_common_rows_not_at_tail_incomplete_even_with_clean_references(self):
        level = 'combat_skill: .id S .level 0 .target 2 .effect check'
        shared = 'combat_skill: .id S .effect check check'
        extra = 'combat_skill: .id S .level 0 .effect check'
        write(self.fx, 'effect: .name check .target target .description_tooltip_id T')
        write(self.xml, '<root><language id="schinese"><entry id="T">甲</entry></language></root>')
        for order in ([shared, level, extra], [level, shared, extra], [level, extra, shared]):
            write(self.info, '\n'.join(order))
            refs = report(SimpleNamespace(root=self.root, game=self.game, compat=[], only='refs'))
            self.assertFalse(refs['unresolved_refs'])
            db = self.db()
            tip = tooltip(db, next(iter(db.skills)), 'schinese')
            if order[-1] == shared:
                self.assertEqual(refs['exit'], 0)
                self.assertEqual(tip['costs']['common']['size'], 15)
            else:
                self.assertEqual(refs['exit'], 2)
                self.assertEqual(len(refs['notes']), 1)
                self.assertIn('2 common .effect references', refs['notes'][0])
                self.assertEqual(tip['status'], 'unresolved')
                self.assertIsNone(tip['common']['estimate'])
                self.assertIsNone(tip['costs']['HeroPanel']['size'])
                self.assertIsNone(tip['costs']['Battle']['default']['size'])

    def test_repeated_field_is_not_a_second_skill_row(self):
        write(self.info, 'combat_skill: .id S .level 0 .target 2 .effect unused .effect check check\n'
              'combat_skill: .id S .level 0 .effect check')
        db = self.db()
        s = next(iter(db.skills.values()))
        self.assertEqual(s.many('effect'), ['check'] * 3)
        self.assertTrue(s.uncertain)
        self.assertIn('repeated .effect', next(db.references()))

    def test_real_files_common_rows_and_negative_cases(self):
        write(self.info, 'combat_skill: .id S .level 0 .target 2 .effect a\n'
              'combat_skill: .id S .level 1 .target 2\ncombat_skill: .id S .effect b\n'
              'mode: .id start .battle_start_effect_ids a\nmode: .id start .battle_start_effect_ids b')
        write(self.fx, 'effect: .name a .target performer .buff_ids "A A" // .buff_ids bad\n'
              'effect: .name a .target target\n .buff_ids "A A"\neffect: .name b .target performer')
        write(self.bs, {'buffs': [buff('A A', was_hit_additional_effect_ids=['b'], clear_buffs_on_rule_active=[''])]})
        for p in ['.backups/effects/x', 'effects/.old', 'features/.test/effects/x']:
            write(self.root / (p+'.effects.darkest'), 'effect: .name bad .target performer')
        db = self.db()
        self.assertEqual([s.many('effect') for s in db.skills.values()], [['a', 'b'], ['b']])
        self.assertEqual(len([r for r in db.headers if r.header == 'mode']), 2)
        self.assertNotIn('bad', db.effects)
        self.assertEqual(db.effects['a'].get('target'), 'target')
        self.assertEqual(db.effects['a'].many('buff_ids'), ['A A', 'A A'])
        self.assertEqual(list(db.references()), [])
        write(self.bs, {'buffs': [buff('A A', was_hit_additional_effect_ids=['absent'])]})
        self.assertIn('absent', next(self.db().references()))
        rows = list(parse('combat_skill: .id S .effect b\ncombat_skill: .id S .level 0 .target 2', 'test'))
        self.assertTrue(next(skill_levels(rows))[1].uncertain)

    def test_instances_hooks_cleanup_and_timers(self):
        write(self.fx, 'effect: .name refresh .target performer .buff_ids remove watch')
        write(self.bs, {'buffs': [buff('watch', was_hit_additional_effect_ids=['reveal']),
            buff('remove', clear_buffs_on_rule_active=['remove', 'watch']), buff('other')]})
        state = State(self.db())
        resolve = lambda *args: dict(source='skill', clock='till_removed')
        state.add(2, 'watch', **resolve())
        state.add(1, 'other', source='external', clock='after_turn', remaining=2)
        for _ in range(2):
            state.apply_ids('refresh', 1, resolve)
        self.assertEqual(state.ids(1), ['other', 'watch'])
        self.assertEqual([x[1] for x in state.hooks(1, 'was_hit_additional_effect_ids')], ['reveal'])
        state.advance('after_round')
        state.advance('after_turn', 2)
        state.advance('after_turn', 1)
        self.assertIn('other', state.ids(1))
        state.advance('after_turn', 1)
        self.assertEqual(state.ids(1), ['watch'])
        state.add(1, 'remove', **resolve())
        self.assertEqual(state.ids(1), [])
        self.assertEqual(state.ids(2), ['watch'])

    def test_incoming_clearer_runs_first(self):
        write(self.bs, {'buffs': [buff('A', clear_buffs_on_rule_active=['B']),
            buff('B', clear_buffs_on_rule_active=['C']), buff('C')]})
        state = State(self.db())
        for bid in 'CBACB':
            state.add(1, bid, source='s', clock='till_removed')
        self.assertEqual(state.ids(1), ['A'])


class Text(Folder):
    def test_separate_tray_warning_survives_effect_replacement(self):
        write(self.info, 'combat_skill: .id S .level 0 .target 2 .effect check check')
        write(self.fx, 'effect: .name check .target target .has_description false '
              '.description_tooltip_id whole .buff_ids grant')
        write(self.xml, '<root><language id="schinese"><entry id="whole">甲</entry>'
              '<entry id="tray">精准%+d</entry><entry id="fixed">精准+%d</entry>'
              '<entry id="effect_tooltip_dot_format">%+d</entry></language></root>')

        def inspect(key, stat='attack_rating', visible=True):
            write(self.bs, {'buffs': [buff('grant', stat_type='combat_stat_add', stat_sub_type=stat,
                  amount=.05, has_description=visible, description_tooltip_id=key)]})
            db = self.db()
            return tooltip(db, next(iter(db.skills)), 'schinese')

        bad = inspect('tray')
        self.assertEqual(bad['status'], 'unresolved')
        self.assertEqual(len(bad['warnings']), 1)
        self.assertIn('Buff tray grant (tray)', bad['warnings'][0])
        for control in (inspect('fixed'), inspect('tray', 'speed_rating'), inspect('tray', visible=False)):
            self.assertEqual(control['status'], 'xml_scope_only')
            self.assertEqual(control['costs'], bad['costs'])

    def test_xml_crlf_surrounding_document_and_mixed_entry_text(self):
        write(self.xml, '<?xml version="1.0" encoding="UTF-8"?>\r\n<!-- header -->\r\n'
              '<root>\r\n<language id="schinese">\r\n'
              '<entry id="A"><![CDATA[甲\r\n乙\n丙\r丁]]></entry>\r\n'
              '<entry id="B">\r\nX&amp;Y&#13;&#10;&#xE000;\r</entry>\r\n'
              '<entry id="C"/>\r\n</language>\r\n</root>\r\n')
        self.assertEqual(dict(localizations(self.xml)), {
            ('schinese', 'A'): '甲\r\n乙\n丙\r丁',
            ('schinese', 'B'): '\r\nX&Y\r\n\ue000\r',
            ('schinese', 'C'): '',
        })

    def test_xml_invalid_document_remains_an_error(self):
        from xml.etree.ElementTree import ParseError
        write(self.xml, '<?xml version="1.0"?>\r\n<root><entry></root>\r\n')
        with self.assertRaisesRegex(ParseError, 'text.string_table.xml'):
            list(localizations(self.xml))

    def test_byte_accounting(self):
        write(self.xml, '<root><language id="schinese"><entry id="A"><![CDATA[甲\r\n乙\n]]></entry></language></root>')
        self.assertEqual(slots(next(localizations(self.xml))[1]), 9)
        self.assertEqual(slots('{colour_start|any}中{colour_end}\u200b'), 19)
        self.assertEqual(stage('modern', 254)['retained'], 255)
        self.assertEqual(stage('modern', 255)['retained'], 255)
        self.assertEqual(stage('legacy', 128)['retained'], 128)
        self.assertTrue(stage('legacy', 128)['overflow'])
        self.assertFalse(stage('effect', 255)['overflow'])
        self.assertTrue(stage('effect', 256)['overflow'])
        self.assertIsNone(stage('buff_bar', None)['overflow'])
        self.assertTrue(stage('camp_selection', 512)['overflow'])

    def test_aggregate_and_two_final_contexts(self):
        r = pipeline(511, {'m': (64, 256)})
        self.assertFalse(r['common']['overflow'])
        self.assertTrue(r['modes']['m']['body']['overflow'])
        self.assertTrue(r['modes']['m']['name']['overflow'])
        self.assertTrue(r['HeroPanel']['overflow'])
        self.assertEqual(r['Battle']['m']['size'], 511+1+255)
        self.assertTrue(pipeline(512, {})['common']['overflow'])
        self.assertTrue(pipeline(500, {'m': (1, 20)})['Battle']['m']['overflow'])
        self.assertIsNone(pipeline(None, {})['HeroPanel']['overflow'])
        totals, _ = buckets([('a', 1), ('b', 1)]*3, 2)
        self.assertEqual(totals, {'a': 9, 'b': 5})
        with self.assertRaises(ValueError):
            buckets([('a', 1), ('b', None)])

    def test_unresolved_signed_or_padded_integer_is_not_literal_text(self):
        b = dict(stat_type='combat_stat_add', stat_sub_type='attack_rating', amount=.05)
        for fmt in ['%+d', '%03d', '%-d%%', '%1$d']:
            self.assertIsNone(format_buff('ACC ' + fmt, b))
        self.assertEqual(format_buff('ACC +%d', b), 'ACC +5')
        self.assertEqual(format_buff('20%伤害', b), '20%伤害')

    def test_entries_not_all_the_same_consumer(self):
        b = dict(stat_type='combat_stat_add', stat_sub_type='attack_rating', amount=.09)
        self.assertEqual(format_buff('%d%%', b), '9%')
        self.assertEqual(format_buff('%d%%', dict(b, amount=.1)), '10%')
        self.assertEqual(format_buff('%d', dict(b, stat_type='upgrade_discount')), '-9')
        self.assertIsNone(format_buff('%d', dict(b, stat_type='unknown')))

    def test_hidden_custom_items_duplicate_heading_and_unresolved_native(self):
        write(self.info, 'combat_skill: .id s .level 0 .target 1 .effect a a a')
        write(self.fx, 'effect: .name a .target performer .has_description false .description_tooltip_id T')
        def measure(text):
            write(self.xml, '<root><language id="schinese"><entry id="T">'+text+'</entry></language></root>')
            db = self.db()
            return tooltip(db, next(iter(db.skills)), 'schinese')
        r = measure('自身：' + 'x'*191)
        self.assertEqual(r['common']['custom_subtotal'], 600)
        self.assertTrue(r['costs']['common']['overflow'])
        self.assertTrue(r['warnings'])
        self.assertFalse(measure('自身潜行时')['warnings'])
        write(self.fx, self.fx.read_text() + ' .skill_instant true')
        self.assertFalse(measure('自身：')['warnings'])
        write(self.fx, 'effect: .name a .target target .stun 1')
        r = measure('ignored')
        self.assertIsNone(r['costs']['common']['size'])
        self.assertEqual(r['status'], 'unresolved')


if __name__ == '__main__':
    unittest.main()
