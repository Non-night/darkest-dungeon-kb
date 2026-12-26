#!/usr/bin/env python3
"""Return a small, deterministic evidence pack for a DD Mod question.

This is intentionally lexical and dependency-driven. The knowledge base has
stable identifiers, so exact fields and route cards are a better first pass than
an unrestricted full-text/vector search.
"""
from __future__ import annotations
from kb_common import KB
from kb_sections import reference_key
import kb_discovery as discovery

import argparse
import hashlib
import json
import re
import sys
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parent.parent
RAG = ROOT / "RAG"


@lru_cache(maxsize=32)
def _load_jsonl_cached(path: str, mtime_ns: int, size: int) -> tuple[dict[str, Any], ...]:
    # Cache only parsed read-only rows; rebuilds invalidate by file stat.
    return tuple(json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip())


def load_jsonl(name: str) -> list[dict[str, Any]]:
    path = RAG / name
    if not path.is_file():
        return []
    stat = path.stat()
    return list(_load_jsonl_cached(str(path), stat.st_mtime_ns, stat.st_size))


def summary_parts(value: Any) -> Iterable[str]:
    """Flatten structured facts, not Python list reprs. Retain numeric zero and false."""
    if isinstance(value, (list, tuple)):
        for item in value:
            yield from summary_parts(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            details = "、".join(summary_parts(item))
            if details:
                yield f"{key}: {details}"
    elif value is not None:
        part = re.sub(r"\s+", " ", str(value)).strip()
        if part:
            yield part


def compact(value: Any, limit: int) -> str:
    parts = dict.fromkeys(summary_parts(value))
    text = ""
    for part in parts:
        if text and not text.endswith(("。", "；", "！", "？")):
            text += "；"
        text += part
    return text if len(text) <= limit else text[: max(0, limit - 1)].rstrip() + "…"


def field_text(value: Any, limit: int) -> str:
    """Keep complete statements; never turn a cut-off qualification into a rule."""
    text = compact(value, sys.maxsize)
    if len(text) <= limit:
        return text
    end = max(text.rfind(mark, 0, limit - 1) for mark in ('。', '！', '？'))
    if end < 0:
        end = text.rfind('；', 0, limit - 1)
    if end < 0:
        return '本项需展开原记录核对完整条件。…'[:limit]
    return text[:end + 1] + '…'


@lru_cache(maxsize=8192)
def identifiers(value: str) -> frozenset[str]:
    return frozenset(re.findall(r"[a-z0-9_]+", value.lower()))


@lru_cache(maxsize=32768)
def canonical_phrase(value: str) -> str:
    return re.sub(r'\s+', '', value).replace('开始时', '开始').replace('结束时', '结束')


def contains(query: str, term: str) -> bool:
    term = term.strip().lower()
    if not term:
        return False
    # ASCII identifiers must be matched as complete tokens.  Without this,
    # the generic Info keyword `.type` matches `stat_type` and `rule_type`.
    bare = term.lstrip(".")
    if re.fullmatch(r"[a-z0-9_]+", bare):
        if bare.isdigit():
            return bool(re.search(rf"(?<![a-z0-9_.]){bare}(?![a-z0-9_%％]|\.\d)", query, re.I))
        return bare in identifiers(query)
    # Chinese/mixed field phrases are often spaced differently by a caller.
    # This is spelling normalization, not semantic equivalence of negations.
    if re.fullmatch(r"\d+%", term):
        return bool(re.search(rf"(?<![a-z0-9_.]){term}", query, re.I))
    return canonical_phrase(term) in canonical_phrase(query)


def ranked(rows: Iterable[dict[str, Any]], score) -> list[tuple[int, dict[str, Any]]]:
    result = [(score(row), row) for row in rows]
    return sorted((item for item in result if item[0] > 0), key=lambda item: (-item[0], str(item[1].get("id", ""))))


def context_contains(query: str, term: str) -> bool:
    # Never veto e.g. "same caster" on the strength of "same cast". Keep the
    # established spelling rules for positive signals and non-ASCII context.
    if term.isascii() and " " in term:
        phrase = r"\s+".join(map(re.escape, term.split()))
        return bool(re.search(rf"(?<![a-z0-9_]){phrase}(?![a-z0-9_])", query, re.I))
    return contains(query, term)


@lru_cache(maxsize=128)
def request_spans(query: str) -> tuple[str, ...]:
    """Keep lists and dotted IDs intact; only scoped gates use these fragments."""
    return tuple(s.strip() for s in re.split(
        r'[。！？!?；;\r\n]+|\.(?=\s|$)|[，,]\s*(?=另(?:问|外|一问)|顺便|再(?:说明|问|讨论)|换个问题)', query
    ) if s.strip())


def scoring_spans(query: str, row: dict[str, Any]) -> Iterable[str]:
    if row.get('match_scope') != 'request':
        yield query
        return
    last = ''
    for span in request_spans(query):
        # A leading frequency can continue the immediately preceding object.
        # Never bridge a bare ordinal to a follow-up about another mechanism.
        yield last + '，' + span if last and re.match(r'^(?:它|该饰品)?每(?:场战斗|场|战)', span) else span
        last = span


def addressable_state(s: str) -> bool:
    """A selectable copy or a creator-qualified operation, not a total or a timer."""
    remove = r'(?:删|清|抽|抹|消耗|消掉|取走|移除|拿走|擦|驱散|解除|收回|撕掉|扣除)'
    copies = re.search(r'(?:[二三四五六七八九十两多几\d]+[份层枚笔]|每[层份枚笔]|(?:其中|那|指定)一[份层])', s)
    if copies and not re.search(r'全清|全部清|所有层|清空全部|不必区分|不需要单独|无需单独', s):
        if (re.search(r'(?:只|单独|点名|指定|选择|分别|各自|按号|逐)[^，,]{0,6}' + remove, s)
                or re.search(remove + r'[^，,]{0,5}(?:指定|选中|其中|对应|第[一二三四五六七八九十\d])', s)
                or re.search(r'(?:填|补)[^，,]{0,7}空(?:位|槽|格)', s)):
            return True
    # "Clear my own debuff" alone does not establish that several sources
    # write to a shared object. Look for marks, authorship, or preserved peers.
    owner = re.search(r'(?:只|仅|单独)(?:能|可)?' + remove + r'[^，,]{0,7}(?:自己|本人|自身|各自|原主)', s)
    if owner and not s.startswith('身上', owner.end()) and re.search(
            r'标记|记号|印记|标志|留痕|留印|来源|(?:下|贴|留|写|施加|种|挂)的|别人那份', s):
        return True
    return bool(re.search(r'敌人|队友|持有者|出手者|来源', s) and re.search(
        r'各一笔|串账|(?:他人|别人|另一人|其他人)的?(?:账|标记|印记|那份)[^，,]{0,8}(?:不动|不变|保留)', s))


def previous_recipient(s: str) -> bool:
    """An identity comparison or a streak reset, not merely a previous action."""
    previous = r'(?:上(?:一(?:个)?|个)?(?:次|手|回合?|击|次行动|个人回合)|前一次|刚才)'
    person = r'(?:目标|对象|敌人|队友|友军|怪物|谁|[人怪])(?!数|量|类型|种类)'
    action = r'(?:打|攻击|击中|选中?|瞄准|治疗|照顾|照料|命中)'
    if re.search(r'(?:换了?(?:目标|人|对象)|目标(?:变了|改变|切换))[^，,]{0,5}(?:清零|中断|重置|重新计|断掉)', s):
        return bool(re.search(r'连续|连击|累计|再[^，,]{1,3}一次|重复命中|重复攻击|每次攻击', s))
    if re.search(previous + r'[^，,]{0,8}' + action + r'(?:过|到|中)?(?:的是?' + person + r'|(?:目标|对象)(?!数|量|类型)|了?谁)', s):
        return True
    if re.search(r'(?:' + previous + r'|上一[\u4e00-\u9fff])[^，,]{1,10}的那(?:只|位|名|个(?:人|敌人|目标|队友|怪))', s):
        return True
    # Comparing recipient identities is not comparing loot, counts, or types.
    return bool(re.search(r'目标|对象|的[人怪]|的(?:队友|敌人|友军|怪物)|' + action, s)
                and re.search(person + r'(?:和|跟|与|同|还是|仍是|就是)(?:自己)?' + previous +
                              r'[^，,]{0,16}(?:一样|相同|同一个|同一人|同一只|没变|那只|那位)', s))


@lru_cache(maxsize=128)
def relation_cues(query: str) -> frozenset[str]:
    """Recognize relationships, not item names. Never expand exact search or evidence text."""
    cues = set()
    for span in request_spans(query):
        s = canonical_phrase(span)
        if addressable_state(s):
            cues.add('addressable-state')
        if previous_recipient(s):
            cues.add('previous-recipient')
            if (re.search(r'各自(?:独立)?记|各记|分别记|各算自己|分开记', s)
                    or ('自己上' in s and re.search(r'(?:两[名个]|多名|不同)(?:同职业)?(?:英雄|施术者|持有者|使用者|攻击者)', query))):
                cues.update(('separate-histories', 'addressable-state'))
    return frozenset(cues)


def relation_match(query: str, row: dict[str, Any]) -> bool:
    return 'match_relation' in row and row['match_relation'] in relation_cues(query)


def match_groups(query: str, row: dict[str, Any]) -> bool:
    """AND of OR groups, with optional, local disambiguation of shared phrases."""
    if not relation_match(query, row) and not all(
            any(contains(query, str(term)) for term in group) for group in row.get("match_groups", [])):
        return False
    # An exception only cancels its own exclusion; it never creates a match.
    for context in row.get("exclude_contexts", ()):
        if (any(context_contains(query, term) for term in context["any"]) and
                not any(context_contains(query, term) for term in context.get("unless", ()))):
            return False
    return True


def route_score(query: str, route: dict[str, Any]) -> int:
    return max((_route_score(span, route) for span in scoring_spans(query, route)), default=0)


def _route_score(query: str, route: dict[str, Any]) -> int:
    if not match_groups(query, route):
        return 0
    score = sum(3 + min(4, len(signal) // 8) for signal in route.get("signals", []) if contains(query, signal))
    if relation_match(query, route):
        score = max(score, 3)
    return score + int(route.get("priority", 0)) if score else 0


def anchor_score(query: str, anchor: dict[str, Any]) -> int:
    return max((_anchor_score(span, anchor) for span in scoring_spans(query, anchor)), default=0)


def _anchor_score(query: str, anchor: dict[str, Any]) -> int:
    if not match_groups(query, anchor):
        return 0
    matched = {canonical_phrase(term.lower()) for term in anchor.get("triggers", [])
               if contains(query, term)}
    # Match an event followed by an action, not a mention anywhere in the query.
    for event in anchor.get('event_terms', ()):
        if contains(query, event) and any(contains(query, event + action) for action in anchor['action_terms']):
            matched.add(event)
    if not matched and not (anchor.get('relation_trigger') and anchor['relation_trigger'] in relation_cues(query)):
        return 0
    if anchor.get('exclude_terms'):
        # A request to omit a secondary task (e.g. “不用写文本”) is not a request for it.
        context = canonical_phrase(query)
        for term in anchor['exclude_terms']:
            if contains(context, term) and contains(re.sub(
                    r'(?:不要|不用|不需要|不必|无需)(?:写|加|改|做|提供)?(?:自定义)?' + re.escape(term),
                    '', context), term):
                return 0
    # A bare schema name is weaker than a complete mechanism or field phrase.
    # Count spelling variants (e.g. spaced and joined) only once.
    score = sum(2 + min(4, len(term) // 8) for term in matched) or 2
    score += max((min(12, len(term) // 4) for term in matched), default=0)
    if matched == {"update"} and "moddingupdate" in canonical_phrase(query):
        return 0
    return score + min(60, int(anchor.get("priority", 0)))


EXCLUDED_MECHANISMS = {
    "零血不死": r"(?:零|0)血不死",
    "size0": r"(?<![a-z0-9_])size[\s-]*0(?![a-z0-9_])|零体积|零体型",
    "ActorDot": r"(?<![a-z0-9_])(?:actordot|actor_dot|ad)(?![a-z0-9_])",
    "群攻": r"群攻|群体攻击|群体技能|对群|(?<![a-z0-9_])aoe(?![a-z0-9_])",
    "反击": r"反击|(?<![a-z0-9_])riposte(?![a-z0-9_])",
    "死亡": r"死亡(?!抗|之门|打击)",
    "守护": r"守护",
    "额外出手": r"额外(?:出手|行动)",
    "附魔": r"附魔",
    "易伤": r"易伤",
}

# Consume *only* recognized nouns joined as a list. An open-ended negative
# clause used to erase unrelated positive requirements further down the line.
_NEGATIVE = re.compile(
    r'(?<![非不])(?:不使用|不能使用|不能用|不允许使用|不允许|不得使用|不用|不要|禁止|禁用|不借助|'
    r'不采用|无需使用|无需|排除|不含|不考虑|不涉及|(?<![有若当如])(?:没有|无))\s*(?:任何|使用|采用|引入)?\s*')
_MECHANISM = re.compile('|'.join(f'(?P<{k}>{v})' for k, v in EXCLUDED_MECHANISMS.items()), re.I)
_LIST_JOIN = re.compile(r'\s*(?:、|和|及|或(?:者)?|以及|与|/)\s*')


def task_constraints(query: str) -> tuple[str, list[str]]:
    """Keep prohibitions visible, but never route a forbidden carrier as requested work."""
    excluded: set[str] = set()
    text = query.lower()
    parts, start = [], 0
    for negative in _NEGATIVE.finditer(text):
        if (negative.group().startswith(('禁', '不能', '不允许')) and
                re.search(r'(?:如何|怎么|能|是否|为什么|能否)\s*$', text[max(0, negative.start()-8):negative.start()])):
            continue
        pos = negative.end()
        names, end = [], pos
        while item := _MECHANISM.match(text, pos):
            names.append(item.lastgroup)
            end = item.end()
            join = _LIST_JOIN.match(text, end)
            if not join:
                break
            pos = join.end()
        if not names or re.match(r'\s*(?:吗|么|呢|[?？]|时|才|就|是否|的情况下才)', text[end:]):
            continue  # questions or conditional mechanics, not simple exclusions
        parts.extend((text[start:negative.start()], ' '))
        excluded.update(names)
        start = end
    return ''.join(parts) + text[start:], sorted(excluded)


_FIELD = re.compile(r"\.(?:<mode_id>_effects|[a-z_][a-z0-9_]*)", re.I)
_DOTTED = re.compile(r"(?<![a-z0-9_.])[a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)+", re.I)


def field_context(query: str) -> str:
    """Mask file names and JSON paths without losing explicit Header.field names.

    This view is for field matching only. Routes still see e.g. chance.code.
    """
    owners = {r["header"].rstrip(":").lower() for r in load_jsonl("info_headers.jsonl")}
    owners.update({"eff", "effect", "effects", "info"})

    def replace(match: re.Match[str]) -> str:
        parts = match[0].lower().split('.')
        if (len(parts) == 2 and parts[0] in owners
                and parts[1] not in {"darkest", "json", "xml", "md", "txt", "png", "loc2"}):
            return match[0]
        return ' ' * len(match[0])

    return _DOTTED.sub(replace, query)


def exact_field_ids(query: str) -> set[str]:
    return {m[0].lower() for m in _FIELD.finditer(field_context(query))}


GENERIC_INFO_FIELDS = {".type"}

# Small, explicit mappings for common user-facing Buff concepts.
BUFF_ALIASES = {
    "精准": {"subtype": "attack_rating"},
    "命中": {"subtype": "attack_rating"},
    "accuracy": {"subtype": "attack_rating"},
    "闪避": {"subtype": "defense_rating"},
    "dodge": {"subtype": "defense_rating"},
    "回合数": {"duration_type": "round"},
    "三回合": {"duration_type": "round"},
    "持续三回合": {"duration_type": "round"},
}


def round_duration_mentioned(query: str) -> bool:
    """Recognize an explicit numeric or labelled round-duration phrase."""
    return bool(re.search(r"(?:持续\s*)?\d+\s*回合", query)) or ("持续" in query and "回合" in query)


def effect_score(query: str, fields: set[str], row: dict[str, Any]) -> int:
    keyword = str(row.get("keyword", "")).lower()
    if keyword in fields:
        return 100
    if fields:
        return 0
    search_terms = row.get("search_terms", [])
    if any(contains(query, str(term)) for term in search_terms):
        return 95
    return 20 if keyword and contains(query, keyword) else 0


def info_score(query: str, fields: set[str], row: dict[str, Any]) -> int:
    keyword = str(row.get("keyword", "")).lower()
    header = str(row.get("header", "")).lower()
    header_hit = bool(header and contains(query, header.rstrip(":")))
    # `.type` is shared by many unrelated Headers.  Require its Header in
    # the query; otherwise an explicit generic field would fan out globally.
    if fields and keyword not in fields:
        return 0
    if keyword in fields and (keyword not in GENERIC_INFO_FIELDS or header_hit):
        score = 90
    elif not fields and "_" in keyword and contains(query, keyword):
        # A named Info field is also a valid exact lookup without its dot.
        score = 85
    else:
        score = 0
    if header_hit and score:
        score += 40
    return score


_SAVE_ID_SCORE = 98
_SAVE_FIELD = (r'(?<![a-z0-9_])(?P<field>rule(?:_type)?|stat(?:_type)?|source|buff_source_type)(?![a-z_])'
               r'|(?P<cn>条件编号|规则|属性|主类|来源|源编号)')
_SAVE_ID = r'(?:数字\s*)?(?:id|编号|号码|编码|号)?'
_SAVE_NUMBER = (r'(?<![a-z0-9_.+%-])(?P<num>\d{1,3})(?![a-z0-9_]|\.\d|\s*[-:：]\s*\d'
                r'|\s*(?:[%％]|级|次|层|点|回合|轮|周|年|月|日|条|rounds?\b|turns?\b))')
_SAVE_TAG = r'(?:存档(?:内|里|中|的)?|读档|数字\s*id|主类\s*id|编号)'
_SAVE_PAIR = re.compile(r'(?:' + _SAVE_FIELD + r')["`”]*\s*(?:的?存档(?:内|里的|中)?\s*)?'
                        r'(?:字段\s*)?' + _SAVE_ID + r'\s*(?:是|为|=|:|：|#|＃)?\s*["`“]*' + _SAVE_NUMBER, re.I)


@lru_cache(maxsize=1024)
def buff_save_ids(query: str) -> tuple[tuple[str, int], ...]:
    """Bind numbers to fields; a table row, Build or rule_data.float isn't an ID."""
    q = query.lower()
    if not (re.search(_SAVE_TAG, q) or re.search(r'(?<![a-z0-9_])(?:rule|stat|source)(?:_type)?["`”]*\s*(?:id|[=:：#]|\d)', q)):
        return ()
    found = []
    more = re.compile(r'\s*(?:、|,|，|/|和|与|及|或|\s+)\s*' + _SAVE_NUMBER)
    for m in _SAVE_PAIR.finditer(q):
        field = m['field'] or m['cn']
        if field in ('来源', '属性', '规则') and not re.search(r'存档|读档|编号|数字\s*id', q):
            continue
        domain = ('rule' if field in ('rule', 'rule_type', '规则', '条件编号') else
                  'source' if field in ('source', 'buff_source_type', '来源', '源编号') else 'stat')
        found.append((domain, int(m['num'])))
        end = m.end()
        while (next_id := more.match(q, end)) is not None:
            found.append((domain, int(next_id['num'])))
            end = next_id.end()
    if not found:
        # Preserve the original default of the unnamed Buff save-ID lookup (stat_type).
        words = identifiers(q)
        if words & {'ruledata_number', 'ruledata_string', 'rule_data', 'duration_type', 'source_guid'}:
            return ()
        domain = ('rule' if words & {'rule', 'rule_type'} or '规则' in q else
                  'source' if words & {'source', 'buff_source_type'} or '来源' in q else 'stat')
        match = re.search(r'(?:存档(?:内|里|中)?\s*' + _SAVE_ID + r'|数字\s*id|主类\s*id)\s*[:：=#]?\s*' + _SAVE_NUMBER, q)
        if match and not re.match(r'/\d{1,2}(?!\d)', q[match.end():]):
            found.append((domain, int(match['num'])))
    return tuple(dict.fromkeys(found))


def source_number_rows(query: str) -> list[dict]:
    """Use the transposed Sasiji table, not the source workbook's display order."""
    ids = [n for kind, n in buff_save_ids(query) if kind == 'source']
    requested = {word for word in identifiers(query) if word.startswith('bsrc_')} if re.search(_SAVE_TAG, query) else set()
    if not ids and not requested:
        return []
    card = next((c for c in load_jsonl('mechanic_cards.jsonl')
                 if c['doc_path'].startswith('Mechanics/15-') and c['heading'] == '基础属性'), None)
    if not card:
        return []
    span = card['source_span']
    pairs = {}
    for line in card['abstract'].splitlines():
        m = re.match(r'^\| (\d+) \| `(bsrc_\w+)` \| ([^|]+) \|', line)
        if m:
            number = int(m[1])
            pairs[number] = f"source: {number} → {m[2]}（{m[3]}）"
            if m[2].lower() in requested and number not in ids:
                ids.append(number)
    numbers = [n for n in ids if n in pairs]
    values = [pairs[n] for n in numbers]
    if not values:
        return []
    return [{'type': 'mechanic_card', 'id': card['id'], 'source_ids': numbers, 'text': '；'.join(values) +
             '。查 Sasiji 表 ID Number 列，这是来源编号，不是 rule 或 stat_type。',
             'path': f"{card['doc_path']}:{span['start_line']}", 'source_span': span}]


def buff_score(query: str, row: dict[str, Any]) -> int:
    score = 0
    for domain, number in buff_save_ids(query):
        if domain != 'source' and row.get('save_rule_id' if domain == 'rule' else 'save_stat_type_id') == number:
            score = _SAVE_ID_SCORE
    for key in ("stat_type", "rule_type", "duration_type"):
        value = str(row.get(key, "")).lower()
        if value and contains(query, value):
            score = max(score, 90)
    subtypes = {str(value).lower() for value in row.get("subtypes", [])}
    if any(sub in identifiers(query) and ("_" in sub or "stat_sub_type" in identifiers(query)) for sub in subtypes):
        score = max(score, 82)
    for alias, selector in BUFF_ALIASES.items():
        alias_hit = alias in query
        if selector.get("duration_type") == "round":
            alias_hit = alias_hit or round_duration_mentioned(query)
        if not alias_hit:
            continue
        if selector.get("subtype") in subtypes:
            score = max(score, 78)
        if selector.get("duration_type") == str(row.get("duration_type", "")).lower():
            score = max(score, 78)
    return score


@lru_cache(maxsize=8192)
def subject(value: str) -> str:
    return reference_key(value)


_DETOUR_NAME = r'(?:迂回(?:表|文档|代码整理|代码表)|detour)[：:#＃]*'
_DETOUR_ITEM = r'(?:第|[#＃])?([px]?)(\d{1,5})(?!\d)条?'
_DETOUR_CONTINUE = re.compile(r'(、|,|，|/|和|及|与|还有|比较|对比|至|到|[-—–~～])' + _DETOUR_ITEM)


def detour_request(query: str) -> tuple[list[dict[str, Any]], bool, list[str]]:
    """Return live mappings, whether this is just a lookup, and location errors."""
    rows = load_jsonl('detour_lookup.jsonl')
    if not rows:
        return [], False, []
    name = subject(query)
    key = re.sub('^' + _DETOUR_NAME, '', name)
    hashes = {hashlib.sha256(t.encode()).hexdigest() for t in (name, key)}
    exact = [r for r in rows if hashes.intersection(r['title_hashes'])]
    if not exact and name != key:  # A short label by itself could be a field or heading.
        exact = [r for r in rows if subject(r['label']) == key]
    if exact:
        return exact, True, []

    # Numeric text outside an explicit locator (skill levels, dates, etc.) is
    # not an entry number. The standalone spelling 第N条 is also accepted.
    bare = not re.search(_DETOUR_NAME, name)
    if bare and not re.fullmatch(r'第\d{1,3}条', name):
        return [], False, []
    locator = re.compile((r'^' if bare else _DETOUR_NAME) + r'(?!20[0-9]{2}[-./年])' + _DETOUR_ITEM)
    references: dict[str, dict[str, Any]] = {}
    notes = []

    def add(mode: str, n: int, last: int | None = None) -> None:
        end = n if last is None else last
        if mode:
            found = [r for r in rows if r[mode][0] <= end and n <= r[mode][1]]
            valid = found and found[0][mode][0] <= n <= end <= found[-1][mode][1]
        else:
            valid = 1 <= n <= end <= len(rows)
            found = rows[n-1:end] if valid else []
        if not valid:
            label = f'{mode}{n}' + (f'–{mode}{end}' if end != n else '')
            notes.append(f'迂回表未收录该定位：{label}。条号为 1–{len(rows)}，P、X 是段号。')
            return
        references.update((r['id'], r) for r in found)

    start = 0
    other = []
    while match := locator.search(name, start):
        other.append(name[start:match.start()])
        start = match.end()
        mode, n = match[1].upper(), int(match[2])
        while more := _DETOUR_CONTINUE.match(name, start):
            separator, column, number = more.groups()
            if separator in ('至', '到', '-', '—', '–', '~', '～'):
                if column and column.upper() != mode:
                    break
                add(mode, n, int(number))
                n = None
            else:
                if n is not None:
                    add(mode, n)
                mode, n = column.upper() or mode, int(number)
            start = more.end()
            if n is None:
                break
        if n is not None:
            add(mode, n)
    if not start:
        return [], False, []
    other.append(name[start:])
    residual = re.sub(r'(?:比较|对比|区别|分别|查询|看看|查一下|[、，,:：和与及请查/])', '', ''.join(other))
    if len(references) > 6:
        notes.append('一次最多展开 6 个条号。其余条号请分组查。')
    return list(references.values())[:6], not residual, notes


def detour_matches(query: str) -> list[dict[str, Any]]:
    return detour_request(query)[0]


def title_rank(query: str, row: dict[str, Any]) -> int:
    """A section title selects that section; an H1 selects its own topic."""
    name = subject(query)
    if len(name) < 2:
        return 0
    path = row.get('source_span', {}).get('heading_path', [])
    if path and name == subject(path[0]):
        return 4
    if name == subject(row.get('heading', '')) or (path and name == subject(path[-1])):
        return 3
    return int(name == subject(row.get('title', '')))


@lru_cache(maxsize=256)
def _query_tokens(query: str) -> frozenset[str]:
    return frozenset(re.findall(r'[a-z_][a-z0-9_]{1,}|[\u4e00-\u9fff]{2,}', query))


def card_score(
    query: str,
    route_ids: set[str],
    row: dict[str, Any],
    preferred_sources: set[str] | None = None,
    semantic_terms: Iterable[str] | None = None,
    source_weights: dict[str, int] | None = None,
) -> int:
    title = str(row.get("title", "")).lower()
    heading = str(row.get("heading", "")).lower()
    doc_path = str(row.get("doc_path", "")).replace("\\", "/").lower()
    path = row.get('source_span', {}).get('heading_path', [])
    if path and path[-1].lower() != heading:
        heading += ' ' + path[-1].lower()
    source_weights = source_weights or {}
    weight = max((value for src, value in source_weights.items() if src in doc_path), default=0)
    intended = weight or any(src in doc_path for src in preferred_sources or ())
    exact_title = title_rank(query, row)
    if not exact_title and (row.get('match_groups') or row.get('exclude_contexts')) and not match_groups(query, row):
        return 0  # An alternative's heading alone need not imply a request for the workaround.
    score = 1000 * exact_title
    if exact_title == 4:
        # A topic heading is often followed directly by subheadings. Prefer its
        # first explanatory paragraph, not an arbitrary later table or example.
        score += max(0, 700 - 6 * row.get('source_span', {}).get('start_line', 500))
    signals = {str(term).lower() for term in row.get('search_terms', []) if contains(query, str(term))}
    score += min(120, 36 * len(signals))
    tokens = _query_tokens(query).union(semantic_terms or ())
    lexical_hits = len(signals)
    for token in tokens:
        if token in heading and contains(heading, token):
            score += 23
            lexical_hits += 1
        elif token in title and token not in {'buff', '饰品', 'trinket', 'effect', '技能', 'skill'} and contains(title, token):
            score += 6
            lexical_hits += 1
    features = retrieval_features(query)
    body = heading + ' ' + str(row.get('abstract', '')).lower()
    # Use complete ASCII identifiers even when the query is not separated from
    # Chinese text. A single distinctive Chinese bigram in a heading (e.g. 零宽)
    # is meaningful; a generic one in the body alone is generally not.
    matches = {term: value for term, value in features.items() if term in body and
               (not term.isascii() or contains(body, term))}
    head = sum(value for term, value in matches.items() if term in heading and
               (not term.isascii() or contains(heading, term)))
    total = max(1, sum(features.values()))
    distinctive = any('_' in t or len(t) >= 4 for t in matches)
    if head or len(matches) >= 2 or distinctive or (matches and len(features) == 1):
        score += int((350 * sum(matches.values()) + 220 * head) / total)
        lexical_hits += 2
    elif not exact_title and not lexical_hits:
        return 0
    if not exact_title and lexical_hits < 2 and not signals and not intended:
        return 0
    if intended:
        # Prefer corroborating routes only as a tiebreaker: a generic route's
        # weak single match should not hide the section with the whole answer.
        score += 38 + min(42, weight)
    if any(r.rsplit(':', 1)[-1].replace('.', '-') in doc_path for r in route_ids):
        score += 10
    if row.get('summary_mode') == 'curated':
        score += 8
    return score


@lru_cache(maxsize=128)
def retrieval_features(query: str) -> dict[str, int]:
    generic = {'effect','buff','skill','queue','true','false','awr','技能','效果','触发','时序','当前','这个','是否','可以','一个'}
    result = {}
    for term in re.findall(r'[a-z_][a-z0-9_]+|\d+%',query.lower()):
        if term not in generic:
            result[term]=8 if '_' in term else 3
    for run in re.findall(r'[\u4e00-\u9fff]+',query):
        for width in (2,3):
            for start in range(len(run)-width+1):
                term=run[start:start+width]
                if term not in generic:
                    result[term]=width
    return result


def query_excerpt(value: Any, query: str, limit: int) -> str:
    """Keep a matching later conclusion visible; exact full text remains expandable."""
    text = str(value or '')
    if len(text) <= limit:
        return compact(text, limit)
    terms = set(re.findall(r'[a-z_][a-z0-9_]+|[\u4e00-\u9fff]{2}', query.lower()))
    chunks = re.split(r'(?<=[。；])|\n\n', text)
    scored = [(sum(len(t) for t in terms if t in chunk.lower() and (not t.isascii() or contains(chunk, t))), index, chunk) for index,chunk in enumerate(chunks)]
    selected = []
    total = 0
    for score,index,chunk in sorted(scored, key=lambda item:(-item[0],item[1])):
        if not score:
            continue
        if total and total+len(chunk)>limit-12:
            continue
        selected.append((index,chunk)); total+=len(chunk)
        if total>=limit-12:
            break
    if not selected:
        return compact(text,limit)
    return compact('…'+' '.join(c for _,c in sorted(selected))+' [摘录；完整条件见原条目]',limit)


def source_fragments(sources: Iterable[Any]) -> set[str]:
    """Return normalized path fragments suitable for mechanic-card matching."""
    fragments: set[str] = set()
    for source in sources:
        if not source:
            continue
        path = str(source).replace("\\", "/").lower().split("#", 1)[0]
        if path.endswith(".md"):
            fragments.add(path)
            fragments.add(path.rsplit("/", 1)[-1])
    return fragments


def effect_summary(row: dict[str, Any], query: str = "") -> str:
    """Lead with meaning; bring the requested target, caller or limitation into view."""
    meanings = list(summary_parts(row.get("semantics")))
    limits = list(summary_parts(row.get("constraints")))
    behavior = list(summary_parts(row.get("engine_behavior")))
    # Avoid crowding out the requested value with e.g. the first 10 target enums.
    extra = retrieval_features(query).copy()
    for term in (row["keyword"].lstrip(".").lower(), "eff", "字段", "参数"):
        extra.pop(term, None)
    selected = []
    for line in [*limits, *behavior, *meanings[1:]]:
        weight = sum(w for t, w in extra.items() if contains(line, t))
        if weight:
            selected.append((weight, line))
    focused = [s for _, s in sorted(selected, key=lambda x: -x[0])]
    priority = []
    if row['id'] == 'effect:target':
        # A field token is not an enum. In '.target target', the second token is.
        tokens = re.findall(r'[a-z0-9_]+', re.sub(r'\.target(?![a-z0-9_])', ' ', query.lower()))
        values = list(dict.fromkeys(x for x in tokens if x in row['allowed_values']))
        priority = discovery.target_focus(row, values)
        if not values:
            for ident, directory, value, note in discovery.intent_hints(query):
                if ident == row['id'] and value:
                    priority[:0] = [f'候选（{directory}）：' + discovery.target_meaning(row, value), note]
        if not values and not focused:
            priority.append('查看完整枚举：--discover target.all。')
    else:
        priority = [line for line in limits if discovery.high_risk(line)]
        # A crash warning can live in engine behavior rather than constraints.
        # Keep the requested value in front of unrelated scenarios, especially
        # when the latter are old observations about a different game version.
        if not priority:
            danger = [line for line in behavior if discovery.high_risk(line)]
            if danger:
                priority = [*focused[:1], *danger[:1]]
    return field_text([meanings[:1], priority, row.get("parameter_type"), focused, limits[:1],
                       behavior[:2], meanings[1:], limits[1:], behavior[2:], row.get("argument_semantics")], 520)


def entry_points(actor: str, budget: int = 6000, max_records: int | None = None) -> dict[str, Any]:
    """Discover literal Info Effect lists; a label is not evidence of event semantics."""
    side = {'hero': '英雄', 'monster': '怪物'}[actor]
    scopes = ('英雄/怪物通用', side + '特有', side + '定义专用')
    headers = {r['header']: r for r in load_jsonl('info_headers.jsonl')}
    if not headers:
        raise ValueError('Missing or empty RAG/info_headers.jsonl')
    records = []
    used = total = 0
    for field in load_jsonl('info_fields.jsonl'):
        key = field['keyword']
        if key not in ('.effect', '.effects') and not key.endswith(('_effects', '_effect_ids')):
            continue
        if '<' in key or key == '.condensed_tooltip_effects':
            continue  # Mode substitution and presentation controls are not literal lists.
        header = field['header']
        if not (headers[header]['scope'].startswith(scopes) and field['scope'].startswith(scopes)):
            continue
        total += 1
        if max_records is not None and len(records) >= max_records:
            continue
        purpose = re.split('[。；]', field['description'], maxsplit=1)[0]
        label = f'{header} {key}  {purpose}'
        if used + len(label) + 1 > budget:
            max_records = len(records)  # Return a prefix; increasing the limit keeps its order.
            continue
        records.append({'id': field['id'], 'type': 'info_field', 'header': header, 'keyword': key,
                        'text': label, 'path': field['doc_path'], 'excerpted': True})
        used += len(label) + 1
    if not total:
        raise ValueError('No matching Info entries; check RAG/info_fields.jsonl and scope labels.')
    return {'actor': actor, 'records': records, 'total_records': total, 'truncated': len(records) < total,
            'used_characters': used, 'budget_characters': budget,
            'next_step': '仅列 Info 固定 Effect 列表候选。用 --query "Header: .字段" 核对适用条件、目标与时序。'}


def enchantment_fields(names: Iterable[str] = (), query: str = '', *, all_rows=False) -> list[dict[str, Any]]:
    """Read only named Buff triggers, not trinket _additional_effects or a release overview."""
    keys = {name for name in names if name.endswith('_additional_effect_ids')}
    doc = 'Buff/buff_schema.md'
    # Only a bare family request expands the group. Keep specific risk queries
    # (e.g. death enchantment + gain_loot) and explicit field lists focused.
    family = canonical_phrase(query) in ('死亡附魔', '被击杀附魔')
    if not (keys or family or all_rows) or not (ROOT / doc).is_file():
        return []
    results = []
    for number, line in enumerate((ROOT / doc).read_text(encoding='utf-8').splitlines(), 1):
        if not line.startswith('|'):
            continue
        cells = line.strip('|').split('|', 1)
        key = cells[0].strip().strip('`')
        in_family = family and key.startswith('was_killed_') and key.endswith('_additional_effect_ids')
        if (key in keys or in_family or (all_rows and key.endswith('_additional_effect_ids'))) and len(cells) == 2:
            results.append({'id': 'buff-trigger:' + key, 'kind': 'buff_trigger', 'keyword': key,
                            'text': cells[1].strip(), 'doc_path': doc, 'line': number})
    return results


def info_summary(row: dict[str, Any]) -> str:
    return field_text([row.get("description"), row.get("parameter"), row.get("scope"), row.get("evidence")], 500)


def discover(name='', focus='', budget=1600, limit=None, offset=0):
    return discovery.discover(name, focus, budget, limit, offset, load=load_jsonl, entries=entry_points,
                              enchantments=lambda: enchantment_fields(all_rows=True), features=retrieval_features)


def buff_summary(row: dict[str, Any], query: str = "") -> str:
    labels = [f"{k}={row[k]}" for k in ("stat_type", "rule_type", "duration_type") if row.get(k)]
    save_lookup = bool(buff_save_ids(query) or re.search(r'存档|读档|编号|(?:rule|stat)(?:_type)?\s*id', query, re.I))
    if save_lookup and row.get('save_rule_id') is not None:
        labels.append(f"存档 rule: {row['save_rule_id']}（打标样本，游戏 Build {row.get('save_rule_build') or '未核实'}）")
        if row.get('save_rule_note'):
            labels.append(row['save_rule_note'])
    if save_lookup and 'stat_type' in row and row.get('save_stat_type_id') is None:
        labels.append('此主类的存档数字 ID 尚未核定')
    semantics = row.get("semantics", [])
    subtypes = row.get("subtypes", [])
    matched = [v for v in subtypes if contains(query, v)]
    subtype_info = []
    if matched:
        meanings = row.get("subtype_meanings", {})
        subtype_info = [f"{key}：{field_text(meanings[key], 180)}" if key in meanings else key for key in matched]
    elif subtypes:
        subtype_info = ["副类型：" + "、".join(subtypes[:4]) + (f"等 {len(subtypes)} 个" if len(subtypes)>4 else "")]
    classification = {k: ("有分歧" if k in row.get("classification_disputes", {}) else
                          row.get("supplemental_amount_classification", {}).get(k, v))
                      for k, v in row.get("raw_amount_classification", {}).items()}
    if isinstance(semantics, str):
        semantics = [semantics]
    return field_text([labels, row.get("meaning"), semantics[:1], subtype_info if matched else [],
                    row.get("constraint"), row.get("constraints"), subtype_info if not matched else [],
                    f"存档 ID {row['save_stat_type_id']}" if row.get('save_stat_type_id') is not None else None,
                    classification, row.get("classification_note"), semantics[1:], row.get("notes"),
                    row.get("engine_behavior")], 700)


_AUDIO_PATH = re.compile(r'(?<![a-z0-9_])(?:event|snapshot|bank):/[a-z0-9_!./-]*(?:\([a-z0-9_]+\))?', re.I)
_AUDIO_GUID = re.compile(r'(?<![0-9a-f])[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}(?![0-9a-f])', re.I)
_AUDIO_BANK = re.compile(r'(?<![a-z0-9_.])(?:[a-z0-9_]+\.)+bank(?![a-z0-9_])', re.I)
_AUDIO_CUE = re.compile(r'音效|音频|声音|旁白|混音快照|\b(?:fmod|bank|guid|audio|guid_override|audio_event)\b', re.I | re.ASCII)


def audio_bank_map(rows):
    return {r['name']:r for r in rows if r['kind'] == 'bank'}


def audio_role_filter(value, words):
    """Restrict name searches to existing paths, never derive a playback call."""
    camp = '扎营' in value or bool(words & {'camp', 'camping'})
    foot = '脚步' in value or bool(words & {'footstep', 'footsteps'})
    if not (camp or foot):
        return None, None
    records = load_jsonl('vanilla_content.jsonl')
    heroes = {r['game_id'] for r in records if r['kind'] == 'hero' and
              any(contains(value, name) for name in [r['game_id'], *r['name_zh'], *r['name_en']])}
    if foot:
        return 'event:/general/party/foot_assets_heroes/', heroes or None
    # The same skill ID can have several definitions with different hero_classes.
    skills = [r for r in records if r['kind'] == 'camping_skill']
    named = {r['game_id'] for r in skills if any(contains(value, name)
             for name in [r['game_id'], *r['name_zh'], *r['name_en']])}
    eligible = {r['game_id'] for r in skills if heroes.intersection(r['definition'].get('hero_classes', []))}
    if heroes:
        return 'event:/camp/skill/', eligible & named if named else eligible
    return 'event:/camp/skill/', named or None


def audio_matches(query: str, *, dedicated=False):
    """Return exact named objects or a Bank and its members. Never invent missing branches."""
    value = query.strip().lower()
    # A template such as event:/char/ally/<class>_<skill> is not a directory query.
    paths = [m[0] for m in _AUDIO_PATH.finditer(value) if not m[0].endswith('/') or value == m[0]]
    if dedicated and value.startswith(('event:/', 'snapshot:/', 'bank:/')):
        paths = [value]  # Unknown paths must not return a shorter valid directory or object.
    elif value.startswith('/') and (dedicated or re.match(r'/(vo|char|camp|props|general|ui|music|ambience|town)/',value)):
        paths = ['event:' + value]
    guids = {s.upper() for s in _AUDIO_GUID.findall(value)}
    files = _AUDIO_BANK.findall(value)
    if not (dedicated or paths or guids or files or _AUDIO_CUE.search(value)):
        return None, []
    rows = load_jsonl('vanilla_audio.jsonl')
    if not rows:
        return None, []
    if paths or guids or files:
        # A literal object takes precedence over a Bank mentioned alongside it.
        prefixes = tuple(p for p in paths if p.endswith('/'))
        matches = [r for r in rows if r['guid'] in guids or r['audio_path'].lower() in paths
                   or r['audio_path'].lower().startswith(prefixes)]
        if not paths and not guids:
            matches = [r for r in rows if r.get('name') in files]
        if not matches and len(guids) == 1:
            for row in rows:
                if row['kind'] == 'bank' and guids.intersection(row.get('unmapped_guids', [])):
                    return row, []
        if len(matches) == 1 and matches[0]['kind'] == 'bank':
            bank = matches[0]
            return bank, [r for r in rows if bank['name'] in r.get('banks', ())]
        return None, matches

    # Name hits are search aids, not a skill -> playback assertion. A query for
    # a missing miss branch must not silently fall back to its normal event.
    tokens = identifiers(value)
    words = tokens - {'event','snapshot','bank','guid','guid_override','audio','audio_event',
                      'fmod','miss','sound','skill','hero','char','item','ally','target'}
    if '旁白' in value or 'narration' in tokens:
        narration = [r for r in rows if any(n['id'].lower() in words for n in r.get('narration', ()))]
        if narration:
            return None, narration
        rows = [r for r in rows if r['audio_path'].startswith('event:/vo/')]
    miss = '未命中' in value or '落空' in value or 'miss' in tokens or '_miss' in value
    interaction = any(t in value for t in ('奇物', '交互', '互动', 'itm_')) or bool(tokens & {'curio', 'interaction'})
    usage = '使用' in value or 'use' in tokens
    role, eligible = audio_role_filter(value, tokens)
    ordinary_items = {r['item_id'] for r in rows if 'item_id' in r and r['audio_path'].startswith('event:/general/items/')}
    scores = []
    for row in rows:
        if row['kind'] == 'bank':
            continue
        path = row['audio_path'].lower()
        leaf = path.rsplit('/', 1)[-1]
        if role and (not path.startswith(role) or (eligible is not None and leaf not in eligible)):
            continue
        item = row.get('item_id')
        if item and leaf.startswith('itm_') != interaction and (interaction or usage or item in ordinary_items):
            continue
        # A bare class name can be the leaf of a footstep asset. Do not let it
        # outrank a full skill name (e.g. "Crusader Smite") in a phrase.
        foot_asset = path.startswith('event:/general/party/foot_assets_heroes/')
        if foot_asset and not role and not leaf.startswith('('):
            continue
        if leaf in words and (dedicated or '_' in leaf or role):
            score = 1000
        elif miss and '_miss' in leaf and leaf.replace('_miss', '', 1) in words:
            score = 1000
        elif item and item in words:
            score = 900
        else:
            terms = {s.lower().rstrip('!！?？。') for s in row.get('labels', [])}
            if item:
                terms = {s.removesuffix(' [任务物品]').removesuffix(' [quest]') for s in terms}
            if '怪物召唤' in canonical_phrase(value):
                terms.discard('召唤')  # Generic trigger, not a request for the skill named 召唤.
            score = sum(len(s) for s in terms if len(s) >= 2 and contains(value, s))
            if dedicated and len(value) >= 3 and value in leaf:
                score += len(value)
            if eligible is not None or (dedicated and role and value in ('脚步','脚步声','脚步音效','扎营','扎营音效')):
                score = max(score, 1)
        if score:
            scores.append((score, row))
    best = max((s for s,_ in scores), default=0)
    hits = [r for s,r in scores if s == best]
    if miss:
        hits = [r for r in hits if '_miss' in r['audio_path'].rsplit('/', 1)[-1]]
    # Only narrow existing monster asset matches; these suffixes are not override ID rules.
    if hits and all(r['audio_path'].startswith('event:/char/enemy/') for r in hits):
        for key, suffix in [('死亡','_vo_death'), ('受伤','_vo_hurt'), ('召唤','_vo_aggro'), ('暴击','_vo_crit')]:
            if key in value and any(r['audio_path'].endswith(suffix) for r in hits):
                hits = [r for r in hits if r['audio_path'].endswith(suffix)]
                break
    return None, hits


def audio_brief(row, banks):
    kind, path, guid = row['kind'], row['audio_path'], row['guid']
    if kind == 'bank':
        refs = '、'.join(f"{r['file']}:{r['line']}" for r in row['load_order'])
        text = (f"{row['name']} · Bank GUID（不是事件 GUID）{{{guid}}}；单机速查范围内 "
                f"{row['event_count']} 个事件、{row['snapshot_count']} 个快照。加载表：{refs}。")
        if row.get('unmapped_guids'):
            text += f"另有 {len(row['unmapped_guids'])} 个 GUID 未配到路径，不计入具名对象。"
        source = 'Reference/vanilla_audio.md | ' + row['file']
    else:
        tag = '事件' if kind == 'event' else '混音快照（不是普通事件，勿作事件 GUID）'
        names = '／'.join(row.get('labels', []))
        locations = []
        for bank in row['banks']:
            scopes = '/'.join(x['scope'] for x in banks[bank]['load_order'])
            locations.append(f'{bank} ({scopes})')
        text = f'{tag} {path} {{{guid}}}；' + '、'.join(locations)
        if names:
            text += '；检索名：' + names
        if len(row['banks']) > 1:
            text += '；列出全部归属，不是要求全部加载'
        if path.startswith('event:/char/enemy/') and path.endswith(('_vo_aggro','_vo_death')):
            text += '；这是可查的源资源，不是据此改写怪物覆盖 event_id 的依据（见专题 33、97）'
        if path == 'event:/temp_beep':
            text += '；仅见于系统主 Bank，教学工程 01_intro 同 GUID 但路径不同'
        if row.get('narration'):
            ref = row['narration'][0]
            ids = '、'.join(dict.fromkeys(n['id'] for n in row['narration']))
            text += f"；旁白配置 {ids} 共 {len(row['narration'])} 处，首处 {ref['file']}:{ref['line']}"
            if ref.get('audio_event'):
                text += '；原配置拼写 ' + ref['audio_event'] + '，仅按大小写对照'
        source = 'Reference/vanilla_audio.tsv:' + str(row['table_line'])
    return {'type':'vanilla_audio', 'id':row['id'], 'text':f"Build {row['game_build']} · {text}", 'path':source}


def audio_page(query: str, budget: int, limit: int, offset: int):
    bank, hits = audio_matches(query, dedicated=True)
    banks = audio_bank_map(load_jsonl('vanilla_audio.jsonl'))
    used, selected = 0, []
    for row in hits[offset:offset+limit]:
        brief = audio_brief(row, banks)
        size = len(brief['text']) + len(brief['path']) + 6
        if used + size > budget:
            break
        used += size
        selected.append(row)
    end = offset + len(selected)
    if not banks:
        note = '缺少可用的 RAG/vanilla_audio.jsonl 音效索引，请先完整重建知识库。'
    elif not hits and bank:
        note = '该 GUID 在此 Bank 中未配到路径，不能据此认定对象类型。'
    elif not hits:
        note = '本体与官方单机 DLC 的具名目录未命中；不代表 Mod 事件无效或运行时一定静音。'
    elif offset >= len(hits):
        note = '偏移已超出查询范围，--offset 从 0 起算。'
    elif end < len(hits):
        note = f'续查请加 --offset {end}。' if selected else '预算不足以显示一条完整记录，请增大 --budget。'
    else:
        note = '已列完。'
    return {'query':query, 'bank':bank, 'total_records':len(hits), 'offset':offset,
            'records':selected, 'truncated':end < len(hits), 'used_characters':used,
            'budget_characters':budget, 'next_step':note,
            'bank_refs':{name:banks[name] for name in sorted({b for r in selected for b in r.get('banks', [])})}}


def vanilla_matches(query: str) -> list[dict[str, Any]]:
    hits = []
    vanilla_rows = load_jsonl("vanilla_content.jsonl")
    # Names shared with ordinary mechanics need an owner, an explicit vanilla
    # request or a standalone name. Otherwise e.g. every set lookup finds Abomination.
    literal = query.lower().strip()
    words = identifiers(literal)
    generic = {"move", "skill", "buff", "stress", "heal", "attack", "pass", "移动", "攻击", "治疗"}
    ambiguous = {"变身", "transform", "supply", "隔离"}
    named = any(s in literal for s in ("原版", "扎营技能", "职业技能", "英雄技能", "憎恶", "畸变", "再补给"))
    known_owners = {r["game_id"] for r in vanilla_rows if r.get("kind") == "hero" and any(
        contains(literal, name) for name in [r["game_id"], *r.get("name_zh", []), *r.get("name_en", []),
                                              *(a["name"] for a in r.get("aliases", []))])}
    if "赏金" in literal:
        known_owners.add("bounty_hunter")
    for row in vanilla_rows:
        aliases = [a["name"] for a in row.get("aliases", [])]
        terms = row.get("name_zh", []) + row.get("name_en", []) + aliases + [row.get("game_id", "")]
        matched = [term for term in terms if len(term) >= 2 and term.lower() not in generic
                   and (term.lower() not in ambiguous or named or literal == term.lower() or row.get("owner") in known_owners)
                   and contains(literal, term)]
        if (row.get("header") == "riposte_skill" and ("反击" in literal or "riposte" in words)
                and row.get("owner") in known_owners):
            matched.append(row["owner"] + "反击")
        if matched:
            score=max(map(len, matched)) - (100 if row.get("lookup_priority")=="low" else 0)
            if any(term.lower()==query.strip().lower() for term in matched): score += 50
            if row.get("kind") in ("character", "party"):
                score += 20
            hits.append((score, row))
    return [row for _, row in sorted(hits, key=lambda x: (-x[0], x[1]["id"]))[:6]]


_FACT_ID = re.compile(r'(?<![a-z0-9_.])f(\d{2,3})(?:\s*[-~—–至～]\s*f?(\d{2,3}))?(?![a-z0-9_])', re.I)


def description_ids(query: str) -> list[str]:
    """F01..F185 are study IDs only in a description context or on their own."""
    matches = list(_FACT_ID.finditer(query))
    if not matches:
        return []
    rest = _FACT_ID.sub('', query)
    if (re.sub(r'[\s,，、：:/；;?？和及与]', '', rest) and
            not (len(matches) > 1 and re.search(r'饰品|模式|触发|折扣|颜色|共用末行|灰态|trigger|gather|visible', rest, re.I)) and
            not re.search(r'描述|字节|词条|后缀|空白行|计时|技能名|占宽|排版|正文|截断|tooltip|buff\s*(?:栏|持续时间)|json-only', rest, re.I)):
        return []
    codes = {}
    for m in matches:
        first, end = int(m[1]), int(m[2] or m[1])
        if 1 <= first <= end <= 185:
            codes.update((f'F{i:02d}', None) for i in range(first, end + 1))
    return list(codes)


def description_excerpt(text: str, codes: list[str], query: str, limit: int) -> str:
    """Keep the observation with its reference, not a bare '(F112, F113)'."""
    if len(text) <= limit:
        return compact(text, limit)
    paragraphs = text.split('\n\n')
    relevant = []
    # Match complete IDs and ranges. F12 must not select F120; a request
    # for F121 should include a paragraph labelled only F120–F123.
    wanted = {int(code[1:]) for code in codes}
    for i, paragraph in enumerate(paragraphs):
        if not any(int(m[1]) <= number <= int(m[2] or m[1]) <= 185
                   for m in _FACT_ID.finditer(paragraph) for number in wanted):
            continue
        relevant.append(i)
        if len(paragraph) < 70 and i + 1 < len(paragraphs):
            relevant.append(i + 1)
    if relevant:
        selected = ' '.join(paragraphs[i] for i in dict.fromkeys(relevant))
        if len(selected) <= limit:
            return compact(selected, limit)
        text = selected
    return query_excerpt(text, _FACT_ID.sub('', query), limit)


def make_pack(query: str, budget: int, max_records: int, include_history: bool = False) -> dict[str, Any]:
    normalized, excluded_mechanisms = task_constraints(query)
    detours, direct_lookup, lookup_notes = detour_request(query)
    fact_ids = description_ids(normalized)
    fact_only = fact_ids and not re.sub(r'[\s,，、：:/；;?？和及与]', '', _FACT_ID.sub('', normalized))
    field_query = field_context(normalized)
    fields = {m[0] for m in _FIELD.finditer(field_query)}
    routes = load_jsonl("agent_routes.jsonl")
    anchors = load_jsonl("agent_anchor_cards.jsonl")
    if not include_history:
        anchors = [r for r in anchors if r.get('retrieval_status') not in ('historical','withdrawn','superseded')]
    anchor_by_id = {str(row["id"]): row for row in anchors}
    selected_routes = [row for _, row in ranked(routes, lambda row: route_score(normalized, row))[:2]]
    audio_bank, audio_hits = audio_matches(normalized)
    if audio_bank or audio_hits:
        audio_route = next((r for r in routes if r['id'] == 'route:audio.integration'), None)
        if audio_route and audio_route not in selected_routes:
            selected_routes = [audio_route, *selected_routes[:1]]
    if not selected_routes:
        selected_routes = [next(row for row in routes if row.get("id") == "route:research-fallback")]

    # Direct trigger matches must precede broad route-required anchors.  Otherwise
    # a route with many generic required checks can consume the six-anchor pack
    # before the exact mechanism requested by the query is returned.
    direct_anchor_ids: list[str] = [
        str(anchor["id"])
        for _, anchor in ranked(anchors, lambda row: anchor_score(normalized, row))
    ]

    def anchors_for(chosen_routes):
        ids = list(direct_anchor_ids)
        for route in chosen_routes:
            conditional = set(route.get('conditional_anchors', ()))
            ids.extend(a for a in route.get('required_anchors', ())
                       if a not in conditional or anchor_score(normalized, anchor_by_id.get(a, {})) > 0)
        # One controlled dependency hop. Always keep direct matches ahead of route defaults.
        # Counting history can also apply to a single target. If AOE was ruled
        # out, don't spend a slot on its indirect dependency; leave the edge
        # discoverable, and never suppress an explicit request (e.g. apply_once).
        skip_dependencies = {'anchor:aoe-repeat'} if '群攻' in excluded_mechanisms else set()
        for ident in list(ids):
            ids.extend(a for a in anchor_by_id.get(ident, {}).get('requires', ()) if a not in skip_dependencies)
        return [anchor_by_id[a] for a in dict.fromkeys(ids) if a in anchor_by_id][:6]

    selected_anchors = anchors_for(selected_routes)

    # An explicit object or Header disambiguates .name, .target, .stun, etc.
    # Preserve the caller's field order. Exact Buff IDs also work without a
    # generic Buff route (e.g. standalone torch_setting or ondeathsdoorenter).
    words = identifiers(normalized)
    field_positions = {term: normalized.find(term) for term in fields}
    typed_buff = {key for key in ("rule_type", "stat_type", "duration_type") if key in words}
    # Dotted keywords are not Headers or independent Buff names. Both bare
    # and dotted forms can occur together in a comparative query.
    bare_text = _FIELD.sub(" ", field_query)
    bare_words = identifiers(bare_text)
    header_index = {r["header"].rstrip(":").lower(): r for r in load_jsonl("info_headers.jsonl")}
    named_headers = {m[1] for m in re.finditer(r"(?<![.a-z0-9_])([a-z_][a-z0-9_]*)\s*[:：]", normalized)
                     if m[1] in header_index}
    headers = named_headers or (set(header_index) & bare_words if not typed_buff else set())
    effect_context = bool(bare_words & {"effect", "eff", "effects"})
    if fields and not headers and not effect_context:
        for name, phrases in (('combat_move_skill', ('移动技能', '官方移动')),
                              ('riposte_skill', ('反击技能', '反击本体')),
                              ('skill', ('怪物技能', '怪物攻击技能')),
                              ('combat_skill', ('英雄技能', '英雄战斗技能'))):
            if any(s in canonical_phrase(normalized) for s in phrases):
                headers = {name}
                break
    # A skill's ranged heal and a flat Effect heal are different grammars.
    if (not headers and not effect_context and '.heal' in fields and
            ('技能' in normalized or any(term in normalized for term in ('区间', '倒写', '倒置', '最小值', '最大值')))):
        headers = {'combat_skill'}
    info_context = bool(headers or "info" in bare_words or "怪物技能" in normalized or "英雄技能" in normalized)
    exact: list[dict[str, Any]] = []
    explicit_ids: set[str] = set()
    field_topics: list[str] = []

    def add_field(kind: str, row: dict, name: str, summary: str, *, direct: bool, priority: int) -> None:
        key = name.lower()
        position = field_positions.get(key, normalized.find(key.lstrip(".")))
        if direct:
            explicit_ids.add(row["id"])
            field_topics.extend(row.get("related_mechanics", []))
        warnings = discovery.field_warnings(row, summary, summary_parts)
        exact.append({"kind": kind, "id": row["id"], "path": row.get("doc_path", "RAG/info_fields.jsonl"),
                      "summary": summary, "warnings": warnings,
                      "order": (not direct, -priority, position if position >= 0 else len(query))})

    # A .<mode_id>_effects template is only relevant to skill Headers. Do not
    # interpret ordinary known Header fields or trigger names as mode IDs.
    info_rows = load_jsonl("info_fields.jsonl")
    known_info = {r["keyword"].lower() for r in info_rows}
    skill_headers = {"combat_skill", "combat_move_skill", "riposte_skill", "skill"}
    info_fields = fields.copy()
    if headers & skill_headers or ".valid_modes" in fields:
        dynamic = [k for k in fields if k.endswith("_effects") and k not in known_info]
        if dynamic:
            info_fields.add(".<mode_id>_effects")
            field_positions[".<mode_id>_effects"] = min(field_positions[k] for k in dynamic)
    info_route_selected = any(row.get("id") == "route:info.definition" for row in selected_routes)
    info_matches = []
    if info_context or info_route_selected or fields or any("_" in w for w in words):
        for row in info_rows:
            header = row["header"].rstrip(":").lower()
            if named_headers and header not in named_headers:
                continue
            score = info_score(field_query, info_fields, row)
            if header in headers and row['keyword'].lower() in info_fields:
                score = max(score, 130)
            elif not headers and score and '技能' in normalized and header in ('combat_skill', 'skill'):
                score += 10 if header == 'combat_skill' else 9
            if not info_fields and header in headers and row["keyword"][1:].lower() in bare_words:
                score = max(score, 125)
            if score:
                info_matches.append((score, row))
        def info_order(pair):
            score, row = pair
            header = row['header'].rstrip(':').lower()
            # If no owner was given, present the normal skill rather than
            # choosing combat_move_skill only because it sorts first.
            position = normalized.find(header) if header in headers else len(normalized)
            return (-score, position, header not in ('combat_skill', 'skill'), row['id'])
        info_matches.sort(key=info_order)
    if not info_matches and not fields and headers:
        for name in sorted(headers, key=normalized.find):
            if name not in named_headers and not ("info" in words or normalized.strip() == name and "_" in name):
                continue
            row = header_index[name]
            head = {**row, "doc_path": row["document"]}
            add_field("info_header", head, name, compact([row["purpose"], row["scope"], row["fields"]], 480),
                      direct=True, priority=3)
    header_fields = {r["keyword"].lower() for _, r in info_matches if r["header"].rstrip(":").lower() in headers}
    save_ids = buff_save_ids(normalized)
    effect_rows = load_jsonl('effect_keywords.jsonl')
    effect_matches = ranked(effect_rows, lambda r: effect_score(field_query, fields, r))
    # Explicit enum lookups should work even for values absent from legacy search_terms.
    # Do not reinterpret a Header's target or a mere mention of “global” in a sentence.
    if not (fields or headers or typed_buff or save_ids):
        target = next((r for r in effect_rows if r['id'] == 'effect:target'), None)
        if target and (normalized.strip() in target['allowed_values'] or
                       (effect_context and bare_words.intersection(target['allowed_values']))):
            effect_matches = [(101, target)] + [(s, r) for s, r in effect_matches if r is not target]
    explicit_effects = {r["keyword"].lower() for score, r in effect_matches if score == 100}
    for score, row in effect_matches[:max(3, len(fields))]:
        key = row["keyword"].lower()
        if (key in header_fields or named_headers) and not effect_context:
            continue
        if not fields and key[1:] in {"skill", "riposte", "tag", "stealth"} and typed_buff and not effect_context:
            continue
        direct = score == 101 or key in fields or ((effect_context or normalized.strip() == key[1:]) and key[1:] in words)
        add_field("effect", row, key, effect_summary(row, normalized), direct=direct, priority=3 if effect_context else 2)
    info_count = 0
    for score, row in info_matches:
        key = row["keyword"].lower()
        header = row["header"].rstrip(":").lower()
        if header not in headers and (key in header_fields or
                (effect_context and key in explicit_effects and not info_context)):
            continue
        direct = key in info_fields or (header in headers and key[1:] in words)
        add_field("info_field", row, key, info_summary(row), direct=direct,
                  priority=4 if header in headers else (3 if info_context else 1))
        info_count += 1
        if info_count >= max(3, len(info_fields), max_records if headers else 0):
            break
    numbered: dict[tuple[str, int], dict[str, Any]] = {}
    # Retain a JSON path's last component (e.g. actor.buff_group.123.rule) only for save lookup.
    buff_query = normalized if save_ids else field_query
    buff_enabled = (bool(save_ids) or any(row.get("id") == "route:buff.create" for row in selected_routes)
                    or bool(typed_buff) or any(term in normalized for term in (
                        "buff", "增益", "存档", "数字 id", "数字id", "默认分类", "正值", "负值", "零值",
                        "增益减益分类", "amount 分类", "amount分类")))
    for file_name, attr in (("buff_stat_types.jsonl", "stat_type"), ("buff_rule_types.jsonl", "rule_type"),
                            ("buff_duration_types.jsonl", "duration_type")):
        aliases = 0
        for score, row in ranked(load_jsonl(file_name), lambda r: buff_score(buff_query, r)):
            name = row[attr].lower()
            standalone = normalized.strip() == name
            literal = name in bare_words and name not in named_headers
            # In the same sentence rule 25 and stat_type 26 can *both* mean riposte.
            # Resolve numeric references before suppressing homonyms of typed names.
            if score == _SAVE_ID_SCORE:
                pair = ('rule', row['save_rule_id']) if attr == 'rule_type' else ('stat', row['save_stat_type_id'])
                numbered[pair] = {'type': 'buff', 'id': row['id'], 'path': row['doc_path'],
                                  'text': buff_summary(row, normalized)}
                field_topics.extend(row.get('related_mechanics', []))
                continue
            if typed_buff and attr not in typed_buff and literal and "_" not in name:
                continue
            if (attr == 'duration_type' and not standalone and not typed_buff
                    and ('buff_source_type' in words or '来源' in normalized or '源类型' in normalized
                         or any(word.startswith('bsrc_') for word in words))
                    and not any(t in normalized for t in ('持续', '计时', '时长', 'duration'))):
                # combat_end, for example, also occurs as an invalid-source fallback.
                continue
            if literal and (buff_enabled or standalone or "_" in name or len(name) >= 9 or "rule" in words):
                direct = bool(standalone or attr in typed_buff or "_" in name or len(name) >= 9
                              or (attr == 'rule_type' and '存档' in normalized and 'rule' in words))
            elif (not literal and attr == "stat_type" and (not typed_buff or attr in typed_buff)
                  and (buff_enabled or 'stat_sub_type' in words or '副类型' in normalized or len(words) == 1)
                  and any(sub.lower() in bare_words and ("_" in sub or "stat_sub_type" in words)
                          for sub in row.get("subtypes", []))):
                direct = False
            elif buff_enabled and score < 90 and aliases < 2:
                direct = False
                aliases += 1
            else:
                continue
            add_field("buff", row, name, buff_summary(row, normalized), direct=direct,
                      priority=4 if attr in typed_buff else 2)
    exact.sort(key=lambda r: r["order"])

    # Exact localization Entry or normalized-format lookup, not broad keyword inventory loading.
    if any(token in normalized for token in ('tooltip_', 'effect_', 'skill_name_', 'clear_guard', 'description_entries')):
        for row in load_jsonl("description_entries.jsonl") if (KB / "RAG/description_entries.jsonl").exists() else []:
            fmt = row["format"]
            if fmt.lower() not in normalized:
                continue
            ev = next((e for e in row["evidence"] if e["tier"] != "local_mod" and e["language"] == "english"), row["evidence"][0])
            exact.append({"kind": "description_entry", "id": row["id"], "path": "RAG/description_entries.jsonl", "summary": compact([fmt, row["status"], {"原版": row["vanilla_present"], "本地 Mod": row["local_mod_present"]}, ev], 600)})
            if sum(x["kind"] == "description_entry" for x in exact) >= 3:
                break

    route_ids = {str(row["id"]) for row in selected_routes}
    preferred_sources = set()
    source_weights: dict[str, int] = {}

    def add_preferred_sources(sources: Iterable[Any], weight: int = 0) -> None:
        for fragment in source_fragments(sources):
            preferred_sources.add(fragment)
            source_weights[fragment] = max(source_weights.get(fragment, 0), weight)

    add_preferred_sources(field_topics, 45)
    for route in selected_routes:
        route_weight = route_score(normalized, route)
        add_preferred_sources(route.get("exact_sources", []), route_weight)
        for condition, target in route.get("expand_when", {}).items():
            # Conditional source expansion must actually match this question.
            if contains(normalized, str(condition)) or target in {a["id"] for a in selected_anchors}:
                add_preferred_sources([target], route_weight)
        for anchor_index, anchor_id in enumerate(route.get("required_anchors", [])):
            required = anchor_by_id.get(anchor_id)
            if required and required in selected_anchors:
                matched_anchor_score = anchor_score(normalized, required)
                # Later required anchors are generally the route's more
                # specific risk check (for example AOE repetition after
                # generic target scope), so let them break shared-source ties
                # only when that specific check is present in this query.
                anchor_weight = (
                    route_weight
                    + 4
                    + matched_anchor_score * 4
                    + (anchor_index * 30 if matched_anchor_score else 0)
                )
                add_preferred_sources(required.get("source_refs", []), anchor_weight)
    for anchor in selected_anchors:
        add_preferred_sources(anchor.get("source_refs", []), anchor_score(normalized, anchor))
    semantic_terms = [
        signal
        for route in selected_routes
        for signal in route.get("signals", [])
    ] + [
        trigger
        for anchor in selected_anchors
        for trigger in anchor.get("triggers", [])
    ]
    semantic_terms = {str(t).lower() for t in semantic_terms if contains(normalized, str(t))}
    cards = []
    seen_sections = set()
    description_facts = []
    if fact_ids:
        for row in load_jsonl('mechanic_cards.jsonl'):
            facts = row.get('description_fact_rank', {})
            if not facts:
                continue
            if len(fact_ids) == 185 and not row.get('description_scope'):
                continue  # The entire study selects its coverage note.
            matched = [(facts[code], i) for i, code in enumerate(fact_ids) if code in facts]
            if matched:
                primary = sum(rank == 0 for rank, _ in matched)
                description_facts.append((-primary, -len(matched), min(matched), row))
        description_facts.sort(key=lambda hit: hit[:3])
    for _, row in ranked(
        [r for r in load_jsonl("mechanic_cards.jsonl") if include_history or
         r.get('retrieval_status') not in ('historical', 'withdrawn', 'superseded')],
        lambda r: card_score(normalized, route_ids, r, preferred_sources, semantic_terms, source_weights),
    ):
        identity = (row['doc_path'], row.get('source_span', {}).get('start_line'))
        if identity in seen_sections:
            continue
        seen_sections.add(identity)
        cards.append(row)
        if len(cards) == 3:
            break
    records: list[dict[str, Any]] = []
    vanilla = []
    # A few base-game nouns also name file formats or common mechanisms. Only
    # disambiguate with an actual competing context, never delete the alias.
    for row in vanilla_matches(query):
        if (row["game_id"] == "atlas" and "地图画册" not in normalized and "饰品" not in normalized
                and (words.intersection({"png", "spine"}) or any(t in normalized for t in ("图片", "空行", "第一行", "第二行", "图集", ".atlas")))):
            continue
        if (row["game_id"] == "snake_scale" and not any(t in normalized for t in ("蛇皮", "蛇鳞", "道具", "原版", "物品"))
                and (words.intersection({"damage_type", "health_damage_blocks"}) or "真伤" in normalized)):
            continue
        if row["game_id"] == "quarantine" and "概率" in normalized and not any(t in normalized for t in ("苦修", "扎营", "quarantine")):
            continue
        refs = "; ".join(f"{s['path']}:{s['line']}" for s in row["source_refs"][:3])
        step_note = ""
        if (s := row.get("footstep")) and any(t in query.lower() for t in ("脚步", "id_index", ".index", "footstep")):
            step_note = f"id_index: .index {s['index']}；脚步标签 {s['tag']}"
            refs += f" | {s['path']}:{s['line']},{s['tag_line']}"
        vanilla.append({"type": "vanilla_content", "id": row["id"], "text": compact([row.get("name_zh"), row.get("name_en"), step_note, row.get("aliases"), row["summary"]], 900), "path": "RAG/vanilla_content.jsonl | " + refs})

    # Task-specific conclusions and exact fields must survive small budgets.
    focused = [anchor for anchor in selected_anchors if anchor['id'] in direct_anchor_ids]
    def append_anchor(anchor: dict[str, Any]) -> None:
        path = compact(anchor.get("source_refs"), 240)
        sections = anchor.get("source_sections", [])
        if sections:
            path += " | 定位: " + "; ".join(str(section) for section in sections)
        records.append({"type": "anchor", "id": anchor["id"], "text": query_excerpt(anchor.get("claim"), normalized, 550), "path": path,
                        "evidence_level":anchor.get('evidence_level'), "requires":anchor.get('requires',[]),
                        "excerpted":len(str(anchor.get('claim',''))) > 550})
    # Mechanism prose outranks weak lexical matches. Dotted fields, typed
    # identifiers and standalone exact lookups still lead in a small budget.
    def append_field(row: dict[str, Any]) -> None:
        records.append({"type": row["kind"], "id": row["id"], "text": row["summary"], "path": row["path"],
                        "excerpted": '…' in row['summary'] or bool(row.get('warnings')),
                        **({'warnings': row['warnings']} if row.get('warnings') else {})})

    def append_card(row: dict[str, Any]) -> None:
        span = row.get('source_span', {})
        abstract = row.get('abstract')
        codes = [code for code in fact_ids if code in row.get('description_fact_rank', {})]
        if codes and span:
            # The exact measurement can be much later than the section intro.
            if row.get('full_characters', 0) > len(abstract or ''):
                lines = (ROOT / row['doc_path']).read_text(encoding='utf-8').splitlines()
                abstract = '\n'.join(lines[span['start_line']:span['end_line']])
            summary = description_excerpt(abstract, codes, normalized, 580)
        else:
            summary = query_excerpt(abstract, normalized, 580)
        if row.get('doc_path') == 'Reference/vanilla_raid_tables.md':
            summary = f"{row['heading']}：{summary}"
        if row.get('summary_drift'):
            summary = '[定制摘要的来源正文已变化；先核对原节] ' + summary
        records.append({"type": "mechanic_card", "id": row['id'], "text": summary,
                        "path": row['doc_path'] + (f":{span['start_line']}" if span else ''),
                        "source_span": span, "also_spans": row.get('also_spans', []),
                        "excerpted": row.get('full_characters', 0) > 580 or len(row['abstract']) > 580})

    if detours:
        # For a comparison, return the main record of each entry before its
        # supplementary records. Only the mapped fields need to be formatted.
        targets = list(dict.fromkeys(t for i in range(max(len(r['targets']) for r in detours))
                                     for r in detours for t in r['targets'][i:i+1]))
        mapped = {r['id']: r for r in load_jsonl('mechanic_cards.jsonl')
                  if r.get('retrieval_status') not in ('historical', 'withdrawn', 'superseded')}
        mapped.update(anchor_by_id)
        for prefix, filename in (('effect:', 'effect_keywords'), ('info-field:', 'info_fields'),
                                 ('buff-stat:', 'buff_stat_types'), ('buff-rule:', 'buff_rule_types'),
                                 ('buff-duration:', 'buff_duration_types')):
            if any(k.startswith(prefix) for k in targets):
                mapped.update({r['id']:r for r in load_jsonl(filename+'.jsonl')})
        for ident in targets:
            row = mapped.get(ident)
            if row is None:
                # A reduced distribution can omit a local-only target.
                continue
            if ident.startswith('anchor:'):
                append_anchor(row)
            elif ident.startswith('mechanic-card:'):
                append_card(row)
            else:
                if ident.startswith('effect:'):
                    kind, text = 'effect', effect_summary(row, normalized)
                elif ident.startswith('info-field:'):
                    kind, text = 'info_field', info_summary(row)
                else:
                    kind, text = 'buff', buff_summary(row, normalized)
                append_field({'id':ident, 'kind':kind, 'summary':text, 'path':row['doc_path'],
                              'warnings': discovery.field_warnings(row, text, summary_parts)})

    lookup_count = len(records)
    if description_facts:
        for _, _, _, card in description_facts[:4]:
            append_card(card)
        if fact_only and not detours:
            lookup_count = len(records)
            direct_lookup = True

    # Respect explicit identifiers first. A complete topic/section title is also
    # deliberate, unlike a weak route or an unrelated vanilla homonym.
    direct_title = cards[0] if cards and title_rank(normalized, cards[0]) else None
    whole_topic = bool(direct_title and title_rank(normalized, direct_title) == 4)
    if whole_topic:
        append_card(direct_title)
    source_rows = source_number_rows(normalized)
    for row in source_rows:
        for n in row['source_ids']:
            numbered['source', n] = row
    missing = []
    for field, n in save_ids:
        hit = numbered.get((field, n))
        if hit is None:
            label = 'stat_type' if field == 'stat' else field
            missing.append(f'{label}: {n}')
        elif hit not in records:  # several sources share one table row in the pack
            records.append(hit)
    if missing:
        note = '、'.join(missing[:8]) + (' 等' if len(missing) > 8 else '')
        lookup_notes.append(f'当前对照表未核定以下存档编号：{note}。不要从相同数字的其他字段或表格行号推算。')
    for row in exact:
        if row["id"] in explicit_ids:
            append_field(row)
    records.extend(r for r in source_rows if r not in records)
    if direct_title and not whole_topic:
        append_card(direct_title)
    # Prefer asset identity to a coincidental skill alias or a tutorial override.
    if audio_bank or audio_hits:
        banks = audio_bank_map(load_jsonl('vanilla_audio.jsonl'))
        if audio_bank:
            records.append(audio_brief(audio_bank, banks))
            if not audio_hits:
                lookup_notes.append('所查 GUID 在该 Bank 未配到对象路径；下面给出的是 Bank 信息，不是事件 GUID。')
        records.extend(audio_brief(row, banks) for row in audio_hits[:4])
        if len(audio_hits) > 4:
            lookup_notes.append(f'原版音频匹配 {len(audio_hits)} 项，摘要至多列前 4 项；用 --audio 按路径、GUID 或 Bank 分页。')
    # An event requested by name is more specific than an incidental character
    # alias. Keep explicit fields, titles and numbered lookups in front of it.
    for anchor in focused:
        if anchor.get('entry_overview'):
            append_anchor(anchor)
    for trigger in sorted(enchantment_fields(words, normalized), key=lambda r: normalized.find(r['keyword'])):
        records.append({'type': trigger['kind'], 'id': trigger['id'], 'text': trigger['text'],
                        'path': f"{trigger['doc_path']}:{trigger['line']}"})
    # Reserve only the dimensions actually present in a behavioral question. Never
    # displace a deliberate lookup, a named trigger or an excluded implementation.
    broad = {'anchor:buff-schema', 'anchor:object-boundary', 'anchor:buff-rule-audit',
             'anchor:path-layout', 'anchor:encoding', 'anchor:timing-layers'}
    def concrete(anchor, minimum=3):
        return anchor.get('match_groups') or anchor.get('risk') or anchor_score(normalized, anchor) >= minimum

    strong_anchor = any(a['id'] not in broad and concrete(a, 8) for a in focused)
    candidates, secondary = [], []
    lexical = False
    if not (records or direct_lookup or detours or fact_ids or fields or headers or explicit_ids or
            save_ids or {'ActorDot', 'size0', '零血不死'}.intersection(excluded_mechanisms) or
            any(r['kind'] == 'description_entry' for r in exact)):
        scopes = typed_buff or ({'rule_type'} if 'rule' in words else {'effect'} if effect_context else set())
        alternatives = []
        candidates = discovery.candidate_rows(normalized, scopes, load=load_jsonl, features=retrieval_features,
                                              enchantments=lambda: enchantment_fields(all_rows=True),
                                              alternatives=alternatives)
        if alternatives and not (candidates or exact or strong_anchor or vanilla):
            choices = '、'.join('--discover ' + f for f in alternatives[:3])
            lookup_notes.append(f'多个字段的释义接近。可用 {choices} 加 --focus 机制词比较，不按表内顺序选定。')
        # A specific mechanic or named vanilla item remains the answer. A
        # definition can still expose its relevant field as a separate lead.
        lexical = bool(candidates and candidates[0]['match_method'] in ('definition','multi'))
        if lexical:
            # An authored term is stronger than a mention in a definition.
            # A short noun alone is not (e.g. an illness vs curing one).
            named = any(score >= 95 and any(len(term) >= 4 and contains(normalized, term)
                        for term in row.get('search_terms', ())) for score, row in effect_matches)
            routed = any(a['id'] not in broad and concrete(a) for a in focused)
            if named and candidates[0]['match_method'] != 'multi':
                candidates = []
            elif strong_anchor or (not scopes and (routed or vanilla)):
                secondary, candidates = candidates[:3], []
        elif strong_anchor:
            candidates = []
        # A topic routed by both its authored gate and its search phrase is a
        # direct hit. A field suggested from the question is only a lead.
        if candidates and cards and cards[0].get('match_groups') and any(
                contains(normalized, s) for s in cards[0].get('search_terms', [])):
            append_card(cards[0])
        records.extend(candidates[:3])
    if candidates:
        # The actor in a behavioral request is not necessarily the file being
        # edited. Don't attach unrelated Info defaults just because the actor
        # is named. Preserve actual Info requests, direct hits and dependencies.
        if not (info_context or exact or any(r['id'].startswith('info-field:') for r in candidates)):
            def actor_only(route):
                if route['id'] != 'route:info.definition':
                    return False
                signals = {s for s in route['signals'] if contains(normalized, s)}
                return bool(signals) and signals <= {'英雄', '怪物'}

            active = [r for r in selected_routes if not actor_only(r)]
            if len(active) != len(selected_routes):
                selected_routes = active or [next(r for r in routes if r['id'] == 'route:research-fallback')]
                route_ids = {r['id'] for r in selected_routes}
                selected_anchors = anchors_for(selected_routes)
        # Bridge a paraphrased Effect action (推第二格 vs 击退) only to an
        # anchor that names AND cites the action. Holding a condition is not
        # a request for every special case mentioning the same Rule.
        hinted_fields = {r['path']: r['id'].rsplit(':', 1)[-1] for r in candidates[:3]
                         if r['id'].startswith('effect:') and not r.get('value')
                         and not r['directory'].startswith('convert.')}
        if hinted_fields and not lexical:
            for anchor in anchors:
                if (anchor not in selected_anchors and not anchor.get('match_groups') and
                        anchor.get('retrieval_status') not in discovery.RETIRED and
                        any(isinstance(path, str) and hinted_fields.get(path) in anchor.get('triggers', [])
                            for path in anchor.get('source_refs', []))):
                    append_anchor(anchor)
                    break
        # A weak alias such as '回合' should not reintroduce the personal timer
        # when the requested clock was explicitly the whole round (or vice versa).
        if any(r['directory'] == 'duration' for r in candidates):
            exact = [r for r in exact if not r['id'].startswith('buff-duration:')]
        # A short common word can also be a skill name. A request by name or ID
        # still keeps the vanilla match; avoid filling a design query with homonyms.
        if not re.search(r'原版|职业|英雄|怪物|饰品名|技能名|道具名|扎营|[「“"《]|[a-z]+_[a-z]+', normalized):
            vanilla = [v for v in vanilla if len(v['text'].split('；')[0]) > 2]
        # Prefer a precise answer to an unrelated section matching e.g. “加成”.
        # Keep cards that share a source with a direct anchor, a search phrase or
        # a located candidate. Required anchors are still evaluated independently.
        docs = {e['to'][len('mechanic:'):] for e in related_records([r['id'] for r in candidates])
                if e['to'].startswith('mechanic:')}
        refs = {str(p).split('#', 1)[0] for a in focused if a['id'] not in broad for p in a.get('source_refs', [])}
        # A relation points at a *topic*, not all of its sections. For example,
        # 同时击 in 同时击退 should not pull in a section about 同时击杀.
        keys = {r.get('value') or r['id'].rsplit(':', 1)[-1] for r in candidates}
        keys.difference_update({'target', '.target', 'skill', 'round'})
        if lexical and route_ids == {'route:research-fallback'}:
            # With no authored route, a shared word like “概率” alone does
            # not justify attaching a different domain's rule. Retain named
            # sources, links, concrete matches and all declared dependencies.
            required = {dep for a in selected_anchors + selected_routes
                        for dep in a.get('requires', []) + a.get('required_anchors', [])}
            paths = {row['path'] for row in candidates}
            unrelated = {a['id'] for a in focused if not concrete(a) and a['id'] not in required
                         and not any(p in paths or Path(p).stem in docs for p in a.get('source_refs', [])
                                     if isinstance(p, str))
                         and not any(contains(a.get('claim', ''), key) for key in keys)}
            focused = [a for a in focused if a['id'] not in unrelated]
            selected_anchors = [a for a in selected_anchors if a['id'] not in unrelated]
        cards = [r for r in cards if any(contains(normalized, s) for s in r.get('search_terms', []))
                 or ((r['doc_path'] in refs or Path(r['doc_path']).stem in docs) and
                     any(contains(r['heading'] + ' ' + r['abstract'], name) for name in keys))]
    records.extend(vanilla)
    # Schema and route cues ("英雄", "目录", "Buff", etc.) still belong
    # in the pack but a matched specific mechanism should not be buried by them.
    # Explicit schema requests should precede snippets that merely contain
    # the same fields. A bare 'Buff' or a lifecycle query stays broad.
    if re.search(r'buff(?:定义)?(?:骨架|结构|模板|格式|必填|必写|必需字段|标准写法|完整定义)|标准buff定义|buff_schema|缺少remove_if_not_active|remove_if_not_active省略',
                 canonical_phrase(normalized)):
        broad.discard('anchor:buff-schema')
    for anchor in focused:
        if anchor['id'] not in broad and not anchor.get('entry_overview') and (not secondary or concrete(anchor)):
            append_anchor(anchor)
    if secondary:
        # Keep specific, directly matched evidence together, without letting
        # generic single-word anchors crowd out the requested dimensions.
        records.extend(secondary)
        for anchor in focused:
            if anchor['id'] not in broad and not anchor.get('entry_overview') and not concrete(anchor):
                append_anchor(anchor)
    for row in exact:
        if row["id"] not in explicit_ids:
            append_field(row)
    for row in cards:
        if row is not direct_title:
            append_card(row)
    for anchor in focused:
        if anchor['id'] in broad:
            append_anchor(anchor)
    for anchor in selected_anchors:
        if anchor not in focused:
            if (candidates and anchor['id'] == 'anchor:evidence' and route_ids == {'route:research-fallback'}
                    and not any(anchor['id'] in a.get('requires', []) for a in focused)):
                continue  # Already in the protocol; a generic fallback is not corroborating evidence.
            append_anchor(anchor)
    for route in selected_routes:
        if candidates and route['id'] == 'route:research-fallback':
            continue
        records.append({"type":"route", "id":route['id'], "text":compact(route.get('intent'),180), "path":"RAG/agent_routes.jsonl"})

    if direct_lookup:
        # Do not pad a pure location request with inferred claims from the
        # words “迂回表” or a coincidental number in a different topic.
        records = records[:lookup_count]
        selected_routes = []
    kept: list[dict[str, Any]] = []
    used = 0
    seen_ids = set()
    for record in records:
        if record['id'] in seen_ids:
            continue
        seen_ids.add(record['id'])
        size = len(record["text"]) + len(record["id"]) + len(record["path"]) + 30
        if len(kept) >= max_records:
            break
        if used + size > budget:
            # Do not silently replace the decisive first record with a shorter
            # generic fallback. Preserve its ID, path and a marked excerpt.
            room = budget - used - size + len(record["text"])
            if (kept and not (record['type'] == 'anchor' and all(k.get('candidate_only') for k in kept))) or room < 80:
                continue
            text = (field_text(record['text'], room) if record['type'] in ('buff','effect','info_field','candidate') or kept
                    else query_excerpt(record['text'], normalized, room))
            # The budget can shorten an already qualified summary a second time.
            # Check its *previous* text as well as any warnings from the source.
            if record['type'] in ('buff', 'effect', 'info_field', 'candidate'):
                warnings = list(record.get('warnings', []))
                warnings.extend(discovery.field_warnings({'meaning': record['text']}, text, summary_parts))
                if warnings:
                    record = dict(record, warnings=list(dict.fromkeys(warnings)))
            record = dict(record, text=text, excerpted=True)
            size = len(record["text"]) + len(record["id"]) + len(record["path"]) + 30
        if record['text'].endswith('…'):
            record = dict(record, excerpted=True)
        kept.append(record)
        used += size
    return {
        "query": query,
        "explicit_fields": sorted(fields),
        "lookup_notes": lookup_notes,
        "detour_references": [{k:r[k] for k in ('id', 'label', 'P', 'X')} for r in detours],
        "excluded_mechanisms": excluded_mechanisms,
        "routes": [row["id"] for row in selected_routes],
        "records": kept,
        "used_characters": used,
        "budget_characters": budget,
        "related":related_records([r['id'] for r in kept], limit=6),
        "next_step":"候选与节选只供定位。用 --record ID --related 核对原文与依赖；缺少命中不等于不能实现。",
    }


def related_records(ids: Iterable[str], limit: int = 12) -> list[dict[str, Any]]:
    selected = set(ids)
    result = []
    seen = set()
    # Required predecessors before optional cross-links; no automatic text load.
    edges = sorted(load_jsonl('agent_relation_edges.jsonl'), key=lambda r:({'requires':0,'source':1,'section_of':2,'see_also':3}.get(r.get('relation'),4),str(r.get('to'))))
    for edge in edges:
        if edge.get('from') in selected and edge.get('to') not in selected:
            key=(edge.get('to'),edge.get('relation'))
            if key not in seen:
                seen.add(key); result.append(edge)
    return result[:limit]


def lookup_record(ident: str, related: bool = False) -> dict[str, Any]:
    if ident.startswith('buff-trigger:'):
        rows = enchantment_fields([ident.removeprefix('buff-trigger:')])
        if not rows:
            raise ValueError('Record not found: ' + ident)
        result = rows[0]
        if related:
            result['related'] = related_records([ident])
        return result
    if re.fullmatch(r'document:.+:(?:paragraphs:\d+|table:\d+:row:\d+)', ident) or ident.startswith('xml:'):
        files = ('document_chunks',)
    elif ident.split(':', 1)[0] in discovery.TABLES:
        files = (discovery.TABLES[ident.split(':', 1)[0]],)
    elif ident.startswith('audio:'):
        files = ('vanilla_audio',)
    elif ident.startswith('detour:'):
        files = ('detour_lookup',)
    elif ident.startswith('workbook:'):
        files = ('workbook_rows',)
    elif ident.startswith('document:'):
        relative = ident.removeprefix('document:')
        path = (ROOT/relative).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError('Document not found: '+ident)
        return {'id':ident,'doc_path':relative,'text':path.read_text(encoding='utf-8'),
                'related':related_records([ident]) if related else []}
    else:
        files = ('agent_anchor_cards', 'mechanic_cards', 'agent_routes', 'effect_keywords', 'info_fields',
                 'buff_stat_types', 'buff_rule_types', 'buff_duration_types', 'mechanics', 'vanilla_content',
                 'info_headers', 'effect_basics', 'description_entries', 'domain_catalog')
    for file in files:
        row = next((r for r in load_jsonl(file+'.jsonl') if r.get('id')==ident),None)
        if row:
            result=dict(row)
            if row.get('source_span'):
                span=row['source_span']
                lines=(ROOT/row['doc_path']).read_text(encoding='utf-8').splitlines()
                result['section_text']='\n'.join(lines[span['start_line']-1:span['end_line']])
                if row.get('also_spans'):
                    result['also_sections_text'] = ['\n'.join(lines[s['start_line']-1:s['end_line']])
                                                    for s in row['also_spans']]
            if related:
                if file == 'vanilla_audio':
                    banks = audio_bank_map(load_jsonl('vanilla_audio.jsonl'))
                    result['related'] = [{'from': ident, 'relation': 'in_bank', 'to': banks[b]['id'],
                                          'file': banks[b]['file'], 'load_order': banks[b]['load_order']}
                                         for b in row.get('banks', [])]
                elif file == 'detour_lookup':
                    result['related'] = [{'from': ident, 'relation': 'current_record', 'to': target}
                                         for target in row['targets']]
                else:
                    result['related'] = related_records([ident])
            return result
    raise ValueError('Record not found: '+ident)


def print_page(pack, as_json):
    if as_json:
        print(json.dumps(pack, ensure_ascii=False, indent=2))
        return
    print(pack['title'] + (f" [{pack['view']}]" if pack.get('view') else ''))
    if pack.get('path'):
        span = pack.get('source_span', {})
        line = span.get('start_line') or pack.get('line')
        print('来源：' + compact(pack['path'], 300) + (f':{line}' if line else ''))
    for key in ('evidence_level', 'status', 'retrieval_status'):
        if pack.get(key):
            print(f'{key}: {pack[key]}')
    for message in pack.get('warnings', []):
        print('注意：' + message)
    if pack['note']:
        print(pack['note'])
    for row in pack['records']:
        print(row['text'])
    for edge in pack.get('related', []):
        print(f"{edge['relation']} → {edge['to']}")
    print(f"匹配 {pack['total_records']} 项，本页 {len(pack['records'])} 项，正文 "
          f"{pack['used_characters']}/{pack['budget_characters']} 字。{pack['next_step']}")


def main() -> None:
    # The desktop shell may decode subprocess output as UTF-8 even when
    # Python inherited a legacy Windows code page.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Return a compact, route-first DD knowledge pack.")
    selector = parser.add_mutually_exclusive_group(required=True)
    selector.add_argument("--query", help="Task summary, preferably with file type and explicit fields.")
    selector.add_argument('--record', help='Expand one stable ID, including exact section and metadata.')
    selector.add_argument('--discover', nargs='?', const='', metavar='CATEGORY',
                          help='列能力目录或一个分组，如 condition.guard、target.adjacent、convert。')
    parser.add_argument('--focus', metavar='TERM', help='按含义过滤目录，或在单条记录中定位枚举、字段或原词。')
    parser.add_argument('--view', choices=('brief', 'focus', 'evidence', 'full'),
                        help='记录视图：要点、局部、证据、完整 JSON。--record 单独使用保留完整 JSON。')
    selector.add_argument('--audio', help='Find FMOD objects by event:/, snapshot:/, directory/, GUID, Bank or name.')
    parser.add_argument('--offset', type=int, default=0, help='Zero-based first item for --audio, --discover or record excerpts.')
    selector.add_argument('--entry-points', choices=('hero', 'monster'),
                          help='List candidate Info Effect fields by actor before selecting a trigger.')
    parser.add_argument('--related', action='store_true', help='Show one-hop relations for --record.')
    parser.add_argument('--include-history', action='store_true', help='Allow historical or withdrawn cards in search.')
    parser.add_argument('--budget', type=int, help='条目正文预算，不含元数据。目录与节选默认 1600；查询默认 6000、最少 800。单用 --record 加预算转要点。')
    parser.add_argument("--max-records", type=int, help="Maximum records (default: 10 for queries, all for entry points).")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args()
    if args.offset < 0 or (args.budget is not None and args.budget < 1) or (args.max_records is not None and args.max_records < 1):
        parser.error('--offset 不能为负；--budget、--max-records 必须为正。')
    if args.focus is not None and (not args.focus.strip() or (args.record is None and args.discover is None)):
        parser.error('--focus 仅用于 --discover 或 --record，且关键词不能为空。')
    if args.view and args.record is None:
        parser.error('--view 仅用于 --record。')
    if args.record is not None and (bool(args.focus) != (args.view == 'focus') and args.view):
        parser.error('--view focus 需要 --focus 词；其他视图不能与 --focus 合用。')
    bounded = args.budget is not None or args.max_records is not None or args.offset
    if args.view == 'full' and bounded:
        parser.error('--view full 不裁剪；请移除预算和分页参数，或改用 --view brief / --focus。')
    if args.related and args.record is None:
        parser.error('--related 仅用于 --record。')
    from kb_update import notify
    notify(ROOT)
    limit = args.max_records
    if args.record is not None or args.discover is not None:
        try:
            if args.record is not None:
                view = args.view or ('focus' if args.focus else 'brief' if bounded else 'full')
                record = lookup_record(args.record, args.related)
                if view == 'full':
                    print(json.dumps(record, ensure_ascii=False, indent=2))
                    return
                pack = discovery.record_view(record, view, args.focus, args.budget or 1600, limit, args.offset, summary_parts)
            else:
                pack = discover(args.discover, args.focus, args.budget or 1600, limit, args.offset)
        except (OSError, ValueError, KeyError) as exc:
            parser.error(str(exc))
        print_page(pack, args.json)
        return
    budget = args.budget or 6000
    if args.audio is not None:
        if not args.audio.strip() or args.offset < 0:
            parser.error('--audio 需要非空检索词，--offset 不得为负。')
        pack = audio_page(args.audio, budget, limit or 10, args.offset)
        if args.json:
            print(json.dumps(pack, ensure_ascii=False, indent=2))
        else:
            if pack['bank']:
                print(audio_brief(pack['bank'], {})['text'])
            for row in pack['records']:
                brief = audio_brief(row, pack['bank_refs'])
                print(f"{brief['text']}  [{brief['path']}]")
            print(f"匹配 {pack['total_records']} 项，本页 {len(pack['records'])} 项。{pack['next_step']}")
        return
    if args.offset:
        parser.error('--offset 仅用于 --audio、--discover 或 --record 节选。')
    if args.entry_points:
        try:
            pack = entry_points(args.entry_points, budget, limit)
        except (OSError, ValueError, KeyError) as exc:
            parser.error(f'Cannot read Info entry points: {exc}')
        if args.json:
            print(json.dumps(pack, ensure_ascii=False, indent=2))
        else:
            for row in pack['records']:
                print(row['text'])
            if pack['truncated']:
                print(f"只列出 {len(pack['records'])}/{pack['total_records']} 项；增大 --budget 或 --max-records。")
            print(pack['next_step'])
        return
    pack = make_pack(args.query, max(800, budget), limit or 10, args.include_history)
    if args.json:
        print(json.dumps(pack, ensure_ascii=False, indent=2))
        return
    print(f"Query: {pack['query']}")
    if pack["explicit_fields"]:
        print("Exact fields: " + ", ".join(pack["explicit_fields"]))
    if pack["excluded_mechanisms"]:
        print("Excluded mechanisms (constraints, not requested implementations): " + ", ".join(pack["excluded_mechanisms"]))
    for ref in pack["detour_references"]:
        p, x = ref['P'], ref['X']
        print(f"迂回表 {ref['id']}　{ref['label']}　P{p[0]}–{p[1]} / X{x[0]}–{x[1]}（条号仅供定位，结论看现行记录）")
    for note in pack["lookup_notes"]:
        print(note)
    if pack["routes"]:
        print("Routes: " + ", ".join(pack["routes"]))
    for record in pack["records"]:
        marker = ' · 节选' if record.get('excerpted') else ''
        print(f"\n[{record['type']}{marker}] {record['id']}\n{record['text']}\nSource: {record['path']}")
        for warning in record.get('warnings', []):
            print('注意：' + warning)
    print(f"\nBudget: {pack['used_characters']}/{pack['budget_characters']} characters")
    if pack['related']:
        print('Related (optional, not loaded): '+ '; '.join(f"{r['relation']} -> {r['to']}" for r in pack['related'][:3])
              + (' … (--record ID --related)' if len(pack['related']) > 3 else ''))
    print(pack["next_step"])


if __name__ == "__main__":
    main()
