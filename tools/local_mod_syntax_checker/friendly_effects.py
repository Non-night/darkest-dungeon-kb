"""Conservative cross-file warning for ordinary, directly called friendly Effects."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import re


@dataclass
class Field:
    args: list[str]
    line: int
    column: int


def scalar(row, key, missing=''):
    if key not in row:
        return missing
    args = row[key].args
    return args[0] if len(args) == 1 else None


def skill_variants(rows):
    """Topic 37: only the unlevelled tail is shared. Never pool two levels."""
    levels, tail = defaultdict(list), []
    for row in rows:
        if '.level' not in row:
            tail.append(row)
            continue
        level = scalar(row, '.level')
        if not level or not re.fullmatch(r'[0-9]+', level):
            return
        levels[level].append(row)
        tail.clear()
    if not levels:
        yield '', tail
    for level, parts in levels.items():
        yield level, parts + tail


def friendly(rows, hero):
    # The side comes from Info, not Effect.target or skill.type. Only a hero's
    # empty first target is known to lock that level to self (topics 20/37).
    targets = []
    for row in rows:
        if scalar(row, '.type') not in ('', 'melee', 'ranged'):
            return False
        target = scalar(row, '.target') if '.target' in row and row['.target'].args else ''
        if target is None or (target and not re.fullmatch(r'[~?@]*[1-4]+', target)):
            return False
        targets.append(target)
    if not targets[0]:
        return hero
    return '@' in next(t for t in reversed(targets) if t)


class FriendlyEffects:
    def __init__(self, checker):
        self.checker = checker
        self.calls = {}
        self.names = set()
        self.defs = {}
        self.uncertain = set()

    def rows(self, text, headers):
        """Use the checker's own token and argument rules, including continuations."""
        lines = self.checker.lines(text)
        current, row = '', {}
        for i, raw in enumerate(lines):
            code = raw.split('//', 1)[0]
            header = re.match(r'^\s*([A-Za-z0-9_]+:)', code)
            if header:
                if current in headers:
                    yield current, row
                current, row = header[1], {}
            if current not in headers:
                continue
            for tok in self.checker._keywords(code):
                key = tok.group()
                if current == 'effect:':
                    if key not in ('.name', '.target', '.on_hit', '.on_miss', '.skill_instant', '.keyStatus', '.monsterType'):
                        continue
                    args = self.checker._keyword_args(code, tok)
                else:
                    args = self.checker._info_args(lines, i, tok)
                # Repeated .effect in ONE header uses its last value, not the
                # list-appending behavior of successive headers.
                if key in row and key != '.effect':
                    row['?'] = True
                row[key] = Field(args, i + 1, tok.start() + 1)
        if current in headers:
            yield current, row

    def info(self, path, text):
        parts = self.checker._content_parts(self.checker._path_parts(path), preserve_case=True)
        hero = len(parts) == 3 and parts[0].lower() == 'heroes'
        monster = (len(parts) == 4 and parts[0].lower() == 'monsters'
                   and re.fullmatch(re.escape(parts[1]) + r'_[A-Za-z0-9]', parts[2])
                   and path.name[:-len('.info.darkest')] == parts[2])
        if not hero and not monster:
            return
        skills, modes = defaultdict(list), set()
        for header, row in self.rows(text, {'combat_skill:' if hero else 'skill:', 'mode:'}):
            skill = scalar(row, '.id')
            if not skill:
                continue
            if header == 'mode:':
                modes.add(skill)
            else:
                skills[skill].append(row)
        for skill, parts in skills.items():
            for level, rows in skill_variants(parts):
                if any('?' in row for row in rows) or not friendly(rows, hero):
                    continue
                for row in rows:
                    for key, field in row.items():
                        if key != '.effect':
                            if (not key.endswith('_effects') or key[1:-8] not in modes or '.valid_modes' not in row
                                    or key[1:-8] not in row['.valid_modes'].args or row['.valid_modes'].line != field.line):
                                continue
                        for name in field.args[:8 if key == '.effect' else 6]:
                            self.names.add(name)
                            self.calls.setdefault((path, field.line, field.column, name), (skill, level, key))

    def effects(self, path, text):
        for _, row in self.rows(text, {'effect:'}):
            name = scalar(row, '.name')
            if name not in self.names:
                continue
            # Same-file split headers merge single fields in order (topic 18).
            # Do not guess precedence across files, Mod roots, or malformed rows.
            file, _, flags = self.defs.setdefault(name, (path, row['.name'].line, {}))
            if (file != path or '?' in row or not scalar(row, '.target')
                    or '.keyStatus' in row or '.monsterType' in row):
                self.uncertain.add(name)
            for key in ('.on_hit', '.on_miss', '.skill_instant'):
                if key in row:
                    value = scalar(row, key)
                    if value not in ('true', 'false'):
                        self.uncertain.add(name)
                    flags[key] = value

    def report(self):
        for (path, line, column, name), (skill, level, key) in self.calls.items():
            if name not in self.defs or name in self.uncertain:
                continue
            source, number, flags = self.defs[name]
            if 'true' in flags.values():
                continue
            label = f'{skill} .level {level}' if level else skill
            self.checker.add(path, line, column, 'warning', 'KB-FRIENDLY-EFFECT-HIT-GATES',
                f"普通友方技能 '{label}' 通过 {key} 调用 '{name}'（{source.name}:{number}）："
                '.on_hit 与 .on_miss 均为 false（省略也为 false），该调用可能不触发。请按用途核对，常规友方效果通常两项均写 true。',
                'Mechanics/03-chance与抗性.md; Mechanics/37-技能同ID分行与无等级共用分行.md')
