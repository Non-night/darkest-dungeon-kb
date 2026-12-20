"""Runtime file index for project tests. Only read the requested installation and Mods."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.parsers import expat


@dataclass
class Row:
    header: str
    source: str
    fields: dict[str, list[str]] = field(default_factory=dict)
    origins: list[str] = field(default_factory=list)
    uncertain: list[str] = field(default_factory=list)

    def get(self, key, default=None):
        args = self.fields.get(key)
        return args[0] if args else default

    def many(self, key):
        return self.fields.get(key, [])


TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|//.*|[^\s"]+')
HEADER = re.compile(r'\s*([\w]+):(?:\s|$)')
KEY = re.compile(r'\.[a-zA-Z_][\w-]*$')
LISTS = {'effect', 'effects', 'valid_modes', 'buff_ids', 'battle_start_effect_ids',
         'battle_complete_effect_ids', 'release_effects', 'kill_enemy_types'}
COMMON_ORDER = 'common header not below all levels'
REPEATED_EFFECT = 'repeated .effect within combat_skill; using last field'


def parse(text, source):
    """A header may span physical lines. Quoted '.x', spaces, // and empty args survive."""
    row = key = None
    for line_no, line in enumerate(text.splitlines(), 1):
        head = HEADER.match(line)
        if head:
            if row:
                yield row
            row = Row(head[1], f'{source}:{line_no}')
            key = None
            line = line[head.end():]
        if not row:
            continue
        for word in TOKEN.findall(line):
            if word.startswith('//'):
                break
            if KEY.fullmatch(word):
                key = word[1:]
                if row.header == 'combat_skill' and key == 'effect' and key in row.fields:
                    # F29/F48: repeated fields in ONE header are not split skill rows.
                    # Budget only the last field and surface the ambiguity to callers.
                    row.uncertain.append(REPEATED_EFFECT)
                    row.fields[key] = []
                elif key in row.fields and key not in LISTS:
                    row.uncertain.append(f'repeated .{key} within header')
                row.fields.setdefault(key, [])
            elif key:
                row.fields[key].append(word[1:-1] if word.startswith('"') else word)
    if row:
        yield row


def merge(rows):
    """Known lists append in source order; scalar values override. Never merge mode headers."""
    result = Row(rows[0].header, rows[0].source)
    for row in rows:
        result.origins.append(row.source)
        result.uncertain.extend(row.uncertain)
        for key, args in row.fields.items():
            if key in LISTS or (key.endswith('_effects') and key != 'condensed_tooltip_effects'):
                result.fields.setdefault(key, []).extend(args)
            else:
                if key in result.fields and (len(args) != 1 or len(result.fields[key]) != 1):
                    result.uncertain.append(f'unknown list merge .{key}')
                result.fields[key] = args.copy()
    return result


def skill_levels(rows, *, omitted=None):
    """Info, topic 37. No inheritance from a leading or interleaved common header."""
    by_level = defaultdict(list)
    skipped, tail = [], []
    for row in rows:
        if 'level' in row.fields:
            # Only shared rows after the last level are in the supported layout.
            skipped.extend(tail)
            tail.clear()
            by_level[row.get('level')].append(row)
        else:
            tail.append(row)
    if not by_level:
        yield None, merge(rows)
        return
    if omitted is not None:
        omitted.extend(skipped)
    for level, parts in by_level.items():
        item = merge(parts + tail)
        if skipped:
            item.uncertain.append(COMMON_ORDER)
        if not parts[0].get('target') and item.get('target'):
            item.uncertain.append('first level row lacks target')
        yield level, item


def number(value):
    if isinstance(value, bool):
        raise ValueError('boolean is not a number')
    token = str(value).strip()
    try:
        n = Decimal(token[:-1] if token.endswith('%') else token)
    except ArithmeticError as e:
        raise ValueError(f'invalid number {token}') from e
    if not n.is_finite() or abs(n) > Decimal('3.4028235e38'):
        raise ValueError(f'invalid float {token}')
    return n / 100 if token.endswith('%') else n


def unique_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f'duplicate JSON key: {key}')
        out[key] = value
    return out


def read_json(path):
    return json.loads(path.read_text('utf-8-sig'), parse_float=Decimal,
                      object_pairs_hook=unique_keys, parse_constant=number)


