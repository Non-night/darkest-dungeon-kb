"""Focused integration tests for the read-only local syntax checker."""
from __future__ import annotations

import json
import os
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

PROJECT = Path(__file__).with_name("checker.py")


class InuiExtensionTests(unittest.TestCase):
    def test_complete_inui_success_records_only(self):
        from inui_extensions import confirmed_log
        samples = {
            "buff_icon": "All hooks installed and enabled successfully.",
            "level_up_buff": "installed: hook +0x123 rules=2 classes=1",
            "hero_aura": "installed: apply +1234",
            "custom_type_effects": "CollectEffects detour installed at +479470",
            "dd_immune": "[DIAG] immune detour hit: mask=0x7 swap=0",
            "hero_level_cap": "installed:" + " writeback=true" * 4,
        }
        for plugin, line in samples.items():
            with self.subTest(plugin=plugin):
                self.assertTrue(confirmed_log(plugin, line))
                self.assertTrue(confirmed_log(plugin, "[12:05:01.002] [INFO] " + line))
                for bad in ("[WARN] expected " + line, "not " + line, line + "\n[FAIL]", line + "\nenabled=0", line + "\n[ERROR] install failed"):
                    self.assertFalse(confirmed_log(plugin, bad), bad)
                for other, record in samples.items():
                    if other != plugin:
                        self.assertFalse(confirmed_log(plugin, record), record)
        for plugin, line in [
            ("level_up_buff", "installed: rules=1 classes=1.5"),
            ("level_up_buff", "installed: rules=0 rules=2 classes=1"),
            ("level_up_buff", "installed: example rules=2 classes=1"),
            ("hero_aura", "installed: apply +123?"),
            ("hero_aura", "installed: apply +1234 disabled=1"),
            ("level_up_buff", "installed: failed=1 rules=1 classes=1"),
            ("hero_level_cap", "installed: example" + " writeback=true" * 4),
            ("dd_immune", "[DIAG] immune detour hit:"),
            ("dd_immune", "[DIAG] immune detour hit: mask=0x7 swap="),
            ("custom_type_effects", "CollectEffects detour installed"),
            ("hero_level_cap", "installed:\n" + "writeback=true\n" * 4),
        ]:
            self.assertFalse(confirmed_log(plugin, line), line)

    def test_conflicting_or_ambiguous_status_vetoes_success(self):
        from inui_extensions import confirmed_log
        success = 'installed: apply +123'
        for state in ('disabled=0x1', 'failed=01', 'FAILURES=0x0001', 'enabled=0x00',
                      'active=00', 'error=unknown', 'success=', 'installed=off', 'writeback=false',
                      'disabled', '[INFO] failed', 'disabled=0 enabled=0', 'failed=00.1'):
            with self.subTest(state=state):
                self.assertFalse(confirmed_log('hero_aura', success + '\n' + state))
                self.assertFalse(confirmed_log('hero_aura', state + '\n' + success))
        for state in ('disabled=0x00', 'failed=00', 'errors=false', 'enabled=1 active=0X01'):
            self.assertTrue(confirmed_log('hero_aura', state + '\n' + success))
        self.assertFalse(confirmed_log('hero_aura', success+' disabled=0x1'))
        self.assertFalse(confirmed_log('level_up_buff', 'installed: failed=01 rules=2 classes=1'))

    def test_inui_mixed_native_fields_and_reference_root_isolation(self):
        from unittest.mock import patch
        from checker import Checker
        with tempfile.TemporaryDirectory() as temp:
            game = Path(temp) / 'DarkestDungeon'
            mod = game / 'mods/sample'
            hero = mod / 'heroes/a'; hero.mkdir(parents=True)
            other = game / 'mods/other/shared/buffs'; other.mkdir(parents=True)
            (other / 'test.buffs.json').write_text('{"buffs":[{"id":"missing"}]}', encoding='utf8')
            (hero / 'a.info.darkest').write_text(
                'level_up_buff: a\n'
                'battle_modifier: .ignore_hp_scale true .living_other_enemy_buffs a\n'
                'battle_modifier: .living_hero_buff_instance_ids a .ignore_hp_scale false\n'
                'battle_modifier: .living_other_enemy_buffs a .ignore_hp_scale broken\n'
                'battle_modifier: .living_other_enemy_buffs a a a a a .living_other_enemy_buffs a a a a\n'
                'level_up_buff: missing\n', encoding='utf8')
            (hero / 'wrong.info.darkest').write_text('immune: kill\nlevel_cap: 7', encoding='utf8')
            with patch('inui_extensions.detect', return_value={'hero_aura','level_up_buff','dd_immune','hero_level_cap'}):
                for refs in ([], [game], [game, other.parents[1]], [other.parents[1], game]):
                    c = Checker(mod, refs)
                    c.buff_ids.add('a')
                    errors = [(d.line, d.code) for d in c.run() if d.severity == 'error']
                    expected = [(4, 'KB-UPDATE-INFO-ARGUMENT'), (5, 'INUI-INFO-INVALID')]
                    if len(refs) < 2:expected.append((6, 'KB-REF-BUFF-NOT-FOUND'))
                    self.assertEqual(errors, expected + [(1,'INUI-INFO-PATH'),(2,'INUI-INFO-PATH')])

    def test_inui_unverified_json_is_not_a_successful_scan(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); buffs = root / 'shared/buffs'; buffs.mkdir(parents=True)
            trinkets = root / 'trinkets'; trinkets.mkdir()
            data = {'id':'probe','stat_type':'hp_dot_heal','stat_sub_type':'','amount':1,'rule_type':'always',
                    'is_false_rule':False,'rule_data':{'float':0,'string':''}, 'buff_icon':'test','immune_kill':True,
                    'arc_type_additional_effect_ids': ['exists'], 'other_typo':1}
            (buffs/'a.buffs.json').write_text(json.dumps({'buffs':[data]}), encoding='utf8')
            (trinkets/'a.entries.trinkets.json').write_text(json.dumps({'entries':[{'id':'item','arc_type_additional_effects':'exists'}]}),encoding='utf8')
            for features, n in [(set(),4),({'hero_aura','level_up_buff'},4),({'dd_immune'},3),({'custom_type_effects'},2),({'dd_immune','custom_type_effects','buff_icon'},0)]:
                with patch('inui_extensions.detect',return_value=features):
                    c = Checker(root, []); c.effect_ids.add('exists'); ds = c.run()
                    self.assertEqual([d.code for d in ds if d.severity=='error'], ['INUI-FEATURE-NOT-VERIFIED']*n)
                    self.assertFalse(any(d.code=='BUFF-UNKNOWN_FIELD' or 'other_typo' in d.message for d in ds))

    def test_sidecar_scope_and_type_names(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); buffs=root/'shared/buffs'; nested=buffs/'more'; nested.mkdir(parents=True)
            payload='{"buffs":[{"id":"side", "buff_icon":"ok"}]}'
            (nested/'a.buffs.json').write_text('/* comment */'+payload, encoding='utf8')
            (buffs/'unrelated.json').write_text(payload, encoding='utf8')
            (nested/'empty.buffs.json').write_text('{"buffs":[{"id":"b", "  _type_additional_effect_ids":[], "arc_type_additional_effects":[]}]}',encoding='utf8')
            with patch('inui_extensions.detect',return_value={'buff_icon','custom_type_effects'}):
                c=Checker(root, []); ds=c.run()
                self.assertNotIn('side',c.buff_ids)
                self.assertFalse([d for d in ds if d.file.endswith('/a.buffs.json') and d.severity=='error'])
                self.assertTrue(any(d.code=='INUI-BUFF-PATH' and d.file.endswith('unrelated.json') for d in ds))
                self.assertTrue(any(d.code=='INUI-TYPE-EFFECT-INVALID' for d in ds))
                self.assertTrue(any(d.code=='INUI-TYPE-EFFECT-EMPTY' and d.severity=='warning' for d in ds))

    def test_immune_monster_plugin_does_not_enable_a_native_layout(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); folder = root/'monsters/test'; folder.mkdir(parents=True)
            (folder/'test.info.darkest').write_text('immune: kill, .capture 1\nimmune: .control false\nmode: .id fake',encoding='utf8')
            (folder/'other.info.darkest').write_text('immune: kill',encoding='utf8')
            with patch('inui_extensions.detect', return_value={'dd_immune'}):
                c=Checker(root, []); ds=c.run()
                self.assertEqual([d.code for d in ds if d.severity == 'error'], ['INUI-INFO-PATH'])
                self.assertNotIn('fake', c.mode_ids)
                self.assertEqual(sum(d.code == 'INUI-INFO-SIDECAR' for d in ds), 2)
            with patch('inui_extensions.detect', return_value={'hero_aura'}):
                self.assertEqual(sum(d.code == 'VSIX-INFO-UNKNOWN-HEADER' and d.severity=='error' for d in Checker(root, []).run()),3)

    def test_legacy_immune_comment_is_a_plugin_directive(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            for path in ('heroes/a/a.info.darkest', 'monsters/b/b.info.darkest'):
                file=root/path; file.parent.mkdir(parents=True)
                file.write_text(' // DD_IMMUNE: kill, .capture 0\n// DD_IMMUNE: .bad true\n// ordinary comment DD_IMMUNE: none\n',encoding='utf8')
            for active, lines in [(set(),[1,2,1,2]), ({'dd_immune'},[2,2])]:
                with patch('inui_extensions.detect', return_value=active):
                    ds=Checker(root,[]).run()
                self.assertEqual([d.line for d in ds if d.severity=='error'],lines)
                self.assertFalse(any(d.code=='VSIX-INFO-INLINE-COMMENT' for d in ds))

    def test_inui_immune_and_level_cap_ignore_undocumented_fields(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            file = root / 'heroes/a/a.info.darkest'
            file.parent.mkdir(parents=True)
            file.write_text('\n'.join([
                'immune: kill, .unknown "example .capture" .control true',
                'immune: .unknown 1',
                'immune: .unknown 1 .capture maybe',
                'immune: unknown_bare_token',
                'level_cap: .unknown "example .cap" .max 7',
                'level_cap: 7 .unknown 100',
                'level_cap: .unknown 7',
                'level_cap: .unknown 7 .max invalid',
            ]), encoding='utf-8')
            with patch('inui_extensions.detect', return_value={'dd_immune', 'hero_level_cap'}):
                diagnostics = Checker(root, []).run()
            self.assertEqual([(d.line, d.code) for d in diagnostics if d.severity == 'error'],
                             [(line, 'INUI-INFO-INVALID') for line in (2, 3, 4, 7, 8)])

    def test_legacy_immune_preserves_native_context_and_inline_checks(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); file=root/'heroes/a/a.info.darkest'; file.parent.mkdir(parents=True)
            file.write_text('battle_modifier:\n// DD_IMMUNE: kill\n.ignore_hp_scale true\n'
                            '// DD_IMMUNE: control // trailing\n',encoding='utf8')
            with patch('inui_extensions.detect',return_value={'dd_immune'}):
                ds=Checker(root,[]).run()
            self.assertEqual([(d.line,d.code) for d in ds if d.severity=='error'],[(4,'VSIX-INFO-INLINE-COMMENT')])

    def test_plugin_only_buff_shape_is_checked(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); folder=root/'shared/buffs/sub'; folder.mkdir(parents=True)
            b={'id':'b','buff_icon':'example'}
            for data,expected in [({'buffs':b},'BUFF-MISSING-BUFFS'),({'buffs':[b,42]},'BUFF-ITEM-NOT-OBJECT'),
                                  ({'buffs':[{'x':b}]},'INUI-BUFF-STRUCTURE'),
                                  ({'buffs':[b,{'x':[b]}]},'INUI-BUFF-STRUCTURE'),
                                  ({'buffs':[b],'extra':b},'INUI-BUFF-STRUCTURE')]:
                (folder/'a.buffs.json').write_text(json.dumps(data),encoding='utf8')
                with patch('inui_extensions.detect',return_value={'buff_icon'}):
                    ds=Checker(root,[]).run()
                self.assertEqual([d.code for d in ds if d.severity=='error'],[expected])

    def test_nested_extension_does_not_hide_behind_a_valid_item(self):
        from checker import Checker
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); buff=root/'shared/buffs'; buff.mkdir(parents=True)
            trinkets=root/'trinkets'; trinkets.mkdir()
            item={'id':'b','stat_type':'hp_dot_heal','stat_sub_type':'','amount':1,'rule_type':'always',
                  'is_false_rule':False,'rule_data':{'float':0,'string':'','immune_kill':True},'buff_icon':'ok'}
            (buff/'a.buffs.json').write_text(json.dumps({'buffs':[item], 'buff_icon':'no'}),encoding='utf8')
            effects={'arc_type_additional_effect_ids':['effect']}
            (trinkets/'a.entries.trinkets.json').write_text(json.dumps({'entries':[{'id':'t',**effects,'x':effects}]}),encoding='utf8')
            with patch('inui_extensions.detect',return_value={'buff_icon','dd_immune','custom_type_effects'}):
                c=Checker(root,[]);c.effect_ids.add('effect');ds=c.run()
            errs=[d for d in ds if d.severity=='error']
            self.assertEqual([d.code for d in errs],['INUI-BUFF-STRUCTURE']*2+['INUI-TRINKET-STRUCTURE'])
            self.assertTrue(any('$.buffs[0].rule_data.immune_kill' in d.message for d in errs))

    def test_new_inui_features_require_positive_current_session_evidence(self):
        from inui_extensions import active_features
        with tempfile.TemporaryDirectory() as temp:
            game = Path(temp).resolve()
            exe = game / "_windows/win64/Darkest.exe"
            proxy = exe.with_name("dbghelp.dll")
            plugin_dir = game / "mods/DD Mod Lib"
            log_dir = game / "DDModLoader/log"
            plugin_dir.mkdir(parents=True); log_dir.mkdir(parents=True)
            for name, content in {
                "level_up_buff": "installed: rules=2 classes=1\n",
                "hero_aura": "installed: apply +1234\n",
            }.items():
                (plugin_dir / f"{name}.dll").touch()
                (log_dir / f"{name}.log").write_text(content, encoding="utf-8")
            session = dict(executable=str(exe), started=0,
                          modules=[str(proxy), str(plugin_dir / "level_up_buff.dll"), str(plugin_dir / "hero_aura.dll")])
            self.assertEqual(active_features(game, [session]), {"level_up_buff", "hero_aura"})
            self.assertEqual(active_features(game, [dict(session, modules=session["modules"][:-1])]), {"level_up_buff"})
            self.assertFalse(active_features(game, [dict(session, modules=session["modules"][1:])]))
            self.assertFalse(active_features(game, [dict(session, started=9_999_999_999_999)]))
            self.assertFalse(active_features(game, [dict(session, executable=str(game / "another/win64/Darkest.exe"))]))
            self.assertFalse(active_features(game, [session, session]))
            (log_dir / "level_up_buff.log").write_text("installed: rules=0 classes=1\n", encoding="utf-8")
            self.assertEqual(active_features(game, [session]), {"hero_aura"})
            (game / "DDModLoader/cfg").mkdir(parents=True)
            (game / "DDModLoader/cfg/hero_aura.cfg").write_text("enabled=0\n", encoding="utf-8")
            self.assertEqual(active_features(game, [session]), set())
            (game / "DDModLoader/cfg/hero_aura.cfg").write_text("enabled=1\ntray_icons=0\n", encoding="utf-8")
            self.assertEqual(active_features(game, [session]), {"hero_aura"})
            for level_log, aura_log in (
                ("no level_up_buff blocks found", "hero aura from info: class=probe"),
                ("installed: rules=2\nclasses=3", "installed: apply +"),
                ("installed: rules=1 classes=0", "not installed: apply +234"),
                ("installed: rules=1 classes=2\n[FAIL]", "installed: apply +0x123\nIncompatible game version"),
                ("not installed: rules=2 classes=2", "installed: apply +0x123\nenabled=0"),
            ):
                with self.subTest(level=level_log, aura=aura_log):
                    (log_dir / "level_up_buff.log").write_text(level_log, encoding="utf-8")
                    (log_dir / "hero_aura.log").write_text(aura_log, encoding="utf-8")
                    self.assertFalse(active_features(game, [session]))

    def test_new_features_check_grammar_and_buff_references(self):
        from unittest.mock import patch
        from checker import Checker
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            hero = root / "heroes/probe"; hero.mkdir(parents=True)
            f = hero / "probe.info.darkest"
            valid = [
                'level_up_buff: a',
                'level_up_buff: .id "a" "b with spaces" .level 1 .level 20 .source BSRC_TOWN_EVENT .stack true',
                'level_up_buff: .id a .source 0 .id a .source 33 .sourcedata -7 .stack false',
                'battle_modifier: .living_other_enemy_buffs ' + 'a ' * 8 + '.living_hero_buff_instance_ids "b with spaces"',
                'battle_modifier: .living_hero_buff_instance_ids a',
                'level_up_buff: .id a .unknown "b with spaces" .5 .level 2',
                'battle_modifier: .living_other_enemy_buffs a .bogus unknown_id .living_hero_buff_instance_ids a',
            ]
            invalid = ['level_up_buff: ' + v for v in (
                '', '.id', '.id ""', '.id a .id', '.unknown 3', '.id a .level 0', '.id a .level 21',
                '.level 2 .id a', '.id a .source 34', '.id a .source nope', '.id a .source combat_end',
                '.id a .source -1', '.id a .sourcedata 1.5', '.id a .stack', '.id a .stack 1', '.id a .level 2 3',
            )] + ['battle_modifier: .living_other_enemy_buffs ' + 'a ' * 9,
                  'battle_modifier: .living_hero_buff_instance_ids',
                  'battle_modifier: .living_other_enemy_buffs a .bogus a .living_hero_buff_instance_ids']
            missing = ['level_up_buff: .id missing', 'battle_modifier: .living_other_enemy_buffs missing']
            f.write_text('\n'.join(valid + invalid + missing), encoding='utf-8')
            with patch('inui_extensions.detect', return_value={'hero_aura', 'level_up_buff'}):
                c = Checker(root, [])
                c.buff_ids.update({'a', 'b with spaces'})
                self.assertEqual(len(c.inui_sources), 34)
                errors = [(d.line, d.code) for d in c.run() if d.severity == 'error']
            self.assertEqual(errors, [(i, 'INUI-INFO-INVALID') for i in range(len(valid)+1, len(valid)+len(invalid)+1)]
                             + [(len(valid)+len(invalid)+i, 'KB-REF-BUFF-NOT-FOUND') for i in (1, 2)])

    def test_hero_extensions_do_not_leak_to_other_files_or_monsters(self):
        from unittest.mock import patch
        from checker import Checker
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            hero = root / 'heroes/probe'; hero.mkdir(parents=True)
            monster = root / 'monsters/test/B'; monster.mkdir(parents=True)
            for file in ('probe.art.darkest', 'wrong.info.darkest', 'probe.override.darkest'):
                (hero / file).write_text('level_up_buff: a\nbattle_modifier: .living_other_enemy_buffs a', encoding='utf-8')
            (monster / 'test_B.info.darkest').write_text('level_up_buff: a\nbattle_modifier: .living_other_enemy_buffs a', encoding='utf-8')
            with patch('inui_extensions.detect', return_value={'hero_aura', 'level_up_buff'}):
                diagnostics = Checker(root, []).run()
            self.assertEqual(sum(d.code == 'INUI-INFO-PATH' for d in diagnostics), 6)
            self.assertEqual([d.line for d in diagnostics if d.code == 'VSIX-INFO-UNKNOWN-HEADER'], [1])
            self.assertFalse(any('monsters/' in d.file and d.line == 2 and d.severity == 'error' for d in diagnostics))

    def test_current_session_requires_matching_loaded_modules_and_success(self):
        from inui_extensions import active_features
        with tempfile.TemporaryDirectory() as temp:
            game = Path(temp).resolve()
            exe = game / "_windows/win64/Darkest.exe"
            proxy = exe.with_name("dbghelp.dll")
            plugin = game / "mods/DD Mod Lib/buff_icon.dll"
            log = game / "DDModLoader/log/buff_icon.log"
            plugin.parent.mkdir(parents=True)
            plugin.touch()
            log.parent.mkdir(parents=True)
            log.write_text("All hooks installed and enabled successfully.", encoding="utf-8")
            session = dict(executable=str(exe), started=0, modules=[str(proxy), str(plugin)])
            self.assertEqual(active_features(game, []), set())
            self.assertEqual(active_features(game, [dict(session, modules=[str(proxy)])]), set())
            self.assertEqual(active_features(game, [dict(session, started=9_999_999_999_999)]), set())
            self.assertEqual(active_features(game, [session, session]), set())
            self.assertEqual(active_features(game, [session]), {"buff_icon"})
            with log.open("a", encoding="utf-8") as stream:
                stream.write("\nIncompatible game version, hooks are not installed\n")
            self.assertEqual(active_features(game, [session]), set())

    def test_documented_comments_and_level_caps_follow_feature_gates(self):
        from unittest.mock import patch
        from checker import Checker
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            hero = root / "heroes/probe"
            hero.mkdir(parents=True)
            (hero / "probe.info.darkest").write_text("level_cap: .cap 27\n", encoding="utf-8")
            buffs = root / "shared/buffs"
            buffs.mkdir(parents=True)
            buff_file = buffs / "probe.buffs.json"
            buff_file.write_text(
                '{ /* comment */ "buffs": [{"id":"probe//literal", "buff_icon":"test"}] } // end',
                encoding="utf-8",
            )
            with patch("inui_extensions.detect", return_value=set()):
                codes = {d.code for d in Checker(root, []).run()}
                self.assertIn("BUFF-INVALID_JSON", codes)
                self.assertIn("VSIX-INFO-UNKNOWN-HEADER", codes)
            with patch("inui_extensions.detect", return_value={"buff_icon", "hero_level_cap"}):
                checker = Checker(root, [])
                codes = {d.code for d in checker.run()}
                self.assertNotIn("BUFF-INVALID_JSON", codes)
                self.assertNotIn("VSIX-INFO-UNKNOWN-HEADER", codes)
                self.assertIn("probe//literal", checker.buff_ids)
                buff_file.write_text('{ /* comment */ "buffs": [], }', encoding="utf-8")
                self.assertIn("BUFF-INVALID_JSON", {d.code for d in Checker(root, []).run()})

    def test_feature_gates_are_independent_and_keep_value_checks(self):
        from unittest.mock import patch
        from checker import Checker
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            hero = root / "heroes/probe"
            hero.mkdir(parents=True)
            (hero / "probe.info.darkest").write_text(
                "immune: .kill true\nlevel_cap: .max 7\nunknown: .field 1\n", encoding="utf-8"
            )
            buffs = root / "shared/buffs"
            buffs.mkdir(parents=True)
            (buffs / "probe.buffs.json").write_text(json.dumps({"buffs": [{
                "id": "probe", "stat_type": "hp_dot_heal", "stat_sub_type": "", "amount": 1,
                "rule_type": "always", "is_false_rule": False, "rule_data": {"float": 0},
                "buff_icon": "my_icon", "immune_kill": "true",
                "shadow_step_type_additional_effect_ids": ["missing"], "unrelated_typo": 1,
            }]}), encoding="utf-8")
            with patch("inui_extensions.detect", return_value={"buff_icon", "dd_immune", "custom_type_effects"}):
                diagnostics = Checker(root, []).run()
            self.assertEqual([d.line for d in diagnostics if d.code == "VSIX-INFO-UNKNOWN-HEADER"], [2, 3])
            self.assertEqual([d.code for d in diagnostics if "immune_kill" in d.message], ["BUFF-INVALID_VALUE_TYPE"])
            self.assertEqual([d.code for d in diagnostics if "missing'" in d.message], ["KB-REF-EFFECT-NOT-FOUND"])
            self.assertFalse(any(d.code == "BUFF-UNKNOWN_FIELD" or "unrelated_typo" in d.message for d in diagnostics))
            self.assertFalse(any("buff_icon" in d.message for d in diagnostics))
            with patch("inui_extensions.detect", return_value=set()):
                diagnostics = Checker(root, []).run()
            self.assertEqual([d.line for d in diagnostics if d.code == "VSIX-INFO-UNKNOWN-HEADER"], [1, 2, 3])
            self.assertTrue(any(d.code == "INUI-FEATURE-NOT-VERIFIED" and d.severity == "error" and "buff_icon" in d.message for d in diagnostics))


class CheckerIntegrationTests(unittest.TestCase):
    def test_inui_level_up_and_hero_aura_are_independent_gated_headers(self):
        from unittest.mock import patch
        from checker import Checker
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            hero = root / "heroes/probe"; hero.mkdir(parents=True)
            (hero / "probe.info.darkest").write_text(
                'level_up_buff: .id "probe_buff" .level 2 .source town_event .stack false\n'
                'battle_modifier: .living_hero_buff_instance_ids "probe_buff"\n', encoding="utf-8")
            buffs = root / "shared/buffs"; buffs.mkdir(parents=True)
            (buffs / "probe.buffs.json").write_text(json.dumps({"buffs": [{"id": "probe_buff", "stat_type": "combat_stat_add", "stat_sub_type": "damage_low", "amount": 1, "rule_type": "always"}]}), encoding="utf-8")
            with patch("inui_extensions.detect", return_value=set()):
                codes = {d.code for d in Checker(root, []).run()}
                self.assertIn("VSIX-INFO-UNKNOWN-HEADER", codes)
                self.assertIn("VSIX-INFO-INVALID-KEYWORD", codes)
            with patch("inui_extensions.detect", return_value={"level_up_buff", "hero_aura"}):
                diagnostics = Checker(root, []).run()
                self.assertFalse([d for d in diagnostics if d.severity == "error" and d.file.endswith('.info.darkest')])
            for plugin, bad_line in (("level_up_buff", 2), ("hero_aura", 1)):
                with patch("inui_extensions.detect", return_value={plugin}):
                    diagnostics = Checker(root, []).run()
                    self.assertEqual([d.line for d in diagnostics if d.severity == "error" and d.file.endswith('.info.darkest')], [bad_line])

    def test_project_workshop_id_is_optional_in_every_upload_mode(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-project-metadata-") as temp:
            root = Path(temp)
            for mode in ("dont_submit", "direct_upload", "copy_and_upload", "strip_and_upload"):
                for workshop_id in ("", "<PublishedFileId/>", "<PublishedFileId>123456789</PublishedFileId>"):
                    with self.subTest(mode=mode, workshop_id=workshop_id):
                        (root / "project.xml").write_text(
                            "<project><Title>Local test</Title><VersionMajor>1</VersionMajor>"
                            "<VersionMinor>0</VersionMinor><TargetBuild>28385</TargetBuild>"
                            f"<UploadMode>{mode}</UploadMode>{workshop_id}</project>",
                            encoding="utf-8",
                        )
                        code, result = self.run_checker(root)
                        self.assertEqual(code, 0)
                        self.assertEqual(result["diagnostics"], [])

    def test_project_still_reports_missing_title_and_malformed_xml(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-project-invalid-") as temp:
            root = Path(temp)
            project = root / "project.xml"
            project.write_text(
                "<project><VersionMajor>1</VersionMajor><VersionMinor>0</VersionMinor>"
                "<TargetBuild>28385</TargetBuild></project>", encoding="utf-8",
            )
            _, result = self.run_checker(root)
            self.assertEqual(len(result["diagnostics"]), 1, result["diagnostics"])
            self.assertEqual(result["diagnostics"][0]["code"], "PROJECT-FIELD-MISSING")
            self.assertIn("Title", result["diagnostics"][0]["message"])
            project.write_text("<project><Title>Broken</project>", encoding="utf-8")
            code, result = self.run_checker(root)
            self.assertEqual(code, 1)
            self.assertEqual([item["code"] for item in result["diagnostics"]], ["PROJECT-XML-MALFORMED"])

    def test_new_buff_types_and_dynamic_subtypes_are_accepted(self) -> None:
        import re
        no_subtypes = ["crit_dmg_multiply", "crit_dmg_add", "heal_crit_chance_add",
                       "heal_crit_chance_multiply", "hp_heal_amount_received"]
        dynamic = [("effect_chance", "PROBE_EFFECT"), ("disable_combat_skill", "PROBE_SKILL")]
        with tempfile.TemporaryDirectory(prefix="dd-new-buff-types-") as temp:
            root = Path(temp)
            (root / "effects").mkdir()
            lines = [
                f'effect: .name "PROBE_{index}" .target performer .chance 100% .buff_type {stat} .buff_amount 0.1'
                for index, stat in enumerate(no_subtypes)
            ]
            lines.extend(
                f'effect: .name "PROBE_DYNAMIC_{index}" .target performer .buff_type {stat} .buff_sub_type "{subtype}" .buff_amount 1'
                for index, (stat, subtype) in enumerate(dynamic)
            )
            (root / "effects" / "probe.effects.darkest").write_text("\n".join(lines)+"\n", encoding="utf-8")
            _, result = self.run_checker(root)
            self.assertEqual(result["error_count"], 0, result["diagnostics"])
            source = (PROJECT.parent / "vendor" / "BuffGrammarChecker.Core" / "BuffStatTypeRules.cs").read_text(encoding="utf-8")
            block = re.search(r"ValidStatTypes\s*=.*?\{(.*?)\};", source, re.S)
            self.assertIsNotNone(block)
            known = set(re.findall(r'"([^"]+)"', block.group(1)))
            self.assertTrue(set(no_subtypes + [stat for stat, _ in dynamic]).issubset(known))

    def test_new_buff_types_keep_subtype_and_unknown_value_diagnostics(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-new-buff-invalid-") as temp:
            root = Path(temp)
            (root / "effects").mkdir()
            (root / "effects" / "probe.effects.darkest").write_text(
                'effect: .name "BAD_HEAL" .target performer .buff_type heal_crit_chance_add .buff_sub_type "bad" .buff_amount 1\n'
                'effect: .name "MISSING_EFFECT" .target performer .buff_type effect_chance .buff_amount 1\n'
                'effect: .name "EMPTY_SKILL" .target performer .buff_type disable_combat_skill .buff_sub_type "" .buff_amount 1\n'
                'effect: .name "TYPO" .target performer .buff_type heal_crit_chance_typo .buff_amount 1\n'
                'effect: .name "TYPO_STEAL" .target performer .steal_buff_stat_type heal_crit_chance_typo\n',
                encoding="utf-8",
            )
            _, result = self.run_checker(root)
            codes = {issue["code"] for issue in result["diagnostics"]}
            self.assertIn("VSIX-EFFECT-BUFF-SUBTYPE-UNEXPECTED", codes)
            self.assertIn("VSIX-EFFECT-BUFF-SUBTYPE-REQUIRED", codes)
            invalid = [issue for issue in result["diagnostics"] if issue["code"] == "VSIX-EFFECT-INVALID-VALUE"]
            self.assertTrue(any("heal_crit_chance_typo" in issue["message"] for issue in invalid))
            self.assertTrue(any(".steal_buff_stat_type" in issue["message"] and "heal_crit_chance_typo" in issue["message"] for issue in invalid))

    def test_compiled_checker_accepts_new_buff_json_types(self) -> None:
        import shutil
        runtime = shutil.which("dotnet")
        assembly = PROJECT.parent / "bin" / "Debug" / "net8.0" / "LocalModSyntaxChecker.dll"
        if runtime is None or not assembly.is_file():
            self.skipTest("需要已构建的 .NET 检查器及 dotnet 运行时")
        with tempfile.TemporaryDirectory(prefix="dd-new-buff-json-") as temp:
            root = Path(temp)
            (root / "shared" / "buffs").mkdir(parents=True)
            definitions = [
                ("crit_dmg_multiply", ""), ("crit_dmg_add", ""),
                ("heal_crit_chance_add", ""), ("heal_crit_chance_multiply", ""),
                ("hp_heal_amount_received", ""), ("effect_chance", "PROBE_EFFECT"),
                ("disable_combat_skill", "PROBE_SKILL")
            ]
            buffs = [
                {"id": f"PROBE_{index}", "stat_type": stat, "stat_sub_type": subtype,
                 "amount": 0.1, "rule_type": "always", "is_false_rule": False,
                 "remove_if_not_active": False, "rule_data": {"float": 0, "string": ""}}
                for index, (stat, subtype) in enumerate(definitions)
            ]
            target = root / "shared" / "buffs" / "probe.buffs.json"
            target.write_text(json.dumps({"buffs": buffs}), encoding="utf-8")
            (root / "effects").mkdir()
            effect_lines = [
                f'effect: .name "PROBE_EFFECT_{index}" .target performer .buff_type {stat} .buff_amount 0.1'
                + (f' .buff_sub_type "{subtype}"' if subtype else "")
                for index, (stat, subtype) in enumerate(definitions)
            ]
            (root / "effects" / "probe.effects.darkest").write_text("\n".join(effect_lines)+"\n", encoding="utf-8")
            result = subprocess.run([runtime, str(assembly), "--root", str(root), "--json"],
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            for buff in buffs:
                buff["stat_sub_type"] = "unexpected" if buff["stat_type"] not in {"effect_chance", "disable_combat_skill"} else ""
            target.write_text(json.dumps({"buffs": buffs}), encoding="utf-8")
            result = subprocess.run([runtime, str(assembly), "--root", str(root), "--json"],
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("UNEXPECTED_STAT_SUB_TYPE", result.stdout)
            self.assertIn("MISSING_STAT_SUB_TYPE_VALUE", result.stdout)
            self.assertNotIn("UNKNOWN_STAT_TYPE", result.stdout)

    def run_checker(self, root: Path, *extra: str) -> tuple[int, dict]:
        args = [sys.executable, str(PROJECT), "--root", str(root), "--json", *extra]
        game = Path(os.environ.get("DD_GAME_ROOT", str(Path(__file__).resolve().parents[2] / "DarkestDungeon")))
        if game.is_dir() and "--reference-root" not in args:
            args[4:4] = ["--reference-root", str(game)]
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(result.returncode, 1 if json.loads(result.stdout)["error_count"] else 0, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def make_mod(self, root: Path) -> None:
        (root / "localization").mkdir(parents=True)
        (root / "heroes" / "hero").mkdir(parents=True)
        (root / "effects").mkdir()
        (root / "colours").mkdir()
        (root / "shared" / "buffs").mkdir(parents=True)
        (root / "localization" / "project_paths.txt").write_text("..", encoding="utf-8")
        (root / "colours" / "base.colours.darkest").write_text('colour: .id "TEST_COLOUR" .rgba 255 255 255 255\n', encoding="utf-8")
        long_id = "a" * 16 + " " + "b" * 15
        (root / "localization" / "local.string_table.xml").write_text(
            """<strings>
  <language id="english"><entry id="amount">{?count}%d {colour_start|TEST_COLOUR}cats{colour_end}</entry></language>
  <language id="schinese"><entry id="amount">{?count}%s {colour_start|MISSING_COLOUR}只猫{colour_end}</entry></language>
</strings>""",
            encoding="utf-8",
        )
        (root / "heroes" / "hero" / "hero.info.darkest").write_text(
            f"""mode: .id "stance"
mode: .id "stance" "extra"
combat_skill: .id "hit" .level 0 .valid_modes "stance" .condensed_tooltip_effects true .effect "EF_OK" "EF_MISSING" .stance_effects "EF_MISSING" .ghost_effects "MISSING" .stance_effects "EF_OK" "EF_OK" "EF_OK" "EF_OK" "EF_OK" "EF_OK" "EF_OK" .damage_heal_base_class_ids A B C D E .unknown_field true .force_selection true
mode: .id "probe" .battle_start_effect_ids "EF_OK" .unknown_field true .release_effects "EF_OK"
spawn: .effects "{long_id}"
""",
            encoding="utf-8",
        )
        (root / "effects" / "test.effects.darkest").write_text(
            'effect: .name "EF_OK" .target performer .buff_ids BUFF_X BUFF_Y\n' +
            f'effect: .name "{long_id}" .target performer\n' +
            'effect: .name "EXTENSION" .not_a_real_keyword true .target performer\n' +
            'effect: .name "BAD_SPELLING" .target performer .set_monster_class_clear_initiative true\n' +
            'effect: .name "DOT" .dotBleed 1 .dotPoison 1\n' +
            'effect: .name "SET" .target performer .set_mode "stance"\n',
            encoding="utf-8",
        )
        (root / "shared" / "buffs" / "broken.buffs.json").write_text("{", encoding="utf-8")
        (root / "shared" / "buffs" / "refs.buffs.json").write_text(
            '{"buffs":[{"id":"BUFF_X","attack_additional_effect_ids":["BUFF_EFFECT_MISSING"]},{"id":"BUFF_Y","attack_additional_effect_ids":[]}]}', encoding="utf-8"
        )
        (root / "heroes" / "hero" / "bom.info.darkest").write_bytes(
            bytes([0xEF, 0xBB, 0xBF]) + 'mode: .id "bom"\n'.encode("utf-8")
        )

    def test_reports_localization_mode_effect_buff_and_encoding_findings(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-syntax-test-") as temp:
            root = Path(temp)
            self.make_mod(root)
            _, result = self.run_checker(root)
            codes = [item["code"] for item in result["diagnostics"]]
            self.assertIn("LOC-PLACEHOLDER-MISMATCH", codes)
            self.assertIn("LOC-COLOR-NOT-FOUND", codes)
            self.assertIn("KB-REF-MODE-NOT-FOUND", codes)
            self.assertIn("KB-REF-EFFECT-NOT-FOUND", codes)
            self.assertTrue(any(item["code"] == "KB-REF-EFFECT-NOT-FOUND" and "EF_MISSING" in item["message"] and "当前用户" in item["source"] for item in result["diagnostics"]))
            self.assertIn("BUFF-INVALID_JSON", codes)
            self.assertIn("BUFF-MISSING-REQUIRED-FIELD", codes)  # linked Buff core validates valid-JSON semantics too
            self.assertIn("KB-SPAWN-EFFECT-ID-LENGTH-CONSERVATIVE", codes)
            self.assertIn("KB-SPAWN-EFFECT-ID-LENGTH-CONSERVATIVE", codes)
            self.assertEqual(codes.count("VSIX-EFFECT-INVALID-KEYWORD"), 1)
            self.assertEqual(codes.count("VSIX-INFO-INVALID-KEYWORD"), 1)
            self.assertFalse(any("not_a_real_keyword" in item["message"] or "unknown_field" in item["message"]
                                 for item in result["diagnostics"]))
            self.assertIn("VSIX-INFO-SINGLE-ARG-COUNT", codes)
            self.assertNotIn("KB-REF-BUFF-NOT-FOUND", codes)
            self.assertFalse(any(item["code"] == "KB-REF-MODE-NOT-FOUND" and "stance" in item["message"] for item in result["diagnostics"]))
            self.assertIn("KB-ENC-UTF8-BOM", codes)
            # This static boolean field ends with _effects but is not a mode-specific Effect list.
            self.assertFalse(any(item["code"] == "KB-REF-MODE-NOT-FOUND" and "condensed_tooltip" in item["message"] for item in result["diagnostics"]))

    def test_named_buff_hooks_and_clear_references(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "shared/buffs").mkdir(parents=True)
            (root / "effects").mkdir()
            (root / "effects/x.effects.darkest").write_text('effect: .name "exists" .target performer', encoding="utf-8")
            buff = dict(id="A", stat_type="attack_rating", stat_sub_type="", amount=1,
                        rule_type="always", is_false_rule=False, rule_data={"float": 0, "string": ""},
                        attack_additional_effect_ids=[], was_hit_additional_effect_ids=["exists", "missing"],
                        clear_buffs_on_rule_active=["", "A", "external"])
            (root / "shared/buffs/t.buffs.json").write_text(json.dumps({"buffs": [buff]}), encoding="utf-8")
            _, result = self.run_checker(root)
            for code, word in [("KB-REF-EFFECT-NOT-FOUND", "missing"), ("KB-CLEAR-ID-UNRESOLVED", "external")]:
                messages = [d["message"] for d in result["diagnostics"] if d["code"] == code]
                self.assertEqual(len(messages), 1, messages)
                self.assertIn(word, messages[0])

    def test_localization_literal_percent_and_format_arguments(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-syntax-percent-") as temp:
            root = Path(temp)
            localization = root / "localization"
            localization.mkdir()
            (localization / "project_paths.txt").write_text("..", encoding="utf-8")
            (localization / "percent.string_table.xml").write_text(
                """<strings>
  <language id="english">
    <entry id="buff_tooltip_MGP_Camp_RespText">On attack: 50% chance to gain 50 Charge</entry>
    <entry id="mixed">50% chance to gain %d%% Charge</entry>
    <entry id="formatted">{?amount}% 6.2f and %c</entry>
  </language>
  <language id="schinese">
    <entry id="buff_tooltip_MGP_Camp_RespText">攻击命中：阳光+50(50%概率)</entry>
    <entry id="mixed">50%概率获得%s%%阳光</entry>
    <entry id="formatted">{?amount}% 6.2f</entry>
  </language>
</strings>""",
                encoding="utf-8",
            )
            _, result = self.run_checker(root)
            warnings = [item["message"] for item in result["diagnostics"]
                        if item["code"] == "LOC-PLACEHOLDER-MISMATCH"]
            self.assertEqual(len(warnings), 2, warnings)
            self.assertTrue(any("mixed" in message for message in warnings))
            self.assertTrue(any("formatted" in message for message in warnings))

            import shutil
            runtime = shutil.which("dotnet")
            assembly = PROJECT.parent / "bin" / "Debug" / "net8.0" / "LocalModSyntaxChecker.dll"
            if runtime and assembly.is_file():
                compiled = subprocess.run([runtime, str(assembly), "--root", str(root), "--json"],
                                          capture_output=True, text=True, encoding="utf-8", check=True)
                warnings = [item["Message"] for item in json.loads(compiled.stdout)["Diagnostics"]
                            if item["Code"] == "LOC-PLACEHOLDER-MISMATCH"]
                self.assertEqual(len(warnings), 2, warnings)
                self.assertTrue(any("mixed" in message for message in warnings))
                self.assertTrue(any("formatted" in message for message in warnings))

    def test_strict_references_promote_unresolved_ids(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-syntax-strict-") as temp:
            root = Path(temp)
            self.make_mod(root)
            _, result = self.run_checker(root, "--strict-references")
            unresolved = [item for item in result["diagnostics"] if item["code"] in {"KB-REF-MODE-NOT-FOUND", "KB-REF-EFFECT-NOT-FOUND"}]
            self.assertTrue(unresolved)
            self.assertTrue(all(item["severity"] == "error" for item in unresolved))

    def test_reference_root_closes_mode_and_effect_ids(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-syntax-refs-") as temp:
            root = Path(temp) / "mod"
            refs = Path(temp) / "refs"
            root.mkdir()
            refs.mkdir()
            self.make_mod(root)
            ref_dlc=refs / "dlc" / "999999_test" / "features" / "sample"
            (ref_dlc / "heroes" / "external").mkdir(parents=True)
            (ref_dlc / "heroes" / "external" / "external.info.darkest").write_text('mode: .id "ghost"\n', encoding="utf-8")
            long_id = "a" * 16 + " " + "b" * 15
            (ref_dlc / "effects").mkdir()
            (ref_dlc / "effects" / "external.effects.darkest").write_text(
                'effect: .name "MISSING" .target performer\n'
                'effect: .name "EF_MISSING" .target performer\n'
                'effect: .name "BUFF_EFFECT_MISSING" .target performer\n'
                f'effect: .name "{long_id}" .target performer\n'
                , encoding="utf-8"
            )
            _, result = self.run_checker(root, "--strict-references", "--reference-root", str(refs))
            unresolved = [item for item in result["diagnostics"] if item["code"] in {"KB-REF-MODE-NOT-FOUND", "KB-REF-EFFECT-NOT-FOUND"}]
            self.assertFalse(unresolved, [item["message"] for item in unresolved])

    def test_xml_reader_honors_declared_encoding_and_requires_english(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-loc-xml-encoding-") as temp:
            root = Path(temp)
            loc = root / "localization"
            loc.mkdir(parents=True)
            xml = '<?xml version="1.0" encoding="utf-16"?><strings><language id="schinese" /></strings>'
            (loc / "table.string_table.xml").write_bytes(xml.encode("utf-16"))
            _, result = self.run_checker(root)
            codes = [item["code"] for item in result["diagnostics"]]
            self.assertIn("LOC-ENGLISH-BASELINE-MISSING", codes)
            self.assertNotIn("LOC-XML-MALFORMED", codes)


    def test_trinket_and_monster_layout_checks(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-layout-") as temp:
            root = Path(temp) / "Mod"
            (root / "trinkets").mkdir(parents=True)
            bad_monster = root / "monsters" / "brigand" / "brigand_AA"
            bad_monster.mkdir(parents=True)
            (bad_monster / "brigand_AA.info.darkest").write_text("enemy_type: .id bad\n", encoding="utf-8")
            nested_monster = root / "monsters" / "cultist" / "cultist_A" / "nested"
            nested_monster.mkdir(parents=True)
            (nested_monster / "cultist_A.info.darkest").write_text("enemy_type: .id bad\n", encoding="utf-8")
            (root / "trinkets" / "mod.entries.trinkets.json").write_text(
                '{"entries":[{"id":"t","buffs":["MISSING_BUFF"],"rarity":"missing_rarity","visual_rarity":"missing_rarity"}]}',
                encoding="utf-8",
            )
            (root / "trinkets" / "mod.rarities.trinkets.json").write_text('{"rarities":[]}', encoding="utf-8")
            _, result = self.run_checker(root)
            codes = {item["code"] for item in result["diagnostics"]}
            self.assertIn("KB-MONSTER-SUBCLASS-NAME", codes)
            self.assertIn("KB-MONSTER-EXTRA-DIRECTORY", codes)
            self.assertIn("KB-REF-BUFF-NOT-FOUND", codes)
            self.assertIn("KB-REF-RARITY-NOT-FOUND", codes)
            self.assertIn("TRINKET-VISUAL-RARITY-SAME", codes)


    def test_vsix_effect_diagnostic_families_are_retained(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-parity-") as temp:
            root = Path(temp)
            effects = root / "effects"
            effects.mkdir(parents=True)
            lines = [
                'bad: .name "bad"',
                'plain_text_without_effect',
                'effect: .name "E" .cure 1 .cure_burn 1 .heal 1 .healstress 1 .dotBleed 1 .dotPoison 1',
                'effect: .name "E2" .target performer .spawn_target_actor_base_class_id base',
                'effect: .name "E3" .skill_instant true .target target',
                'effect: .name "E4" .use_item_id item',
                'effect: .name "E5" .buff_type combat_stat_add .buff_amount 1',
                'effect: .name "E6" .guard 1 .on_hit true .chance 0.5',
                'effect: .name "E7" .daze 1 .affliction_blockable_chance 1',
                'effect: .name "E8" .item true .cure "1" .cure_disease 1 .buff_source_type custom_source',
                'effect: .name "E9" .buff_duration_type none .steal_buff_source_type custom_source .steal_buff_stat_type unknown',
                'effect: .name "E10" .target performer .gain_trinket 1',
                'effect: .name "E11" .target performer .steal_buff_source_type bsrc_skill',
                'effect: .name "' + 'n'*65 + '" .target performer',
                'effect: .name "E12" .buff_ids ' + ' '.join('B'+str(i) for i in range(9)),
            ]
            (effects / "parity.effects.darkest").write_text("\n".join(lines) + "\n", encoding="utf-8")
            _, result = self.run_checker(root)
            codes = {item["code"] for item in result["diagnostics"]}
            expected = {
                "VSIX-EFFECT-INVALID-HEADER", "VSIX-EFFECT-OUTSIDE-BLOCK", "VSIX-EFFECT-CURE-CONFLICT",
                "VSIX-EFFECT-HEAL-ORDER", "VSIX-EFFECT-CURE-DISEASE-ORDER", "VSIX-EFFECT-DOT-CONFLICT", "VSIX-EFFECT-SPAWN-TARGET-ORDER",
                "VSIX-EFFECT-UNSAFE-TARGET", "VSIX-EFFECT-USE-ITEM-TYPE-REQUIRED",
                "VSIX-EFFECT-BUFF-SUBTYPE-REQUIRED", "VSIX-EFFECT-GUARD-CHANCE",
                "VSIX-EFFECT-DAZE-SUGGESTION", "VSIX-EFFECT-AFFLICTION-CHANCE",
                "VSIX-EFFECT-INVALID-VALUE", "VSIX-EFFECT-QUOTED-NUMERIC-BOOL",
                "VSIX-EFFECT-CUSTOM-SOURCE", "VSIX-EFFECT-DURATION-NONE",
                "VSIX-EFFECT-STEAL-SOURCE-RISK", "VSIX-EFFECT-STEAL-STAT-RISK",
                "VSIX-EFFECT-TRINKET-TARGET", "VSIX-EFFECT-NAME-TOO-LONG", "VSIX-EFFECT-TOO-MANY-LIST-ARGS",
            }
            self.assertTrue(expected.issubset(codes), sorted(expected-codes))

    def test_dot_conflict_matches_vsix_same_line_scope(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-dot-scope-") as temp:
            root = Path(temp); effects = root / "effects"; effects.mkdir(parents=True)
            (effects / "scope.effects.darkest").write_text(
                'effect: .name "E" .dotBleed 1\n.dotPoison 1\n', encoding="utf-8"
            )
            _, result = self.run_checker(root)
            self.assertNotIn("VSIX-EFFECT-DOT-CONFLICT", {x["code"] for x in result["diagnostics"]})

    def test_vsix_info_diagnostic_families_are_retained(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-info-parity-") as temp:
            root = Path(temp)
            (root / "heroes" / "x").mkdir(parents=True)
            info = root / "heroes" / "x" / "x.info.darkest"
            info.write_text(
                """display_modifier: .disabled_popup_text_types actor_dot_complete actor_dot_complete // inline
skill: .id "x" .type bad
skill_reaction: .was_killed_effects "E"
""",
                encoding="utf-8",
            )
            _, result = self.run_checker(root)
            codes = {item["code"] for item in result["diagnostics"]}
            expected = {"VSIX-INFO-DUPLICATE-ARG", "VSIX-INFO-WAS-KILLED-EFFECTS", "VSIX-INFO-INLINE-COMMENT", "VSIX-INFO-CUSTOM-SKILL-TYPE"}
            self.assertTrue(expected.issubset(codes), sorted(expected-codes))


    def test_vsix_info_parameter_rules_and_cross_line_scope(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-info-rules-") as temp:
            root=Path(temp)
            (root / "heroes" / "x").mkdir(parents=True)
            (root / "heroes" / "x" / "x.info.darkest").write_text(
                'display_modifier: .disabled_popup_text_types actor_dot_complete actor_dot_complete unknown\n'
                'spawn: .effects A B C\nD\n'
                'mode: .id "' + ('x'*65) + '"\n'
                'display_modifier: .unknown_effects "E"\n', encoding="utf-8")
            _, result=self.run_checker(root)
            codes={x["code"] for x in result["diagnostics"]}
            expected={"VSIX-INFO-DUPLICATE-ARG","VSIX-INFO-INVALID-VALUE","VSIX-INFO-SPAWN-EFFECTS-LONG","VSIX-INFO-STRING-TOO-LONG","VSIX-INFO-DYNAMIC-EFFECT-CONTEXT"}
            self.assertTrue(expected.issubset(codes), sorted(expected-codes))

    def test_vsix_ignores_keywords_inside_quoted_effect_values(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-quoted-keyword-") as temp:
            root=Path(temp); (root/"effects").mkdir()
            (root/"effects"/"quoted.effects.darkest").write_text(
                'effect: .name "contains .not_a_keyword" .target performer\n', encoding="utf-8")
            _, result=self.run_checker(root)
            self.assertNotIn("VSIX-EFFECT-INVALID-KEYWORD", {x["code"] for x in result["diagnostics"]})


    def test_vsix_mode_name_warning_boundary_matches_plugin(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-mode-limit-") as temp:
            root=Path(temp)
            long_mode="m"*33
            (root/"heroes"/"x").mkdir(parents=True)
            (root/"heroes"/"x"/"x.info.darkest").write_text(f'skill: .id "x" .valid_modes "{long_mode}"\n',encoding="utf-8")
            _,result=self.run_checker(root)
            codes={item["code"] for item in result["diagnostics"]}
            self.assertIn("VSIX-INFO-STRING-LONG",codes)
            self.assertNotIn("VSIX-INFO-STRING-TOO-LONG",codes)


    def test_vsix_info_special_multi_value_rules(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-vsix-info-special-") as temp:
            root=Path(temp)
            (root/"heroes"/"x").mkdir(parents=True)
            (root/"heroes"/"x"/"x.info.darkest").write_text(
                'display_modifier: .disabled_popup_text_types actor_dot_complete actor_dot_complete bad\n'
                'battle_modifier: .disabled_act_out_combat_start_turn_types nothing nothing bad\n'
                'combat_skill: .damage_heal_base_class_ids A B C D E\n', encoding="utf-8")
            _,result=self.run_checker(root)
            codes={x["code"] for x in result["diagnostics"]}
            expected={"VSIX-INFO-DUPLICATE-ARG","VSIX-INFO-INVALID-VALUE","VSIX-INFO-TOO-MANY-ARGS"}
            self.assertTrue(expected.issubset(codes), sorted(expected-codes))
            self.assertTrue(any(x["code"]=="VSIX-INFO-TOO-MANY-ARGS" and x["severity"]=="warning" for x in result["diagnostics"]))


    def test_mode_effect_requires_same_line_valid_modes(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-mode-effect-valid-") as temp:
            root=Path(temp)
            (root/"heroes"/"x").mkdir(parents=True)
            (root/"heroes"/"x"/"x.info.darkest").write_text(
                'mode: .id "stance"\n'
                'combat_skill: .id "bad" .stance_effects "E"\n'
                'combat_skill: .id "good" .valid_modes "stance" .stance_effects "E"\n', encoding="utf-8")
            _,result=self.run_checker(root)
            issues=[x for x in result["diagnostics"] if x["code"]=="KB-INFO-MODE-EFFECT-NOT-VALID"]
            self.assertEqual(len(issues),1)
            self.assertIn('"bad"', (root/"heroes"/"x"/"x.info.darkest").read_text(encoding="utf-8"))


    def test_empty_effect_reference_resolves_against_game_root(self) -> None:
        # Keep the offline case deterministic. DD_GAME_ROOT can additionally exercise a real base Effect.
        import re
        with tempfile.TemporaryDirectory(prefix="dd-game-ref-") as temp:
            root=Path(temp)/"mod"
            (root/"effects").mkdir(parents=True)
            (root/"heroes"/"ref").mkdir(parents=True)
            hero=root/"heroes"/"ref"/"ref.info.darkest"
            game=Path(temp)/"DarkestDungeon"
            (game/"effects").mkdir(parents=True)
            (game/"effects"/"base.effects.darkest").write_text(
                'effect: .name "REF_FIXTURE" .target performer\n', encoding="utf-8")
            samples=[(game,"REF_FIXTURE")]
            if os.environ.get("DD_GAME_ROOT"):
                installed=Path(os.environ["DD_GAME_ROOT"])
                files=sorted((installed/"effects").glob("*.effects.darkest"))
                self.assertTrue(files, "DD_GAME_ROOT 下未找到原版 effects 文件")
                match=re.search(r'\.name\s+"([^"]+)"',files[0].read_text(encoding="utf-8-sig"))
                self.assertIsNotNone(match)
                samples.append((installed,match.group(1)))
            for game,effect in samples:
                hero.write_text(f'combat_skill: .id "s" .effect "{effect}" "REFERENCE_NOT_DEFINED"\n', encoding="utf-8")
                _,result=self.run_checker(root,"--reference-root",str(game))
                misses=[x["message"] for x in result["diagnostics"] if x["code"]=="KB-REF-EFFECT-NOT-FOUND"]
                self.assertEqual(len(misses),1,misses)
                self.assertIn("REFERENCE_NOT_DEFINED",misses[0])

    def test_unloadable_known_file_reports_info_and_skips_content_checks(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-unloadable-path-") as temp:
            root=Path(temp)
            (root/"other").mkdir()
            (root/"other"/"bad.effects.darkest").write_text('bad: .not_a_keyword\n',encoding="utf-8")
            (root/"other"/"bad.entries.trinkets.json").write_text('{"bad": true}',encoding="utf-8")
            _,result=self.run_checker(root)
            diagnostics=result["diagnostics"]
            infos=[x for x in diagnostics if x["code"]=="KB-FILE-UNREADABLE-PATH"]
            self.assertEqual(len(infos),2)
            self.assertNotIn("VSIX-EFFECT-INVALID-KEYWORD",{x["code"] for x in diagnostics})
            self.assertNotIn("TRINKET-MISSING-ENTRIES",{x["code"] for x in diagnostics})


    def test_original_dlcs_use_their_real_wrapped_function_paths(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-dlc-layout-") as temp:
            root=Path(temp)
            dlc=root/"dlc"/"580100_crimson_court"/"features"/"crimson_court"/"modes"/"bloodmoon"
            monster=dlc/"monsters"/"brigand_sapper"/"brigand_sapper_D"
            monster.mkdir(parents=True)
            (monster/"brigand_sapper_D.info.darkest").write_text('enemy_type: .id "brigand"\n',encoding="utf-8")
            (dlc/"effects").mkdir(parents=True)
            (dlc/"effects"/"mode.effects.darkest").write_text('effect: .name "DLCEffect" .target performer\n',encoding="utf-8")
            (dlc/"trinkets").mkdir()
            (dlc/"trinkets"/"mod.entries.trinkets.json").write_text('{"entries":[]}',encoding="utf-8")
            _,result=self.run_checker(root)
            codes=[x["code"] for x in result["diagnostics"]]
            self.assertNotIn("KB-FILE-UNREADABLE-PATH",codes)
            self.assertNotIn("KB-MONSTER-SUBCLASS-NAME",codes)

    def test_monster_filenames_preserve_matching_case(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-monster-case-") as temp:
            root = Path(temp)
            layouts = (root, root / "DLC" / "TestDlc" / "Features" / "TestFeature" / "Modes" / "TestMode")
            for layout in layouts:
                for base in ("Example_Hook_Summon", "Example_Reel_Summon", "lowercase"):
                    subclass = base + "_A"
                    folder = layout / "monsters" / base / subclass
                    folder.mkdir(parents=True)
                    for suffix in (".info.darkest", ".art.darkest"):
                        (folder / (subclass + suffix)).write_text('', encoding="utf-8")
            _, result = self.run_checker(root)
            codes = {diagnostic["code"] for diagnostic in result["diagnostics"]}
            self.assertNotIn("KB-MONSTER-FILENAME-MISMATCH", codes)
            self.assertNotIn("KB-MONSTER-SUBCLASS-NAME", codes)
            self.assertNotIn("KB-FILE-UNREADABLE-PATH", codes)

    def test_monster_filenames_reject_case_mismatch(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-monster-case-mismatch-") as temp:
            root = Path(temp)
            for base, filename_base in (("MixedCase", "mixedcase"), ("lowercase", "LOWERCASE")):
                subclass = base + "_A"
                folder = root / "monsters" / base / subclass
                folder.mkdir(parents=True)
                for suffix in (".info.darkest", ".art.darkest"):
                    (folder / (filename_base + "_A" + suffix)).write_text('', encoding="utf-8")
            _, result = self.run_checker(root)
            mismatches = [diagnostic for diagnostic in result["diagnostics"] if diagnostic["code"] == "KB-MONSTER-FILENAME-MISMATCH"]
            self.assertEqual(len(mismatches), 4)
            self.assertTrue(all("包括大小写" in diagnostic["message"] for diagnostic in mismatches))

    def test_monster_base_and_complete_subclass_name_lengths(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-monster-name-length-") as temp:
            root=Path(temp)
            base="b"*31
            subclass=base+"_A"
            folder=root/"monsters"/base/subclass
            folder.mkdir(parents=True)
            (folder/f"{subclass}.info.darkest").write_text('enemy_type: .id "test"\n',encoding="utf-8")
            _,result=self.run_checker(root)
            codes={x["code"] for x in result["diagnostics"]}
            self.assertIn("KB-MONSTER-BASE-NAME-TOO-LONG",codes)
            self.assertIn("KB-MONSTER-SUBCLASS-NAME-TOO-LONG",codes)


    def test_dlc_effects_are_scanned_with_or_without_feature_and_mode_wrappers(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-dlc-wrappers-") as temp:
            root = Path(temp)
            direct = root / "dlc" / "crimson_court" / "effects"
            featured = root / "dlc" / "crimson_court" / "features" / "crimson_court" / "effects"
            mode_only = root / "modes" / "bloodmoon" / "effects"
            for directory in (direct, featured, mode_only):
                directory.mkdir(parents=True)
                (directory / f"{directory.parent.name}.effects.darkest").write_text(
                    'effect: .name "WRAPPER_OK" .target performer\n', encoding="utf-8"
                )
            _, result = self.run_checker(root)
            self.assertNotIn("KB-FILE-UNREADABLE-PATH", {d["code"] for d in result["diagnostics"]})

    def test_default_game_index_excludes_local_mods_but_explicit_reference_can_include_one(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-game-root-mods-") as temp:
            game = Path(temp) / "DarkestDungeon"
            root = Path(temp) / "target-mod"
            self.make_mod(root)
            (root / "heroes" / "hero" / "hero.info.darkest").write_text(
                'combat_skill: .id "hit" .level 0 .effect "ONLY_IN_OTHER_MOD"\n', encoding="utf-8"
            )
            other_mod = game / "mods" / "other" 
            effects = other_mod / "effects"
            effects.mkdir(parents=True)
            (game / "effects").mkdir(parents=True)
            (game / "effects" / "base.effects.darkest").write_text(
                'effect: .name "BASE_GAME_EFFECT" .target performer\n', encoding="utf-8"
            )
            (effects / "other.effects.darkest").write_text(
                'effect: .name "ONLY_IN_OTHER_MOD" .target performer\n', encoding="utf-8"
            )
            import sys
            sys.path.insert(0, str(PROJECT.parent))
            try:
                from checker import Checker
            finally:
                sys.path.pop(0)
            checker = Checker(root, [], default_game=game)
            checker.index()
            self.assertNotIn("ONLY_IN_OTHER_MOD", checker.effect_ids)
            self.assertIn("BASE_GAME_EFFECT", checker.effect_ids)

            checker = Checker(root, [other_mod], default_game=game)
            checker.index()
            self.assertIn("ONLY_IN_OTHER_MOD", checker.effect_ids)

    def test_original_dlc_path_wrappers_and_monster_id_length_limits(self) -> None:
        with tempfile.TemporaryDirectory(prefix="dd-dlc-layout-limits-") as temp:
            root=Path(temp)
            dlc=root/"dlc"/"580100_crimson_court"/"features"/"crimson_court"/"modes"/"bloodmoon"
            base="b"*31
            subclass=base+"_A"
            monster=dlc/"monsters"/base/subclass
            monster.mkdir(parents=True)
            (monster/f"{subclass}.info.darkest").write_text('enemy_type: .id "test"\n',encoding="utf-8")
            (dlc/"effects").mkdir(parents=True)
            (dlc/"effects"/"mode.effects.darkest").write_text('effect: .name "DLC_E" .target performer\n',encoding="utf-8")
            (dlc/"trinkets").mkdir()
            (dlc/"trinkets"/"mod.entries.trinkets.json").write_text('{"entries":[]}',encoding="utf-8")
            _,result=self.run_checker(root)
            codes={x["code"] for x in result["diagnostics"]}
            self.assertNotIn("KB-FILE-UNREADABLE-PATH",codes)
            self.assertIn("KB-MONSTER-BASE-NAME-TOO-LONG",codes)
            self.assertIn("KB-MONSTER-SUBCLASS-NAME-TOO-LONG",codes)



if __name__ == "__main__":
    unittest.main()
