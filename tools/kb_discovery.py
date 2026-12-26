"""Candidate navigation over the selected KB's reader files. No network, author inputs or models.

Groups contain selectors and distinctions, never a second copy of the field definitions.
A directory entry is a way to find evidence, not evidence that a combination works.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from functools import lru_cache
from math import log
from urllib.parse import unquote

INDEX = 'agent_capabilities'
FIELD_TABLES = {'effect': 'effect_keywords', 'buff-rule': 'buff_rule_types',
                'buff-stat': 'buff_stat_types', 'buff-duration': 'buff_duration_types',
                'info-field': 'info_fields'}
TABLES = {**FIELD_TABLES, 'anchor': 'agent_anchor_cards', 'mechanic': 'mechanics'}
RETIRED = {'historical', 'withdrawn', 'superseded'}
AUTO = {'effect', 'stat', 'duration', 'target', 'adjacent', 'enchantment', 'hero', 'monster'}


def overview(groups):
    return '\n'.join(f"- **{g['title']}**（`{g['id']}`）：{g['overview']}" for g in groups if g.get('overview'))


def field_edges(tables):
    """Resolve only authored topic references, never infer links from a shared word."""
    def path(name):
        return unquote(name.split('#', 1)[0]).replace('\\', '/').casefold()
    topics = {path(row['doc_path']): row['id'] for row in tables['mechanics']}
    if len(topics) != len(tables['mechanics']):
        raise ValueError('机制专题路径不唯一')
    for table in FIELD_TABLES.values():
        for row in tables[table]:
            if row.get('retrieval_status') in RETIRED:
                continue
            for name in dict.fromkeys(row.get('related_mechanics', [])):
                target = topics.get(path(name))
                if not target:
                    raise ValueError(f"专题引用无法解析：{row['id']} -> {name}")
                yield {'from': row['id'], 'to': target, 'relation': 'see_also',
                       'evidence': 'field_related_mechanics'}


def validate_catalog(groups, tables):
    vocabulary(groups)
    ids = {r['id'] for name in TABLES.values() for r in tables[name]
           if r.get('retrieval_status') not in RETIRED}
    rules = Counter(r['rule_type'] for r in tables['buff_rule_types'] if r.get('retrieval_status') not in RETIRED)
    targets = next((r for r in tables['effect_keywords'] if r['id'] == 'effect:target'), None)
    if not targets or not targets.get('allowed_values') or targets.get('retrieval_status') in RETIRED:
        raise ValueError('缺少现行 Effect 目标定义或目标枚举')
    keys, covered = set(), Counter()
    for g in groups:
        key = g['id']
        if not re.fullmatch('[a-z_]+', key) or key in keys or not g['title']:
            raise ValueError('非法或重复的能力目录：' + key)
        keys.add(key)
        for sub, section in g.get('groups', {'': g}).items():
            kinds = set(section) & {'auto', 'refs', 'rules'}
            if (len(kinds) != 1 or (sub and (not re.fullmatch('[a-z_]+', sub) or not section['label']))
                    or ('auto' in section and section['auto'] not in AUTO)):
                raise ValueError(f'无效能力分组：{key}.{sub}')
            if not section[next(iter(kinds))] or any(len(section[k]) != len(set(section[k])) for k in kinds - {'auto'}):
                raise ValueError(f'能力分组为空或重复：{key}.{sub}')
            if key == 'convert' and not all(section.get(k) for k in ('property', 'note', 'refs', 'aliases')):
                raise ValueError(f'迂回联想缺少性质、反查词、代价或验证入口：{sub}')
            covered.update(section.get('rules', []))
            for ref in section.get('refs', []):
                ident, sep, value = ref.partition('@')
                if ident not in ids or (sep and (ident != 'effect:target' or value not in targets['allowed_values'])):
                    raise ValueError(f'无效、已撤回或缺失的能力入口：{ref}')
    if rules != covered:
        raise ValueError(f'条件目录遗漏 {rules - covered}，多列 {covered - rules}')
    for value in targets['allowed_values']:
        if not target_meaning(targets, value):
            raise ValueError('目标枚举缺少对应释义：' + value)
    if not 900 <= len(overview(groups)) <= 1500:
        raise ValueError('常驻能力地图应保持在 900–1500 字；细节移至局部目录')


def target_meaning(row, value):
    """A few original enums are defined together in a single complete sentence."""
    if value not in row['allowed_values']:
        return ''
    token = f'`{value}`'
    for line in row['semantics']:
        if line.startswith(token + '：'):
            return line
    for line in row['engine_behavior']:
        if line.startswith('`') and token in line and ('选' in line or '指环境' in line):
            # The source defines some keys through a parallel list (“分别选”).
            # Split only a one-to-one, complete list; never guess an unmatched item.
            for sentence in line.split('。'):
                if token not in sentence:
                    continue
                before, mark, after = sentence.partition('分别选')
                if mark:
                    names = re.findall(r'`([^`]+)`', before)
                    meanings = after.split('、')
                    if len(names) == len(meanings) and value in names:
                        return token + '：选' + meanings[names.index(value)] + '。'
                elif '，`' in sentence:
                    pieces = sentence.split('，')
                    if all(p.startswith('`') and ' 选' in p for p in pieces):
                        return next(p for p in pieces if token in p) + '。'
                elif sentence.startswith(token):
                    return sentence + '。'
            return line
    return ''


def target_focus(row, values):
    """Put the definition and its relevant qualifications ahead of incidental mentions."""
    selected = set(values)
    meanings = [target_meaning(row, v) for v in values]
    # Even when the value is omitted, surface the conditional prohibition, not a blanket ban.
    forbidden = row.get('fatal_target_combinations', {}).get('forbidden_targets', [])
    notes = [s for s in row['constraints'] if ('崩溃' in s and (not selected or selected.intersection(forbidden)))
             or any(f'`{v}`' in s and '崩溃' not in s for v in values)]
    for line in row['engine_behavior']:
        if 'target_group' in selected and 'target_group' in line and '初始目标' in line:
            notes.append(line)
        elif (any(f'`{v}`' in line for v in values)
                and any(t in line for t in ('待测', '用完次数', '不跳过', '默认目标限制', '均未生效'))):
            notes.append(line)
    if any('adjacent' in v for v in values):
        notes.append('相邻不是固定站位；空位、大体型、边界与重复作用另核。')
    return list(dict.fromkeys(filter(None, [*meanings, *notes])))


def principal(row):
    """Compact labels from current data only. Never strip the inequality or subject."""
    if row.get('semantics'):
        return row['semantics'][0] if isinstance(row['semantics'], list) else row['semantics']
    return next((row[k] for k in ('meaning', 'description', 'title', 'claim', 'text')
                 if isinstance(row.get(k), str) and row[k]), '')


def record_path(row):
    return row.get('doc_path') or next((p for p in row.get('source_refs', []) if isinstance(p, str) and
                                       p.startswith(('Mechanics/', 'Buff/', 'Effect/', 'Info/', 'Reference/'))),
                                      'RAG/agent_anchor_cards.jsonl')


def search_label(text):
    """Index the positive definition, but show the complete, unmodified text."""
    return re.split(r'[。；]|不等(?:同)?于|不包括|不是|不能|无关|例如|并非|而非|不同于|不改变|不代表|不用于|不影响|'
                    r'，不(?:清除|移除|解除|提供|增加|降低|减少|触发|修改)|，与(?=[^。；]*区分)',
                    text, maxsplit=1)[0]


def vocabulary(groups):
    """Reader-local search forms only. No field IDs, commands or answer templates."""
    words = {}
    for group in groups:
        for label, forms in group.get('wording', {}).items():
            if not isinstance(forms, list) or not forms:
                raise ValueError('检索异名应为非空列表')
            for word in (label, *forms):
                if not isinstance(word, str) or not re.fullmatch(r'[\u4e00-\u9fff]{2,12}', word):
                    raise ValueError(f'检索异名应为简短中文词组：{word}')
                if words.setdefault(word, label) != label:
                    raise ValueError(f'一种检索写法不能同时指向两个词：{word}')
    # A longer form may contain a shorter one. Replace once, never chain aliases.
    return tuple(sorted(words.items(), key=lambda p: (-len(p[0]), p[0])))


@lru_cache(maxsize=4)
def normalizer(words):
    if not words:
        return lambda text: text
    mapping = dict(words)
    pattern = re.compile('|'.join(mapping))
    return lambda text: pattern.sub(lambda m: mapping[m[0]], text)


def keywords(query, normalize=str):
    # Bridge adjacent families, without changing the original query or labels.
    raw = re.sub(r'\s+', '', query.casefold())
    more = [alias for pattern, alias in (
        ('前排|后排|前两格|后两格|号位', '站位'),
        ('自身|自己|我方角色', '持有者'), ('敌人|对手|被打者|攻击对象', '目标'),
        ('血量|半血|血线', '生命比例'), ('一轮', '整轮'), ('无光', '亮度'), ('奶量', '治疗'),
        ('出发时', '任务开始'), ('胜利时|打赢后', '战斗成功结束'), ('装备栏|饰品栏', '饰品'),
        ('只对|仅对|符合条件|过滤|决定能否|是否生效', '筛选'), (r'^记录$|记录(?=[\u4e00-\u9fff])|记住|保存', '记忆'),
    ) if re.search(pattern, raw)]
    return ' '.join(dict.fromkeys([query.casefold(), normalize(raw), *more]))


def score_label(text, focus, features):
    folded = text.casefold()
    if focus and focus in folded:
        return 10000 + len(focus)
    return sum(w for t, w in features.items() if t in folded and
               (not t.isascii() or re.search(r'(?<![a-z0-9_])' + re.escape(t) + r'(?![a-z0-9_])', folded)))


def subtype_match(row, phrase, terms):
    # Return the actual key too: matching “最大生命” in an additive or multiplicative
    # stat is not enough to tell the caller which subtype to look up next.
    choices = [(score_label(f'{name} {label}', phrase.removeprefix('普通') or phrase, terms), name, label)
               for name, label in row.get('subtype_meanings', {}).items()]
    if choices:
        score, name, label = max(choices, key=lambda x: x[0])
        if score:
            return score, f'{name}：{label}'
    return 0, ''


def conversion_score(section, phrase, terms):
    """Match a property or a desired use, never words found only in its caveats."""
    label = section['label'].casefold()
    aliases = [alias.casefold() for alias in section['aliases']]
    refs = [ref.casefold() for ref in section['refs']]
    names = [ref.rsplit(':', 1)[-1].lstrip('.') for ref in refs]
    if phrase in refs or phrase.lstrip('.') in names:
        return 80000
    label_match = (re.search(r'(?<![a-z0-9_])' + re.escape(phrase) + r'(?![a-z0-9_])', label)
                   if phrase.isascii() else phrase in label)
    if phrase in aliases or label_match:
        return 10000 + len(phrase)
    # A matching use like '计数' or '记忆' is much stronger than '一次' or
    # '结果' in a description of a different mechanism. Keep ASCII IDs whole.
    weight = 4 * score_label(label, '', terms)
    weight += sum(16 + len(alias) for alias in aliases if alias in phrase)
    weight += score_label(section['property'], '', {k:v for k,v in terms.items() if len(k) >= 3})
    weight += sum(12 for t in terms if t.isascii() and t in names)
    return weight


def listed_values(row, token):
    """Distinguish a listed value from an occurrence in prose, preserving spelling."""
    for name in ('allowed_values', 'known_string_values', 'subtypes'):
        values = row.get(name, [])
        exact = [s for s in values if s == token]
        hits = exact or [s for s in values if s.casefold() == token.casefold()]
        if hits:
            return name, hits
    return '', []


def page(rows, budget, limit, offset, title, note='', *, candidates=True):
    """Return whole rows only. Resume at the first omitted row; no silent holes."""
    kept, used = [], 0
    for row in rows[offset:]:
        size = len(row['text']) + 1
        if (limit is not None and len(kept) >= limit) or used + size > budget:
            break
        kept.append(row)
        used += size
    end = offset + len(kept)
    more = end < len(rows)
    hints = []
    if more:
        hints.append(f'下页 --offset {end}' if kept else f"首项需至少 --budget {len(rows[end]['text']) + 1}")
    elif not kept:
        hints.append('没有匹配项，换一个机制词或去掉 --focus；未命中不等于不能实现。' if not offset else '已到末页。')
    hints.append('候选不作实现依据；用 --discover 子目录或 --record ID --related 核对。' if candidates
                 else '仅为节选；完整条件用 --record ID --view full 核对。')
    return {'title': title, 'note': note, 'records': kept, 'candidate_only': candidates,
            'offset': offset, 'total_records': len(rows), 'truncated': more or bool(offset),
            'next_offset': end if more and kept else None, 'used_characters': used,
            'budget_characters': budget, 'next_step': ' '.join(hints)}


def discover(name, focus, budget, limit, offset, *, load, entries, enchantments, features):
    groups = {r['id']: r for r in load(INDEX + '.jsonl')}
    if not groups:
        raise ValueError('缺少能力目录索引；请使用同版本的脚本和 RAG 目录。')
    key = name.strip().casefold()
    family, _, child = key.partition('.')
    title, note, results = '能力目录', '', []
    cache = {}

    def table(kind):
        if kind not in cache:
            cache[kind] = {r['id']: r for r in load(TABLES[kind] + '.jsonl')
                           if r.get('retrieval_status') not in RETIRED}
        return cache[kind]

    def field(r, value=''):
        text = target_meaning(r, value) if value else principal(r)
        ident = r['id']
        if not text:
            raise ValueError(f'缺少候选释义：{ident} {value}')
        # A label may be shared by several target enums. Name the selected one explicitly.
        if value and not text.startswith(f'`{value}`'):
            text = f'[{value}] {text}'
        if len(text) > 230:
            first, mark, rest = text.partition('。')
            if rest:
                text = first + mark + '〔另有条件，展开核对〕'
        return {'id': ident, 'path': record_path(r), 'text': f'{ident}  {text}',
                'excerpted': True, **({'value': value} if value else {})}

    def resolve(ref):
        ident, _, value = ref.partition('@')
        row = table(ident.split(':', 1)[0]).get(ident)
        if not row:
            raise ValueError('当前索引缺少能力入口：' + ident)
        return field(row, value)

    def members(section):
        auto = section.get('auto')
        if auto in ('hero', 'monster'):
            return [dict(r, text=r['id'] + '  ' + r['text']) for r in entries(auto, 1000000)['records']]
        if auto == 'enchantment':
            return [field(r) for r in enchantments()]
        if auto in ('target', 'adjacent'):
            target = table('effect')['effect:target']
            return [field(target, v) for v in target['allowed_values'] if auto == 'target' or 'adjacent' in v]
        if auto:
            kind = {'duration': 'buff-duration', 'stat': 'buff-stat', 'effect': 'effect'}[auto]
            return [field(r) for r in table(kind).values()]
        refs = section.get('refs') or ['buff-rule:' + s for s in section['rules']]
        return [resolve(ref) for ref in refs]

    if key.endswith('.') or (key and family not in groups):
        raise ValueError('未知能力类别；可用：' + '、'.join(groups))
    if not key:
        for g in groups.values():
            children = '、'.join(g.get('groups', {}))
            results.append({'directory': g['id'], 'text': f"{g['id']}  {g['title']}  {children}".rstrip()})
    else:
        g = groups[family]
        title = g['title']
        subs = g.get('groups', {})
        if child:
            if child not in subs:
                raise ValueError(f"未知子目录 {key}；先用 --discover {family}")
            section = subs[child]
            title += ' / ' + section['label']
            note = section.get('property', '') + section.get('note', '')
            results = members(section)
        elif not subs:
            results = members(g)
        elif focus and family != 'convert':
            seen = {}
            for name_, section in subs.items():
                for r in members(section):
                    identity = r['id'], r.get('value')
                    if identity not in seen or section.get('note'):
                        seen[identity] = dict(r, directory=f'{family}.{name_}', label=section['label'],
                                              note=section.get('note', ''))
            results = list(seen.values())
        else:
            for name_, section in subs.items():
                sub = f'{family}.{name_}'
                refs = section.get('refs', [])
                detail = section.get('property', '') + section.get('note', '') if family == 'convert' else ''
                results.append({'directory': sub, 'text': f"{sub}  {section['label']}  {detail}".rstrip(),
                                **({'refs': refs} if family == 'convert' else {})})
    if focus:
        phrase = focus.strip().casefold()
        terms = features(keywords(phrase, normalizer(vocabulary(groups.values()))))
        preferred = {(i, v) for i, _, v, _ in intent_hints(phrase)}
        # A reader can start without even knowing which file family owns a
        # feature. Route by the same definitions used for free-text queries.
        events = enchantments() if family in ('', 'trigger') else ()
        scores = field_scores(phrase, groups.values(), load, triggers=events) if family != 'convert' else {}
        families = defaultdict(float)
        if not key:
            for score, owner, _ in scores.values():
                parent = owner.partition('.')[0]
                families[parent] = max(families[parent], score)
            # A bare ID, keyword, or target enum is also a way into the map.
            # Resolve it against this edition, not a predefined list of IDs.
            if phrase.isascii():
                for kind, owner in FAMILIES.values():
                    for source in table(kind).values():
                        ident = source['id'].casefold()
                        if phrase == ident or phrase.lstrip('.') == ident.partition(':')[2]:
                            families[owner] = 80000
                        if source['id'] == 'effect:target' and phrase in source['allowed_values']:
                            families['target'] = 80000
                if any(phrase in (r['id'], r['keyword']) for r in events):
                    families['trigger'] = 80000
        ranked = []
        for row in results:
            ident = row.get('value') or row.get('id', '').split(':')[-1] or row.get('directory', '')
            kind = row.get('id','').partition(':')[0]
            source = table(kind)[row['id']] if kind in ('effect', 'buff-rule', 'buff-stat', 'buff-duration') else {}
            list_name, matches = listed_values(source, focus.strip()) if not row.get('value') else ('', [])
            if ident.casefold().lstrip('.') == phrase.lstrip('.') or row.get('id','').casefold() == phrase:
                score = 100000
            elif (principal(source) if source and not row.get('value') else row['text'].partition('  ')[2]).casefold().rstrip('。') == phrase.rstrip('。'):
                score = 90000  # Exact core meaning beats a heuristic triggered by a nearby example.
            elif matches:
                score = 80000
                values = '、'.join(matches)
                subtype = source.get('subtype_meanings', {}).get(matches[0], '')
                row = dict(row, matched_values=matches,
                           text=f"{row['text']}  {list_name}: {values}" + (f'（{subtype}）' if subtype else ''))
            elif (row.get('id'), row.get('value', '')) in preferred:
                score = 50000
            elif key == 'convert':
                score = conversion_score(subs[row['directory'].split('.')[1]], phrase, terms)
            else:
                text = row['text'] + ' ' + ' '.join(row.get('refs', []))
                if source and not row.get('value'):
                    # A term seen only in a contrast (e.g. a different type of
                    # critical hit) is not a positive match, even with a prefix.
                    text = row['id'] + '  ' + search_label(principal(source))
                lexical = scores.get(row.get('id')) if not row.get('value') else None
                if lexical:
                    score, _, note_ = lexical
                    if note_:
                        row = dict(row, text=f"{row['text']}  {note_}")
                elif source and not row.get('value') and not phrase.isascii() and len(phrase) >= 3:
                    score = 0
                else:
                    score = score_label(text, phrase, terms)
                if row.get('label') and score < 10000:
                    score += min(3, score_label(row['label'], phrase, terms))
                if not key:
                    g = groups[row['directory']]
                    labels = ' '.join(s['label'] for s in g.get('groups', {}).values())
                    score += score_label(labels + ' ' + g.get('overview', ''), phrase, terms)
                    score = max(score, families[row['directory']])
                if not lexical and row.get('id', '').startswith('buff-stat:') and (phrase.isascii() or len(phrase) <= 2):
                    extra, subtype = subtype_match(table('buff-stat')[row['id']], phrase, terms)
                    if extra and extra >= score:
                        score = extra
                        row = dict(row, text=f"{row['text']}  副类型 {subtype}")
            if score:
                ranked.append((score, row))
        best = max((s for s, _ in ranked), default=0)
        # An exact label or id takes precedence over incidental bigrams. A
        # behavior hint can still have close alternatives in the same group.
        minimum = best if best >= 80000 else 10000 if 10000 <= best < 50000 else 0
        if not key and 0 < best < 10000:
            minimum = max(2, best / 4)
        if key == 'convert' and best < 10000:
            minimum = max(6, best // 3)
        results = [row for score, row in sorted(ranked, key=lambda pair: (-pair[0], pair[1].get('id', '')))
                   if score >= minimum]
    pack = page(results, budget, limit, offset, title, note)
    if not key and focus and pack['records']:
        pack['next_step'] = ('保留 --focus，按 --discover ' + pack['records'][0]['directory']
                             + ' 等目录继续查。' + pack['next_step'])
    if not note:
        pack['note'] = ' '.join(dict.fromkeys(r['note'] for r in pack['records'] if r.get('note')))
    if family == 'target' and pack['records']:
        selected = [r['value'] for r in pack['records'] if r.get('value')]
        if selected:
            source = table('effect')['effect:target']
            # Preserve critical caveats even in the directory. Do not charge
            # the same prohibition once per affected enum.
            notes = [s for s in target_focus(source, selected) if high_risk(s) or '待测' in s]
            if focus and len(selected) == 1:
                notes.extend(target_focus(source, selected)[1:])
            pack['note'] = ' '.join(dict.fromkeys(filter(None, [pack['note'], *notes])))
    return pack

# Hints describe *candidate dimensions*. The caller still verifies targeting, timing and
# resistance. Do not infer a valid combination or widen a skill's range from two numbers.
_RANK = r'([1-4一二三四])(?:号位|号格|位|格)'
_UNIT = r'(?:目标|敌人|敌方|对手|怪物|被打者|攻击对象|对面)'
_SELF = r'(?:自己|自身|我|持有者|施术者|施法者)'
_ATTACK = r'(?:攻击|打击|击中|命中|击打|打|选中|锁定|选取|指定)'
_POSITION = r'(?:前排|后排|前两格|后两格|站位|[1-4一二三四]号[位格]|第[1-4一二三四]号?[位格])'
_COMPARISONS = {
    '≤': '不高于|不多于|不超过|不大于|小于或等于|小于等于|至多|以下|<=|≤',
    '≥': '不低于|不少于|不小于|大于或等于|大于等于|至少|以上|达到|>=|≥',
    '<': '低于|少于|小于|不足|不满|<',
    '>': '高于|多于|大于|超过|>',
}
_COMPARE = re.compile('|'.join(f'({pattern})' for pattern in _COMPARISONS.values()))


def subject_for(text, cue):
    """Resolve a nearby role, not a remote noun in a different condition/result."""
    left = re.split(r'[，,。；;]|同时|并且|而且|且', text[:cue.start()])[-1][-12:]
    right = text[cue.end():cue.end() + 10]
    roles = list(re.finditer(_SELF + '|' + _UNIT + '|' + _ATTACK, left))
    if roles:
        return 'owner' if re.fullmatch(_SELF, roles[-1][0]) else 'target'
    if re.match(r'[^时，,；;]{0,6}的' + _UNIT, right):
        return 'target'
    return ''


def thresholds(query):
    """Offer only the tested inequality families; don't turn raw HP into a ratio.

    The HP/stress rules include equality, while light thresholds are strict. Match
    a comparison and property in the same clause, not e.g. the chance of a reward.
    """
    for clause in re.split(r'[，,。；;]|同时|并且|而且|且', query):
        comparisons = list(_COMPARE.finditer(clause))
        if len(comparisons) != 1:
            continue
        match = comparisons[0]
        op = tuple(_COMPARISONS)[match.lastindex - 1]
        lower = op in ('<', '≤')
        strict = op in ('<', '>')
        if re.search('(?:不含|不包括|不计)(?:等号|边界|本数|阈值|[)）]|$)', clause):
            strict = True
        elif re.search('含等号|含边界|含本数', clause):
            strict = False
        op = ('<' if lower else '>') if strict else ('≤' if lower else '≥')
        # Use the carrier identified by the property, not the eventual result.
        markers = [('hp', re.search(r'半血|血线|生命(?:值)?比例|血量|生命百分比|生命值|hp|生命上限|生命', clause)),
                   ('stress', re.search(r'压力(?!伤害|治疗|抗性|回复)', clause)),
                   ('world', re.search(r'亮度|光照|光亮|火光', clause))]
        matches = [(group, cue) for group, cue in markers if cue and
                   max(0, match.start() - cue.end(), cue.start() - match.end()) <= 8]
        if len(matches) != 1:
            continue
        group, cue = matches[0]
        target = subject_for(clause, cue) == 'target'
        if group == 'hp':
            window = clause[max(0, min(match.start(), cue.start()) - 4):max(match.end(), cue.end()) + 6]
            if not re.search(r'半血|一半|百分|比例|[%％]|0[.]\d|[一两三四五六七八九]成', window) or re.search(r'\d点', window):
                continue
            name = 'target_hp' if target else 'hp'
        elif group == 'stress':
            if target:
                continue  # There is no symmetric target_stress_* pair in this catalog.
            name = 'stress_'
        else:
            name = 'light'
        invert = strict != (group == 'world')
        direction = 'below' if lower != invert else 'above'
        method = '需取反（is_false_rule）' if invert else '未取反'
        unit = {'hp':'生命比例', 'world':'亮度点数', 'stress':'压力点数'}[group]
        yield name + direction, group, f'{unit} {op} 阈值：{method}，' + ('严格不等式。' if strict else '含等号。')


def intent_hints(query):
    """Small, auditable role/relationship cues, independent of a project or skill ID."""
    q = _question(re.sub(r'\s+', '', query.casefold()))
    # An explicit contrast discards the rejected formulation, not the property
    # itself (e.g. “不被守护” still needs the guarded predicate plus inversion).
    q = re.sub(r'(?:不是|不要|不需要)[^。；;]{1,40}?(?:而是|改为|改成)', '', q)
    hints = []

    def offer(ident, directory, value='', note=''):
        hints.append((ident, directory, value, note))

    def rule(key, group, note=''):
        offer('buff-rule:' + key, 'condition.' + group, note=note)

    def target(value, note=''):
        offer('effect:target', 'target.adjacent' if 'adjacent' in value else 'target.all', value, note)

    # Distinguish 'someone protects X' and 'X protects someone'. Negation changes
    # the desired predicate, not the participant; a Rule hit does not set is_false_rule.
    guarding = re.search(r'守护|保护|挡刀|护住', q)
    if guarding and not re.search(r'触发|解除|驱散|清除|撤销|先清|探测|概率|附魔|持续|\.guard|bsrc_|has_buff|无视守护', q):
        for clause in re.split(r'[，,。；;]|并且|而且|且|同时', q):
            owner = re.search(_SELF, clause)
            other = (re.search(_UNIT, clause) or re.search(_ATTACK + r'.{0,4}(?:被守护|守护者|被保护|保护者)', clause)
                     or re.search(r'对(?:正在|正被|被)?(?:守护|保护|替人挡刀).{0,6}(?:者|的人)', clause))
            passive = re.search(r'被(?:别人|他人|队友|单位|其他人|另一个单位)?(?:守护|保护|护住)|受(?:到)?(?:保护|守护)|(?:他人|别人|队友|有人|同伴)(?:替|为|给|帮)(?:他|我|自己|它|该目标|目标)', clause)
            active = re.search(r'提供(?:守护|保护)|(?:为|给|替|帮)(?:其他|别人|他人|队友|同伴)|(?:保护|守护)(?:其他|别人|他人|队友|同伴|目标)|守护者|保护者', clause)
            if not (passive or active or '挡刀' in clause) or not (owner or other or re.search(r'加成|条件|伤害|判定|攻击|专打|检查|加伤|rule', q)):
                continue
            role = subject_for(clause, passive or active) if passive or active else ''
            refs = (['target_'] if role == 'target' or (other and not owner) else
                    [''] if role == 'owner' or (owner and not other) else ['', 'target_'])
            voices = ['is_guarded'] if passive else ['is_guarding'] if active else ['is_guarded', 'is_guarding']
            for prefix in refs:
                for key in voices:
                    rule(prefix + key, 'guard', '先分清提供者与被保护者；否定另核取反。')

    equipped = re.search(r'饰品|饰物|装备栏', q)
    if (equipped and subject_for(q, equipped) != 'target' and
            not re.search(r'背包|库存|仓库|物品栏|行囊|[一1](?:个|件|格|槽)|只空|其中', q)):
        if re.search(r'(?:没|未|不|无|没有|不曾).{0,5}(?:佩戴|携带|装备|穿戴|戴|带上|带(?:任何)?饰品)|(?:饰品|装备)(?:栏|槽|格).{0,5}(?:空|没装)|没有佩戴|空着.{0,4}饰品|身上(?:没有|没带|无)(?:任何)?饰品', q):
            rule('no_trinkets', 'equipment', '要求未佩戴任何饰品，不是只空出一槽。')
    if re.search(r'背包|库存|行囊', q) and re.search(r'指定|有无|有没有|是否有|检查|持有|没有|没带', q):
        if not re.search('种类|类别|一类|类型', q):
            rule('has_item_id', 'equipment')
        if not re.search('具体|物品id|道具id', q):
            rule('has_item_type', 'equipment')

    for key, group, note in thresholds(q):
        rule(key, group, note)

    conditional = re.search(r'加成|加伤|变强|增伤|条件|检查|判断|判定|才生效|时.{0,4}生效|生效条件|获得增益|伤害(?:增加|提升|提高|加倍)|(?:增加|提升|提高)伤害|才(?:能|可以)发动|rule', q)
    if conditional and not re.search(r'消除|解除|驱散|施加|移除|无视|取消|造成|概率|附魔|触发|探测|has_buff', q):
        for token, key, group in (('潜行', 'is_stealthed', 'status'), ('燃烧', 'is_burning', 'status'),
                                  ('猩红诅咒|血病', 'is_vampire', 'quirk')):
            if cue := re.search(token, q):
                role = subject_for(q, cue)
                if key == 'is_burning' and re.search('任一|任意|任何|场上有', q):
                    rule('any_is_burning', group)
                elif role == 'target':
                    rule('target_' + key, group)
                elif key != 'is_burning' and role == 'owner':
                    rule(key, group)
        if re.search(r'(?:目标|攻击|打|命中).{0,7}尸体', q):
            rule('is_target_corpse', 'actor')
        if re.search(r'体型|尺寸|size[1-4]', q) and re.search(_UNIT, q):
            rule('monsterSize', 'actor', '检查体型下限，不是单个指定体型。')
        # Entering a state is a point in time, not the state itself.
        if (cue := re.search('死门', q)) and subject_for(q, cue) != 'target':
            if re.search('进入死门|刚进死门', q):
                rule('ondeathsdoorenter', 'stress')
            elif re.search('处于死门|在死门时', q):
                rule('at_deaths_door', 'stress')
    if not re.search(r'附魔|触发|trigger|召唤|冷却|结算顺序|执行顺序', q):
        if re.search(r'动完|行动完|结束|轮末|回合末|计时|持续|扣减|扣时间|(?:少|衰减|扣|减)[一1]层', q):
            if re.search(r'整轮|每轮|每一轮|每个轮次|大回合|轮次结束|轮末|(?:所有|全体|大家).{0,6}(?:动完|行动完|行动结束)', q):
                offer('buff-duration:after_round', 'duration', note='战斗整轮与个人回合分开。')
            elif re.search(r'个人回合|小回合|个人行动|自己行动|每次行动|自己动完', q) and re.search(r'开始|行动前|回合前', q):
                offer('buff-duration:before_turn', 'duration')
            elif re.search(r'个人回合|小回合|个人行动|自己行动|每次行动|自己动完', q):
                offer('buff-duration:after_turn', 'duration')
                offer('buff-duration:round', 'duration')
            elif re.search(r'战斗结束|战斗完成|脱战', q) and re.search(r'计时|持续|扣减|减少|少一层|扣一次|减一', q):
                offer('buff-duration:combat_end', 'duration', note='按战斗结束扣减，不等于立即移除。')
            elif re.search(r'任务|副本|出本', q) and re.search(r'计时|持续|扣减|减少|少一层|扣一次|扣时间', q):
                if re.search('不论|无论|不管|与否|都算|也算', q):
                    event = 'quest_end'
                elif re.search('未完成|没完成|未成功|失败|放弃|撤退', q) and not re.search('成功完成|撤退不|放弃.{0,2}不', q):
                    event = 'quest_not_complete'
                else:
                    event = 'quest_complete' if re.search(r'成功|完成', q) else 'quest_end'
                offer('buff-duration:' + event, 'duration')

    rank = re.search(_POSITION, q)
    launch = rank and re.search(r'发动|施放|释放|启动|使用技能(?!次数)|技能.{0,16}(?:可用|能用|使用(?!次数))|(?:站在|位于).{0,6}才(?:能|可以)攻击|才能用.{0,4}技能', q)
    if launch:
        who = 'skill' if '怪物技能' in q else 'combat_skill'
        offer(f'info-field:{who}:.launch', 'target.initial')
    elif rank and re.search(r'只能(?:打|选|攻击)|只打|可选目标|可攻击范围', q) and not conditional:
        who = 'skill' if '怪物技能' in q else 'combat_skill'
        # Defer a mere premise behind the requested extra target and movement.
        if not re.search(r'同时|另外|额外|还要|也(?:受到|造成|施加)|相邻|身后|击退|拉前', q):
            offer(f'info-field:{who}:.target', 'target.initial')
    elif rank and (conditional or re.search(r'持有者站位|目标站位', q)):
        roles = dict.fromkeys(subject_for(q, cue) for cue in re.finditer(_POSITION, q))
        for role in roles:
            rule('target_in_rank' if role == 'target' else 'in_rank', 'rank', '持有者与目标分开；前后排可能涉及多个站位。')

    # Only a second recipient implies a possible change of target. Distance moved,
    # launch ranks and destination ranks are not additional recipients.
    adjacent = re.search(r'相邻|紧邻|旁边|边上|身边|隔壁|邻位|邻居|(?:身后|后面|前面|身前|前方|后方|两侧)(?:的)?(?:单位|敌人|怪物|队友|英雄|友方|敌方|人)', q)
    fixed = re.search(r'固定.{0,5}(?:号位|格)|(?:不论|无论|不管).{0,12}(?:谁|目标|打哪)', q)
    multiple = re.search(r'大体型|跨格|多格|占.{0,5}(?:两|二|[234])个?(?:站位|位置|格)|size[234]', q)
    attack = re.search(_ATTACK, q)
    # The first recipient must follow the attack, not be its launch position.
    recipients = re.sub(r'(?:推开|击退|拉前|拉近|位移|推|拉)[一二三四1-4]格', '位移', q[attack.end():]) if attack else ''
    ranks = re.findall(_RANK, recipients)
    # A bare push/pull before another ordinal recipient is an action, not a
    # destination or distance. '推第二格' and '推两格' are different requests.
    second_action = re.search(r'(?:另外|另|再|同时|还要|并)(?:把|将)?(?:推|拉)(?=第[一二三四1-4](?:号位|位|格)|[一二三四1-4]号位)', recipients)
    two = (len(ranks) == 2 and not launch
            and (second_action or re.search(r'另外|同时|额外|还要|并且|再对|并对|也(?:被|造成|施加|受到|会|能|有|要)|[，,后].{0,9}(?:击退|拉前|拉近|推开|伤害|治疗|施加)', q))
            and not re.search(r'(?:推|击退|拉|移|换).{0,3}(?:至|到|向|成)', q))
    if re.search(r'(?:不打|不要|不选|排除|不需要|不用|禁止).{0,4}(?:相邻|旁边|邻位)', q):
        adjacent = two = False
    if fixed and rank:
        offer('buff-rule:target_in_rank', 'target.rank', note='这是条件筛选，不是任意重选固定格；先核对调用覆盖范围。')
    elif adjacent or two:
        if two and not adjacent:
            pos = [int(n) if n.isdigit() else '一二三四'.index(n) + 1 for n in ranks[:2]]
            delta = pos[1] - pos[0]
            if abs(delta) == 1 and not multiple:
                target('target_adjacent_' + ('behind' if delta > 0 else 'front'),
                       '仅当两格是相邻的两个独立单位；需要固定格时改查 target.rank。')
            else:
                offer('buff-rule:target_in_rank', 'target.rank', note='不能从格号推出相邻；另核实际目标范围与体型。')
        else:
            # “我想对目标身后的人…” refers to the target, not the speaker.
            prefix = 'performer' if subject_for(q, adjacent) == 'owner' else 'target'
            direction = ('random' if '随机' in q else 'behind' if re.search(r'后方|后面|身后|后侧|后边', q)
                         else 'front' if re.search(r'前方|前面|身前|前侧|前边', q) else '')
            if direction or re.search(r'两侧|两边|左右|前后|所有相邻|全部相邻', q):
                target(prefix + ('_adjacent_' + direction if direction else '_adjacents'),
                       '核对参照物与方向；大体型、空位和首尾边界不能按普通相邻直接推定。')
            else:
                offer('effect:target', 'target.adjacent', note='先分施术者与原目标，再分前方、后方、两侧或随机；见 --discover target.adjacent。')
    elif re.search(r'(?:除|排除).{0,3}(?:自身|自己|施术者).{0,4}(?:其他|全体|队友|友方)|(?:自身|自己|施术者)(?:以外|之外).{0,5}(?:队友|友方)', q):
        target('performer_group_other', '参照施术者，不是排除技能原目标。')
    elif re.search(r'(?:除|排除).{0,4}目标.{0,6}(?:其他|全体|单位|敌人)|目标(?:以外|之外).{0,6}(?:敌人|队友|单位)', q):
        target('target_group_other', '参照原目标所在一侧，不是按施术者选敌我。')
    elif not re.search(r'随机本|生成|召唤|刷新|随机事件|随机怪物组|招募|名册|奇物|怪癖|AI|移动|掉落|随机技能', q, re.I):
        choice = re.search(r'(?:随机(?:找|选择|抽取|指定|挑选)?(?:一|1)?(?:个|只|名|位)?|(?:一|1)(?:只|个|名|位)随机)(英雄|怪物)', q)
        if choice:
            target('target_' + ('hero' if choice[1]=='英雄' else 'enemy') + '_random', '区分英雄／怪物与敌我阵营。')
    shift = re.search(r'(推|拉)[一二三四1-4]格', q)
    direct_move = re.search(r'(?:想|要|需要|如何|怎样|怎么)(?:将|把|让)?(?:敌人|目标|敌方|怪物)?(?:击退|推开|拉前|拉近)(?:目标|敌人|怪物|敌方|[一二三四1-4]格|$)', q)
    movement = fixed or adjacent or two or shift or direct_move or (rank and re.search(r'击退|推到|推至|拉到|拉至', q))
    excluded = re.search(r'(?:不|禁止|排除|无需).{0,4}(?:推拉|击退|推开|拉前|拉近|[推拉][一二三四1-4]格)', q)
    if movement and not excluded:
        verb = second_action[0][-1] if second_action else shift[1] if shift else ''
        destination = re.search(r'(?:推|击退|拉|拉前|推开|拉近)(?:至|到|向)第?' + _RANK, q)
        note = '这是位移终点，不是另选一名受术者。' if destination else ''
        if re.search('击退|推开|推到|推至|推向|后推', q) or verb == '推':
            offer('effect:push', 'target.move', note=note)
        elif re.search('拉前|拉近|拉到|拉至|拉向|前拉', q) or verb == '拉':
            offer('effect:pull', 'target.move', note=note)
    if (re.search(r'检查|检测|探测|判断|判定|是否|有无|存在', q) and re.search(r'指定(?:主类)?buff|某个buff|某种buff|特定buff|指定主类型', q)
            and not re.search(r'目标|敌人|对手|队友|守护|驱散|移除|清除', q)):
        rule('has_buff', 'status', '先核对主类与 amount；不能按任意 Buff ID 检测。')
    if re.search('禁用|禁止使用', q) and '技能' in q and not re.search(r'怪物|冷却|ai|概率', q):
        if re.search(r'技能id|指定id|按照?id', q):
            offer('buff-stat:disable_combat_skill', 'state.mode')
        elif re.search(r'技能属性|效果类型|技能类别|技能所含效果', q):
            offer('buff-stat:disable_combat_skill_attribute', 'stat')
    return list(dict.fromkeys(hints))


# These selectors intentionally search field labels only. They cannot promote an
# incidental mention in examples, logs, an obsolete explanation or a filename.
FAMILIES = {'rule_type': ('buff-rule', 'condition'), 'stat_type': ('buff-stat', 'stat'),
            'duration_type': ('buff-duration', 'duration'), 'effect': ('effect', 'effect')}


# A compact, edition-local inverted index. Only definitions and subtype labels
# supply vocabulary, never sample projects, biographies, examples or full prose.
# Roles, operations and quantities refine a match but are poor standalone labels.
_NEUTRAL = frozenset('''目标 人物 怪物 英雄 队伍 单位 一方 队友 同伴 别人 他人 友方 对方 自身 自己 最终 对应 当前 本次
一个 一种 一次 每个 其他 别的 若干 同时 时机 处于 位于 有无 某个 指定 特定 是否 有没有 如果 哪个 这样 这个 能否 触发 进行
持有 持有者 检查 判断 判定 支持 确认 描述 如何 设置 规定 写法 调用 定义 字段 状态 使用 技能 之后
添加 施加 赋予 受到 效果 获得 造成 改变 修正 增加 提高 减少 降低 调整 生效 激活 条件 只在 只有
时间 持续 施术者 敌人 只对 队员 每场 我要 想要 我想 可以 身上 允许 怎样 多少 发生 时候 希望 类别 类型
限制 属性 数值 数字 基础 附加 参数 表示 实际 正常 每次 存在 机制 怎么 释放 实现 过程 作用 不同 相同 加入
只要 提升 保留 直接 成为 只想 只需 任何 任意 这是 这样的 自己的 全局 规则
原版 官方 新版 旧版 版本 模组 同一 一条 也能 类似 属于 比较 影响'''.split())
_MODIFIERS = frozenset('''固定 比例 加算 乘算 概率 允许 禁止 无法 防止 阻止 清除 取消 产生 重置 指定 增减 无视
加伤 正在 进入 结束 开始 期间 之前 以后 时候 需要 失效 选择 成功 失败 额外 数量 上限 下限 变化 增益 技能
每场 战斗 敌方 友方 我方 施术 攻击 次数 消耗 随机 动画 装备 饰品 职业 事件 个人 剩余'''.split())
# Facets use the same language on both sides. In particular, removing, granting
# and testing a state are different searches even when their nouns are identical.
_FACET_PATTERNS = (
    (r'清除|驱散|消除|治愈', r'施加(?!率)|挂[个上]|赋予|建立', r'禁止|阻止|无法|不让', r'无视'),
    (r'受到|被(?:敌人|对手|怪物|攻击者)?(?:治疗|攻击|暴击)|受术者|受击', r'施术者|施加|发起者|造成'),
    (r'固定|加算', r'比例|倍率|乘算'),
    (r'持续时间|延长|缩短|[少长]时间', r'概率|施加率|更容易|暴击率', r'每跳|每次结算|[\u4e00-\u9fff][^数容]量'),
    (r'未处于|没有|不存在|不在', r'(?<!未)处于|具有|是否有|(?<!不)存在'),
    (r'类型|类别|一类', r'指定 ?id|具体|特定', r'数量|上限'),
    (r'未命中', r'(?<!未)命中'), (r'未完成', r'(?<!未)完成'),
    (r'上限|最大', r'下限|最小'), (r'开始|进入', r'结束'),
    (r'我方|己方', r'敌方|怪物一方'), (r'降低|减少', r'提高|增加'),
    (r'(?<!不)允许|(?<!不)能[^吗，。, ]{1,10}吗|可否|能否', r'禁止|不允许|无法'),
)
_FACETS = tuple(tuple(map(re.compile, group)) for group in _FACET_PATTERNS)
_HOLDER = r'(?:我(?!们|方)|自身|自己|本人|持有者)'
_THIRD = r'(?:[他她它](?![人们]))'
_OTHER = r'(?:别人|他人|其他人|同伴|队友|敌人|对手|怪物|目标|对方)'
_LINK = r'(?:给|为|替|帮|对|向|攻击|打)'


# Distinguish the point of view from the other party. A pronoun can be
# either, but “我想” or “给他” without a pair is not a directional cue.
_ROLES = tuple((re.compile(other + _LINK + owner), re.compile(owner + _LINK + other))
               for owner, other in ((_HOLDER, _OTHER), (_HOLDER, _THIRD), (_THIRD, _OTHER)))


def _facets(text, original=''):
    # Keep the requested operation even when search forms overlap (治愈 vs 治疗).
    both = text + ' ' + original if text != original else text
    facets = [frozenset(i for i, p in enumerate(group) if p.search(both)) for group in _FACETS]
    # An explicit pair beats a bare verb: 别人给我施加 is incoming, not outgoing.
    roles = frozenset(i for pair in _ROLES for i, p in enumerate(pair) if p.search(both))
    if roles:
        facets[1] = roles
    return tuple(facets)


# Split at grammatical boundaries rather than rewarding accidental pairs like
# “在走” in 在走廊, or “的目” before 目标. Preserve stems of compound attributes.
_BOUNDARY = re.compile('|'.join(sorted(_NEUTRAL, key=lambda s: (-len(s), s))) + r'|[的了是为时和向按给令让]|在(?!场)|有(?!效)')


def _grams(text):
    compound = set(re.findall(r'(?:技能|触发|使用)次数|持续时间|行动点|未命中|未完成', text))
    if '使用次数' in compound and '技能' in text:
        compound.add('技能次数')
    text = _BOUNDARY.sub(' ', text)
    # The end of a compound is not an independent concept (流血量 ≠ 血量).
    text = re.sub(r'([\u4e00-\u9fff]{2,})([量率])', r'\1 \2', text)
    return compound | {run[i:i+2] for run in re.findall(r'[\u4e00-\u9fff]{2,}', text) for i in range(len(run)-1)}


def _spellings(text, words):
    return {src for src, normalized in words if src != normalized and src in text}


def _surface(text, normalize):
    text = re.sub(r'(?<![a-z_])buff(?![a-z_])', '增益', text)
    return normalize(text)


# Operators can be shared by coordinated goals. A rejected operation is not
# the same as a negated condition (未命中, 没有…, 不被守护, 不低于…).
_ACTION = r'清除|解除|移除|消除|治愈|施加|赋予|造成|提高|降低|提升|增加|减少|重置|恢复|治疗|回血|延长|缩短|刷新|检查|判断'
_REJECT = re.compile(r'不是|不要|不需要|不想|不用|不使用|不看|无需|不改|排除|不希望|不考虑|'
                     r'(?:不能|别)(?:给|向|对|让|使用)|(?:不|别)(?:能|再)?(?:' + _ACTION + ')')


def _question(text):
    # A-not-A is interrogative. “是不是…” does not reject the next clause,
    # and “有没有…” does not assert that an item or a state is absent.
    return re.sub(r'(是|能|会|要|可|可以|该|应该|需要)不\1', '是否', text.replace('有没有', '是否有'))


def _positive(text):
    """Exclude a rejected alternative, not negative predicates such as 未命中."""
    text = _question(text)
    text = re.sub(r'(?:不是|不要|不需要|不想)[^。；;]{1,40}?(?:而是|改为|改成)', '', text)
    parts = re.split(r'[。？?，,；;]|而是|而(?=不)|但(?:是)?又?', text)
    return ' '.join(s for s in parts if not _REJECT.search(s))


def _labels(load, triggers):
    for kind, family in FAMILIES.values():
        for row in load(TABLES[kind] + '.jsonl'):
            if row.get('retrieval_status') in RETIRED:
                continue
            label = principal(row)
            if not label:
                continue
            category = row.get('category', '')
            yield (row['id'], family, label, category if re.fullmatch(r'[\u4e00-\u9fff]{2,4}', category) else '',
                   tuple(sorted(row.get('subtype_meanings', {}).items())))
    for row in triggers:
        if row.get('retrieval_status') not in RETIRED:
            yield row['id'], 'trigger.buff', principal(row), '', ()


@lru_cache(maxsize=4)
def _lexicon(labels, words):
    """Cache by actual reader content; replaces, withdrawals and other editions take effect immediately."""
    normalize = normalizer(words)
    docs, postings = [], defaultdict(list)
    for ident, family, label, category, subtypes in labels:
        source = search_label(label).casefold()
        base = _surface(source, normalize)
        # A later sentence may corroborate the requested operation, but
        # never provides a posting or a literal-definition match by itself.
        context = ' '.join(normalize(search_label(s)) for s in label.split('。', 2)[:2])
        for sub, name in (('', ''), *subtypes):
            value = normalize(name) if sub else base
            text = f'{value} {base if sub else category}'
            original = name + ' ' + source if sub else source
            terms = _grams(text)
            direct = _spellings(original, words)
            for token in terms:
                postings[token].append(len(docs))
            docs.append((ident, family, value, _facets(text, original), len(terms - _MODIFIERS),
                         sub, name, original, context, direct))
    weights = {t: 1 + log((1 + len(docs))/(1 + len(rows))) for t, rows in postings.items()}
    return docs, postings, weights


def _preference(phrase):
    """A requested role is a preference, not a closed list of valid designs."""
    if re.search('计时|扣减|扣一|扣除|直至|每场.*减|减[少一].*持续时间', phrase):
        return 'duration'
    if re.search('条件|如果|只在|判定|判断|检查|才(?:激活|触发|生效)|加成|是否处于', phrase):
        return 'condition'
    if re.search('属性|加算|乘算|修正|调整|被动|提升|提高|降低|增加|减少|率|更容易|缩短|延长', phrase):
        return 'stat'
    if re.search('清除|驱散|消除|治愈|施加|挂[上个]|赋予|不让|触发|重置|造成|交换|开启|允许|(?:给|让).{0,8}上', phrase):
        return 'effect'
    return ''


def field_scores(query, groups, load, *, triggers=(), recommend=False):
    """Return comparable field scores for directory browsing and free-form questions."""
    words = vocabulary(groups)
    phrase = re.sub(r'\b(?:buff|rule_type|stat_type|duration_type|eff|effect|rule)\b', ' ', query, flags=re.I | re.ASCII)
    phrase = _positive(re.sub(r'\s+', '', phrase.casefold())).strip(' 。？！?!：:')
    if not re.search(r'[\u4e00-\u9fff]{2}', phrase):
        return {}
    docs, postings, weights = _lexicon(tuple(_labels(load, triggers)), words)
    normalize = normalizer(words)
    q = _surface(phrase, normalize)
    preferred = _preference(q) or _preference(phrase)
    facets = _facets(q, phrase)
    terms, direct = _grams(q), _spellings(phrase, words)
    recognized = terms.intersection(lemma for _, lemma in words)
    shared = defaultdict(set)
    for term in sorted(terms):
        for index in postings.get(term, ()):
            shared[index].add(term)
    # A requested change after a scene or an event is more specific than a
    # match on the backdrop alone. Use the same rule for any object or action.
    actions = list(re.finditer(_ACTION + r'|获得|触发|加压|减压', q))
    objective = (_grams(q[actions[-1].start():]) - _MODIFIERS) & postings.keys() if actions else set()
    results = {}
    if triggers and '附魔' in q:
        # Use the actual event headings, including short names such as 攻击
        # that cannot identify a generic field. No trigger-ID translation table.
        for row in triggers:
            event, sep, _ = principal(row).partition('触发')
            event = normalize(event.removesuffix('时'))
            if sep and event in q and len(event) >= 2 and row.get('retrieval_status') not in RETIRED:
                results[row['id']] = 100 * len(event), 'trigger.buff', ''
    # A directory may show related terms. Automatic suggestions should not
    # substitute e.g. strength for duration or removal for application.
    required = {s for s in ('抗性', '施加率', '图标', '动画', '音效', '浮字', '描述', '无视') if s in q}
    if preferred != 'duration' and re.search('延长|缩短|持续时间', q):
        required.add('持续时间')
    # A generic Effect's recipient may be the caster. Only condition labels
    # distinguish the owner from the currently selected target in this way.
    other = re.search(_UNIT, q) and not re.search(r'自己|自身|持有者|施术者', q)
    owner = re.search(r'自己|自身|持有者|施术者', q) and not re.search(_UNIT, q)
    any_actor = re.search('任一|只要有|场上', q)
    for index, hits in shared.items():
        ident, family, label, traits, length, sub, name, original, context, raw = docs[index]
        if recommend:
            if required and not any(s in label or s in context for s in required):
                continue
            if family == 'condition' and not any_actor:
                # Absence of *all* items is a distinct predicate handled by
                # the equipment matcher. One empty slot is not equivalent.
                if re.search('没有.{0,6}任何', label) and not re.search('没有任何|完全没|一个也没', q):
                    continue
                if other and not re.search(r'目标|对方|攻击者|怪物|敌人|场上', label):
                    continue
                if owner and re.match('(?:当前|检查|判定)?目标', label):
                    continue
            if not facets[0] and re.match(r'[^\u4e00-\u9fff]*(?:清除|驱散|消除)', label):
                continue
        needle = q.removeprefix('普通') if sub else q
        literal = needle in label and len(needle) >= 2
        # A subtype must itself match, not just its parent's description.
        if sub and not literal and not (hits & _grams(label)):
            continue
        primary = hits - _MODIFIERS
        if not primary and not (literal and len(needle) >= 4 or len(hits) >= 3):
            continue
        # Keep the original expression as a separate signal. Fragments of
        # a rewritten compound are not new topics (恢复生命 vs 最大生命).
        score = sum(weights[t] * (1 if t in primary else .35) for t in sorted(hits))
        if direct & raw and primary:
            score *= 1.15
        if objective and primary:
            score *= 1.35 if primary & objective else .65
        elif (recommend and not preferred and len(terms) > 4 and len(hits) == 1
              and not (hits & recognized or any(facets))):
            # A single incidental pair in an open prompt is a weak signal.
            # The explicit directory search can still show the full list.
            score *= .6
        # Prefer the most complete match; a special case often mentions
        # the general situation but has extra conditions absent in the query.
        score /= 1 + min(32, length) / 35
        if primary and len(primary) == length:
            score *= 1.3
        if primary and not any(t in original for t in primary):
            score *= .72  # Prefer the literal term over its neighbours.
        if family == preferred:
            score *= 1.6
        elif preferred == 'effect' and family == 'stat':
            score *= .6  # Applying a state vs modifying an attribute of that state.
        if family == 'effect' and '目标' in q and '目标' in label:
            score *= 1.15
        if family == 'condition':
            if any_actor and re.search('场上|任一', label):
                score *= 1.5
            elif (other and '目标' in label) or (owner and '持有' in label):
                score *= 1.3
        for asked, defined in zip(facets, traits):
            if asked and defined:
                score *= 1.35 if asked & defined else .4
        # Literal labels and subtypes beat partial overlap. Never use an
        # incidental example to break an otherwise unresolved tie.
        # A short bare subtype (e.g. a state that also has a resistance and a
        # skill-category tag) must not outrank the state merely by being short.
        alias = sub and '（' + needle + '）' in label
        if literal and (len(needle) >= 3 or alias) and not _BOUNDARY.search(needle):
            score = 10000 + len(needle)
        note = f'副类型 {sub}：{name}' if sub else ''
        if score > results.get(ident, (0,))[0]:
            results[ident] = score, family, note
    return results


def semantic_hints(query, scopes, load, *, triggers=(), alternatives=None):
    # Don't undo an abstention by the structural matcher (absolute instead of
    # proportional HP, missing subject, ambiguous comparisons, etc.). A loose
    # directory search remains available even when no field is suggested.
    if _COMPARE.search(query) and re.search(r'血量|生命|压力|亮度|火光|光照', query) and not list(thresholds(query)):
        return []
    if re.search(r'(?:\d+点.{0,2}(?:生命|血量)|(?:生命|血量).{0,3}\d+点)', query) and not scopes:
        return []
    if triggers and re.search(r'(?:受到|遭到|被).{0,5}攻击', query) and not re.search('受击|命中|击中|闪避', query):
        return []  # The receiver is not the attacker's skill event.
    groups = load(INDEX + '.jsonl')
    scores = field_scores(query, groups, load, triggers=triggers, recommend=True)
    allowed = {FAMILIES[s][1] for s in scopes if s in FAMILIES}
    if triggers:
        allowed = {'trigger.buff'}
    ranked = sorted((-score, ident, family, note) for ident, (score, family, note) in scores.items()
                    if not allowed or family in allowed)
    if not ranked:
        return []
    best = -ranked[0][0]
    # Two neighbouring choices can be compared; don't choose a winner from a
    # crowded label or recommend a field from a weak, isolated match.
    if best < (2.2 if allowed else 3.65):
        return []
    if len(ranked) > 2 and -ranked[2][0] >= best * .94:
        if alternatives is not None:
            alternatives.extend(dict.fromkeys(family for score, _, family, _ in ranked if -score >= best * .94))
        return []
    # With one clear lead, a tie across the remaining slot must not turn
    # alphabetic ID order into a recommendation. All are still discoverable.
    if len(ranked) > 2 and ranked[1][0] == ranked[2][0]:
        ranked = ranked[:1]
    preferred = _preference(query)
    if not scopes and not triggers and preferred in ('condition', 'duration') and not any(
            family == preferred for _, _, family, _ in ranked[:2]):
        if alternatives is not None:
            alternatives.append(preferred)
        return []
    rule_groups = {'buff-rule:'+name: 'condition.'+key for g in groups if g['id']=='condition'
                   for key, group in g['groups'].items() for name in group.get('rules', [])}
    return [(ident, rule_groups.get(ident, family), '', note) for neg, ident, family, note in ranked[:2]
            if -neg >= max(10000 if best >= 10000 else 0, best * .80)]


def conversion_hints(query, load, features):
    """Reuse the selected edition's conversion index for an explicit design gap.

    Ordinary detail questions need not be padded with speculative workarounds.
    A question about new uses can start on either side of the arrow. A request
    for an outcome should match the use, not just mention a common carrier.
    """
    phrase = re.sub(r'\s+', '', query.casefold())
    explore = re.search('什么用|做什么|干什么|用在哪|哪些用途|还能怎么|可以怎么用|迂回', phrase)
    if not explore and not re.search('^(?:想|如何|怎样|怎么)|我想|想要|想做|希望|需要|设法|能否实现|有(?:什么|没有)?办法', phrase):
        return []
    if re.search('不想|不要|不用|不需要|不采用|禁止|排除|不允许|不能用|不使用', phrase):
        return []
    catalog = load(INDEX + '.jsonl')
    groups = next((g.get('groups', {}) for g in catalog if g['id'] == 'convert'), {})
    terms = features(keywords(phrase, normalizer(vocabulary(catalog))))
    properties = {k: v for k, v in terms.items() if k not in _NEUTRAL and k not in _MODIFIERS}
    choices = []
    for key, section in groups.items():
        label = section['label']
        use = label.partition('→')[2]
        if not explore and not (any(alias in phrase for alias in section['aliases']) or score_label(use, '', properties)):
            continue
        score = conversion_score(section, phrase, terms)
        if score >= 8:
            refs = sorted(section['refs'], key=lambda name: name.split('@')[0].rsplit(':', 1)[-1].casefold() not in terms)
            ident, _, value = refs[0].partition('@')
            group = 'convert.' + key
            # The selected ID is a way into the group, not an instruction to use
            # it instead of other participants or the other side of a test.
            alternatives = '、'.join(ref.partition('@')[0] for ref in refs[1:3])
            note = (f"{label}。{section['property']}{section['note']} "
                    + (f'另查 {alternatives}；' if alternatives else '') + f'--discover {group}。')
            choices.append((score, (ident, group, value, note)))
    choices.sort(key=lambda hit: -hit[0])
    if not choices or (len(choices) > 2 and choices[0][0] == choices[2][0]):
        return []
    return [hint for score, hint in choices[:2] if score * 2 >= choices[0][0]]


def _candidate_rows(query, scopes, *, load, features, enchantments, alternatives=None):
    kinds = {FAMILIES[s][0] for s in scopes if s in FAMILIES}
    hints = [h for h in intent_hints(query) if not kinds or h[0].split(':', 1)[0] in kinds]
    method = 'structure'
    if not scopes and not hints:
        hints = conversion_hints(query, load, features)
        method = 'conversion'
    if not hints:
        event_lookup = not scopes and '附魔' in query
        events = enchantments() if event_lookup else ()
        if event_lookup and (not events or re.search('饰品|trigger', query, re.I)):
            return []
        hints = semantic_hints(query, scopes, load, triggers=events, alternatives=alternatives)
        method = 'definition'
    if not hints:
        return []
    found = {}
    for kind in {h[0].split(':', 1)[0] for h in hints}:
        rows = enchantments() if kind == 'buff-trigger' else load(TABLES[kind] + '.jsonl')
        found.update({r['id']: r for r in rows if r.get('retrieval_status') not in RETIRED})
    result = []
    for ident, group, value, note in hints:
        row = found.get(ident)
        if not row or (value and value not in row.get('allowed_values', ())):
            continue  # Never reconstruct a missing field from the name of a candidate.
        core = target_focus(row, [value]) if value else [principal(row)]
        if not core or not core[0]:
            continue
        text = f'候选（{group}）：' + (note if group.startswith('convert.') else ' '.join([*core, note]).strip())
        result.append({'id': ident, 'type': 'candidate', 'candidate_only': True,
                       'match_method': method,
                       'directory': group, 'text': text, 'path': record_path(row),
                       'excerpted': True, **({'value': value} if value else {})})
    return result


# Explicitly independent requirements get one lead each before alternatives.
# Keep a relational query intact (e.g. the attack and its additional target);
# never assume the suggested effects can be combined in-game.
_GOAL_BREAK = re.compile(r'[，,。；;、\n]|然后|同时|并且|而且|但(?:是)?|并(?=' + _ACTION + ')')


def _goals(query):
    parts = []
    coordinated = False
    for part in _GOAL_BREAK.split(query):
        part = part.strip()
        if not part or _REJECT.search(_question(part)):
            continue
        shared = re.search(r'(' + _ACTION + r')([^和与]{2,10})[和与]([^和与]{2,8})$', part)
        if shared and not re.search(_ACTION, shared[3]):
            # Carry the common lead into both lookups (role, event, type).
            lead = part[:shared.end(1)]
            parts.extend((lead + shared[2], lead + shared[3]))
            coordinated = True
        else:
            parts.append(part)
    return (parts if 2 <= len(parts) <= 4 else []), coordinated


def _covers_both(lead, requests, load):
    """A single operator with two objects may have a direct implementation."""
    table = TABLES.get(lead['id'].partition(':')[0])
    if not table or lead['match_method'] != 'definition':
        return False
    source = next((r for r in load(table + '.jsonl') if r['id'] == lead['id']), None)
    if not source:
        return False
    normalize = normalizer(vocabulary(load(INDEX + '.jsonl')))
    left, right = (_grams(normalize(t)) - _MODIFIERS for t in requests)
    label = _grams(normalize(search_label(principal(source))))
    return bool((left - right) & label and (right - left) & label)


def candidate_rows(query, scopes, *, load, features, enchantments, alternatives=None):
    def find(text):
        return _candidate_rows(text, scopes, load=load, features=features, enchantments=enchantments)

    whole = _candidate_rows(query, scopes, load=load, features=features,
                            enchantments=enchantments, alternatives=alternatives)
    if any(r['match_method'] == 'conversion' for r in whole):
        return whole
    parts, coordinated = _goals(query)
    if not parts or re.search(r'不是|而是|改为|改成|不管|无论|不论|还是|或者', query):
        return whole
    primary = {r['id']: r for r in whole if r['match_method'] == 'structure'}
    initial = len(primary)
    if len(primary) >= 3:
        return whole
    requests = []
    for part in parts:
        if not re.search(_ACTION + r'|附魔|才生效|只在|加成|计时', part):
            continue
        # If the clause has its own event qualifier, look up its action
        # separately; a hit/miss condition does not replace the action.
        action = re.split(r'(?<=[后时])(?=' + _ACTION + ')', part, maxsplit=1)
        hits = find(action[-1]) if len(action) > 1 else []
        hits = hits or find(part)
        if not hits or hits[0]['match_method'] == 'conversion':
            continue
        primary.setdefault(hits[0]['id'], hits[0])
        requests.append(action[-1])
    if len(primary) < 2 or len(primary) == initial:
        return whole
    # Splitting is for recall, not a requirement to implement each goal
    # separately. Keep a simpler whole-query lead if its definition actually
    # names distinct concepts from both parts. Do not collapse ordered steps.
    if (coordinated and not initial and len(requests) == 2 and whole
            and whole[0]['id'] not in primary and _covers_both(whole[0], requests, load)):
        primary = {whole[0]['id']: whole[0], **primary}
    return [dict(r, match_method='multi') for r in primary.values()][:3]


# Views select existing text. Never turn an omitted observation or an index link
# into a certainty grade, and never cut the last half of a field constraint.
_EVIDENCE = ('evidence_level', 'evidence', 'status', 'retrieval_status', 'redirect_to', 'sources',
             'source', 'source_refs', 'source_sections', 'source_span', 'also_spans', 'source_rows',
             'source_section', 'example_origin', 'example_tier', 'classification_source', 'save_rule_build', 'save_rule_note',
             'allowed_values_source', 'negative_duration_evidence', 'display_evidence', 'entry_timing_source',
             'workbook_meaning', 'workbook_note', 'snapshot_note', 'requires', 'risk', 'conflicts_with',
             'supersedes', 'historical_claim', 'historical_abstract')
_DETAILS = ('semantics', 'meaning', 'description', 'claim', 'abstract', 'title', 'heading',
            'constraint', 'constraints', 'parameter_type', 'parameter', 'scope', 'scope_notes', 'notes',
            'engine_behavior', 'decrement_event', 'early_removal_factors', 'subtype_meanings',
            'common_errors', 'risk', 'conflicts_with', 'summary', 'intent', 'purpose')
_RISK = re.compile(r'崩溃|黑屏|致命|绝对不得|闪退|卡死|死循环|不可恢复|存档损坏')
_UNCERTAIN = re.compile(r'待测|待核|尚未|未确认|未明确|未实测|未核实|不确定|推测|推断|争议|存在分歧|存在冲突')


def high_risk(text):
    return bool(_RISK.search(text))


def field_warnings(row, summary, parts):
    """Indicate *omitted* hazards/uncertainty without downgrading other conclusions."""
    details = list(parts([row.get(key) for key in _DETAILS]))
    warnings = []
    if any(high_risk(s) for s in details) and not high_risk(summary):
        warnings.append('原条目另有高风险组合或修复记录，请展开核对。')
    if any(_UNCERTAIN.search(s) for s in details) and not _UNCERTAIN.search(summary):
        warnings.append('另有待核或推断项，按原文区分。')
    if row.get('classification_disputes') and '分歧' not in summary:
        warnings.append('分类有分歧，请核对具体副类型。')
    return warnings


def view_warnings(row, texts):
    warnings = []
    status = row.get('retrieval_status') or row.get('status')
    if status in RETIRED:
        warnings.append('历史、已撤回或已替代记录，不作现行依据。' + (' 转至 ' + row['redirect_to'] if row.get('redirect_to') else ''))
    if row.get('summary_drift'):
        warnings.append('摘要对应的原文已变化，核对原节。')
    if row.get('conflicts_with') or row.get('classification_disputes'):
        warnings.append('含冲突、反例或分类分歧；核对原记录，不把被反驳说法当作结论。')
    if any(_RISK.search(s) for s in texts):
        warnings.append('原条目含高风险情形或修复记录，按具体组合与版本核对。')
    if any(_UNCERTAIN.search(s) for s in texts):
        warnings.append('原条目有待核或推断内容，不外推到未验证情形。')
    return warnings


def record_view(row, view, focus, budget, limit, offset, parts):
    """Page small record views without modifying cached records or the full JSON contract."""
    ident = row['id']
    focus = (focus or '').strip()
    rows, seen = [], set()

    def add(label, text):
        text = text.strip()
        if text and text not in seen:
            seen.add(text)
            rows.append({'section': label, 'text': text})

    def fields(names):
        for name in names:
            for text in parts(row.get(name)):
                yield name, text

    path = row.get('doc_path') or row.get('document') or row.get('source_refs') or row.get('path')
    details = list(fields(_DETAILS))
    document = ident.startswith(('mechanic:', 'document:')) and isinstance(row.get('text'), str)
    # The body of a topic or a resolved section may contain a specific conclusion
    # absent from the abstract. Do not flatten a whole document into a single line.
    for key in ('section_text', 'also_sections_text', 'text'):
        if view in ('focus', 'evidence') or not details or document:
            for raw in (row[key] if isinstance(row.get(key), list) else [row.get(key)]):
                if isinstance(raw, str):
                    for n, line in enumerate(raw.splitlines(), 1):
                        if line.strip():
                            label = f'L{n} ' if document and key == 'text' else ''
                            details.append((key, label + line.strip()))
    warnings = view_warnings(row, [s for _, s in details])
    if view == 'evidence':
        for key, text in fields(_EVIDENCE):
            add(key, key + '：' + text)
        for key, text in details:
            if re.search(r'实测|实机|[Bb]uild\s*\d+|迂回表第|证据：|版本核验', text):
                add(key, text)
        if not rows:
            add('source', '该记录未单列证据字段；按 ID 与原文定位复核，不从缺项推断可信度。')
    elif view == 'brief':
        if document:
            # Give navigation for a complete document, not just a title or an
            # isolated code line stripped of its surrounding requirements.
            add('title', row.get('title') or row.get('doc_path') or ident)
            for number, line in enumerate(row['text'].splitlines(), 1):
                if line.startswith(('## ', '### ')):
                    add('heading', f"L{number} {line.lstrip('# ')}")
            details = [(key, text) for key, text in details if key != 'text']
        else:
            add('meaning', principal(row) or (details[0][1] if details else '此记录无简明释义，展开原记录。'))
        for key, text in sorted(details, key=lambda item: (
                0 if _RISK.search(item[1]) else 1 if item[0] in ('constraint','constraints','risk','scope') else
                2 if _UNCERTAIN.search(item[1]) else 3)):
            add(key, text)
        if limit is None:
            limit = 6
    elif view == 'focus':
        # With ASCII input require a whole token: “target” is not “target_group”.
        token = focus.strip('`"').casefold()
        if not token:
            raise ValueError('--focus 需要非空关键词。')
        if ident == 'effect:target' and token in row.get('allowed_values', ()):
            selected = target_focus(row, [token])
            warnings = view_warnings(row, selected)
            for text in selected:
                add('value', text)
        else:
            exact = re.compile(r'(?<![a-z0-9_])' + re.escape(token) + r'(?![a-z0-9_])') if token.isascii() else None

            def matches(text):
                text = text.casefold()
                return bool(exact.search(text)) if exact else token in text

            list_name, values = listed_values(row, focus.strip('`"'))
            if values:
                add(list_name, f"{list_name}：{'、'.join(values)}（收录值；不是任意调用下的生效保证）。")
            for key, text in details:
                if matches(text):
                    add(key, text)
            # Also allow a field of structured metadata to be requested by name.
            if token in row and token not in ('text', 'section_text', 'also_sections_text', 'related'):
                for key, text in fields([token]):
                    add(key, text)
            if not rows:
                raise ValueError(f'{ident} 未命中该局部关键词；检查拼写或使用 --view full 查看原记录。')
            if values:
                for key, text in details:
                    if key in ('constraint', 'constraints'):
                        add(key, text)
            for key, text in details:
                if _RISK.search(text) and key in ('constraint', 'constraints', 'risk'):
                    add(key, text)
    else:
        raise ValueError('未知记录视图：' + view)
    pack = page(rows, budget, limit, offset, ident, candidates=False)
    pack.update(id=ident, view=view, path=path, excerpted=True, warnings=warnings)
    if focus:
        pack['focus'] = focus
    for key in ('evidence_level', 'status', 'retrieval_status', 'redirect_to', 'source_span', 'line', 'related'):
        if row.get(key) is not None:
            pack[key] = row[key]
    return pack