def localizations(path):
    # ElementTree normally collapses literal CRLF and CR to LF, including in CDATA.
    # With Expat buffering off, a normalized CR/CRLF arrives as a separate LF.
    # Restore it at the source byte offset, never touching XML syntax or entities.
    raw = path.read_bytes()
    parser = expat.ParserCreate(encoding='UTF-8', namespace_separator='}')
    parser.buffer_text = False
    tree = ET.TreeBuilder()

    def data(value):
        if value == '\n':
            pos = parser.CurrentByteIndex
            if raw.startswith(b'\r', pos):
                value = '\r\n' if raw.startswith(b'\r\n', pos) else '\r'
        tree.data(value)

    parser.StartElementHandler = tree.start
    parser.EndElementHandler = tree.end
    parser.CharacterDataHandler = data
    try:
        parser.Parse(raw, True)
    except expat.ExpatError as exc:
        raise ET.ParseError(f'{path}: {exc}') from exc
    for lang in tree.close().iter('language'):
        for entry in lang.iter('entry'):
            yield (lang.get('id'), entry.get('id')), ''.join(entry.itertext())


def content_roots(root, outer=True):
    """Do not walk arbitrary game subtrees (notably mods/, backups, other installations)."""
    yield root
    for wrapper in (('dlc', 'features', 'modes') if outer else ('features', 'modes')):
        folder = root / wrapper
        if folder.is_dir():
            for child in sorted(folder.iterdir()):
                if child.is_dir() and not child.name.startswith('.') and not child.is_symlink():
                    yield from content_roots(child, outer=False)


def files(folder, pattern):
    for path in sorted(folder.glob(pattern)):
        if path.is_file() and not any(p.startswith('.') for p in path.relative_to(folder).parts):
            yield path


