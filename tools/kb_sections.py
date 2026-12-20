"""Markdown section locations shared by navigation, querying and retention audit."""
from __future__ import annotations
import hashlib
import re


def reference_key(value: str) -> str:
    # Whitespace/markup is optional in titles, polarity and identifiers are not.
    return re.sub(r"[\s`*]+", "", value.lower()).strip("。？！?!")


def sections(text: str) -> list[dict]:
    lines = text.splitlines()
    headings = []
    fence = None
    for index, line in enumerate(lines):
        match = re.match(r'^\s*(`{3,}|~{3,})', line)
        if match:
            marker = match.group(1)[0]
            fence = None if fence == marker else marker if fence is None else fence
            continue
        if fence:
            continue
        match = re.match(r'^(#{1,6})\s+(.+?)\s*#*$', line)
        if match:
            headings.append((index, len(match.group(1)), match.group(2)))
    result = []
    stack = []
    for pos, (start, level, heading) in enumerate(headings):
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, heading))
        stop = headings[pos + 1][0] if pos + 1 < len(headings) else len(lines)
        body = '\n'.join(lines[start + 1:stop]).strip()
        body = re.sub(r'<!-- KB_IDENTITY_TERMS_V1 -->.*?<!-- /KB_IDENTITY_TERMS_V1 -->', '', body, flags=re.S).strip()
        path = [h for _, h in stack]
        result.append({'heading':heading, 'level':level, 'heading_path':path,
                       'start_line':start + 1, 'end_line':stop, 'text':body,
                       'sha256':hashlib.sha256(body.encode('utf-8')).hexdigest()})
    return result


def excerpt(text: str, limit: int = 700) -> str:
    def snippet(m: re.Match) -> str:
        # A short plain-text formula is itself the claim; hiding it loses the rule.
        language, _, body = m[1].partition('\n')
        body = body.strip()
        if language.strip() == 'text' and len(body) <= 240 and '×' in body:
            return ' ' + body + ' '
        return '[代码见定位章节]'

    prose = re.sub(r'```(.*?)```', snippet, text, flags=re.S)
    prose = re.sub(r'\s+', ' ', prose).strip()
    return prose if len(prose) <= limit else prose[:limit - 1] + '…'


def select_card_sections(card: dict, available: list[dict]) -> list[dict]:
    """Resolve explicit selectors exactly; a presentation title is not a selector."""
    primary = card.get('derive_from_section') or card.get('source_section')
    path = card.get('source_heading_path')
    extra = card.get('also_sections', [])
    if not isinstance(extra, list) or any(not isinstance(h, str) or not h for h in extra):
        raise ValueError(f"Invalid extra selectors: {card['id']}")
    if card.get('source_scope') == 'document':
        if primary or path or extra or card.get('summary_mode') != 'curated':
            raise ValueError(f"Cannot combine a document scope with section selectors: {card['id']}")
        return []
    if path and (not isinstance(path, list) or not all(isinstance(h, str) and h for h in path)):
        raise ValueError(f"Invalid heading path: {card['id']}")
    if card.get('source_section') and 'derive_from_section' in card:
        raise ValueError(f"Conflicting primary section selectors: {card['id']}")
    # Old exact-title selectors still work. A typo must never select the whole document.
    primary = primary or (path[-1] if path else card.get('heading'))
    selected = []
    for pos, name in enumerate([primary, *extra]):
        matches = [s for s in available if s['heading'] == name and
                   (pos or not path or s['heading_path'] == path)]
        if len(matches) != 1 or matches[0] in selected:
            raise ValueError(f"Stale or ambiguous section selector: {card['id']} -> {name!r} ({len(matches)} matches)")
        selected.append(matches[0])
    return selected


def card_fingerprint(selected: list[dict], doc_text: str) -> str:
    if not selected:
        return hashlib.sha256(doc_text.encode('utf-8')).hexdigest()
    if len(selected) == 1:
        return selected[0]['sha256']
    return hashlib.sha256(''.join(s['sha256'] for s in selected).encode('ascii')).hexdigest()


def section_span(section: dict) -> dict:
    return {k: section[k] for k in ('start_line', 'end_line', 'sha256', 'heading_path')}


def derive_abstract(card: dict, section: dict) -> str:
    """Retain the whole table or short evidence excerpt when explicitly requested."""
    mode = card.get('derive_mode', 'excerpt')
    if mode not in ('excerpt', 'full_text'):
        raise ValueError(f"Invalid derivation mode: {card['id']} -> {mode!r}")
    text = section['text'] if mode == 'full_text' else excerpt(section['text'])
    return text or f"章节导航：{section['heading']}，详见子节。"