class Assets:
    def __init__(self, root, game, refs=(), *, skills=True, skill_filter=None):
        self.root = Path(root).resolve()
        self.game = Path(game).resolve()
        self.refs = list(dict.fromkeys(Path(r).resolve() for r in refs))
        self.layers = [self.game, *self.refs, self.root]
        if len(set(self.layers)) != len(self.layers):
            raise ValueError('game, target and compatibility roots must be distinct')
        self.errors, self.rule_errors, self.notes = [], [], []
        self.rules = {}
        self.buff_defs = defaultdict(list)   # ID -> [(JSON, source, owned)]
        self.effect_defs = defaultdict(list) # name -> [(Row, owned)]
        self.owned_effects, self.owned_buffs = set(), set()
        self.skills, self.art, self.entries = {}, {}, {}
        self.skill_filter = set(skill_filter or ())
        self.headers = []
        self.files = 0
        for layer in self.layers:
            if not layer.is_dir() or layer.name.startswith('.'):
                raise ValueError(f'not a runtime root: {layer}')
            before = self.files
            for folder in content_roots(layer):
                self._load(folder, layer == self.root, skills)
            if self.files == before:
                self.notes.append(f'no supported inputs: {layer}')
        if not (self.game / 'shared/rules.json').is_file():
            self.rule_errors.append('missing vanilla shared/rules.json')
        self.effects = {}
        for name, pairs in self.effect_defs.items():
            parts = [row for row, _ in pairs]
            item = merge(parts)
            if any(not row.get('target') for row in parts):
                item.uncertain.append('missing .target')
            if len({row.source.rsplit(':', 1)[0] for row in parts}) > 1:
                item.uncertain.append('multiple files/layers: confirm load order and active modes')
            self.effects[name] = item

    def _load(self, folder, owned, skills):
        rule = folder / 'shared/rules.json'
        if rule.is_file():
            self.files += 1
            try:
                value = read_json(rule)['effect_crit_roll_mod']
                if type(value) not in (int, Decimal):
                    raise ValueError('expected numeric effect_crit_roll_mod')
                self.rules[str(rule)] = number(value)
            except (ValueError, KeyError, TypeError, OSError) as e:
                self.rule_errors.append(f'{rule}: {e}')
        for path in files(folder, 'shared/buffs/*.buffs.json'):
            self.files += 1
            try:
                buffs = read_json(path)['buffs']
                if not isinstance(buffs, list):
                    raise ValueError('expected buffs array')
                for i, buff in enumerate(buffs):
                    bid = buff['id']
                    if not isinstance(bid, str):
                        raise ValueError('expected named Buff')
                    self.buff_defs[bid].append((buff, f'{path}#buffs[{i}]', owned))
                    if owned:
                        self.owned_buffs.add(bid)
            except (ValueError, KeyError, TypeError, OSError) as e:
                self.errors.append(f'{path}: {e}')
        for path in files(folder, 'effects/*.effects.darkest'):
            self.files += 1
            for row in parse(path.read_text('utf-8-sig'), path):
                if row.header != 'effect' or not row.get('name'):
                    self.errors.append(f'{row.source}: expected effect and .name')
                    continue
                name = row.get('name')
                self.effect_defs[name].append((row, owned))
                if owned:
                    self.owned_effects.add(name)
        if not skills:
            return
        if owned:
            for actor in ('heroes/*/', 'monsters/*/*/'):
                for kind in ('info', 'art', 'override'):
                    for path in files(folder, actor + '*.' + kind + '.darkest'):
                        self._actor(path, kind)
        # Installation XML is not the effective compiled language; never silently fall back to it.
        if not folder.is_relative_to(self.game) or owned or any(folder.is_relative_to(r) for r in self.refs):
            for path in files(folder, 'localization/*.string_table.xml'):
                self.files += 1
                for key, text in localizations(path):
                    if key in self.entries and text != self.entries[key]:
                        self.entries[key] = None
                    else:
                        self.entries[key] = text

    def _actor(self, path, kind):
        self.files += 1
        if kind == 'override':
            self.notes.append(f'override not evaluated: {path}')
            return
        groups = defaultdict(list)
        for row in parse(path.read_text('utf-8-sig'), path):
            if kind == 'info':
                self.headers.append(row)
            if row.header in ('combat_skill', 'riposte_skill') and row.get('id'):
                groups[(str(path.parent), row.header, row.get('id'))].append(row)
        for key, rows in groups.items():
            if self.skill_filter and key[2] not in self.skill_filter:
                continue
            store = self.art if kind == 'art' else self.skills
            omitted = []
            for level, skill in skill_levels(rows, omitted=omitted):
                k = (*key, level)
                if k in store:
                    skill.uncertain.append('multiple actor files')
                store[k] = skill
            if kind == 'info' and key[1] == 'combat_skill' and omitted:
                total = sum(len(row.many('effect')) for row in omitted)
                self.notes.append(f'{omitted[0].source} {key[2]}: {COMMON_ORDER}; '
                                  f'offline fold omits {len(omitted)} common row(s) '
                                  f'({total} common .effect references); see topic 37')

    def references(self):
        """Edges from actual definitions, not a reachability claim. Empty hook lists are legal."""
        for row in self.headers:
            if REPEATED_EFFECT in row.uncertain:
                yield f'{row.source}: {REPEATED_EFFECT}'
            for key, values in row.fields.items():
                if key == 'condensed_tooltip_effects':
                    continue
                if key in ('effect', 'effects') or key.endswith(('_effects', '_effect_ids')):
                    for name in values:
                        if name not in self.effects:
                            yield f'{row.source} .{key} -> Effect {name}'
        for name in sorted(self.owned_effects):
            effect = self.effects[name]
            for bid in effect.many('buff_ids'):
                if bid not in self.buff_defs:
                    yield f'{effect.source} {name} -> Buff {bid}'
        for bid in sorted(self.owned_buffs):
            for buff, src, owned in self.buff_defs[bid]:
                if not owned:
                    continue
                for key, ids in buff.items():
                    if key.endswith('additional_effect_ids') or key == 'clear_buffs_on_rule_active':
                        clear = key == 'clear_buffs_on_rule_active'
                        if not isinstance(ids, list) or not all(isinstance(x, str) for x in ids):
                            yield f'{src} {bid}.{key}: expected string array'
                            continue
                        for ref in ids:
                            if clear and ref == '':  # all shorthand Buffs; topic 25
                                continue
                            if ref not in (self.buff_defs if clear else self.effects):
                                yield f'{src} {bid}.{key} -> {ref}'
