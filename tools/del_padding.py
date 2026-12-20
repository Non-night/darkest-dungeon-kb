#!/usr/bin/env python3
"""专题 100 第 11 节：计算无色 DEL 假模式末行的字节预算。只用标准库，不读写游戏文件。"""
from __future__ import annotations

import argparse
import json
from typing import Iterable


# LF + 63B name + LF + 255B effect. The name and (for the first
# of two modes) bridge end with E2 80. The next LF completes a neutral
# U+200A under the documented font / decoder condition. If byte 511 falls
# on either E2 or 80, the last sequence is incomplete. Offsets are 1-based
# from the *end* of the adjusted common body, not the start of the tooltip.
FRAME = 511
MODE = 1 + 63 + 1 + 255
SEAMS = {1: {63, 64}, 2: {63, 64, MODE - 1, MODE, MODE + 63, MODE + 64}}


def plan(common: Iterable[int], visible: str, real_bytes: int, spare: int) -> dict:
    """Find one shared pad, not independent per-level solutions.

    Assumes complete common text, fake modes before actual modes, no extra
    wrappers, a single plain custom item per fake mode, and neutral DEL/U+200A.
    The caller must supply the actual post-format length set and space within
    an existing line. The real body is nonempty and must survive its own cap.
    """
    sizes = sorted(set(common))
    if not sizes or any(type(c) is not int or not 1 <= c <= FRAME for c in sizes):
        raise ValueError('公共正文须给出至少一个 1–511 的整数字节数。')
    width = len(visible.encode('utf-8'))
    if (not 1 <= width <= 61 or '{colour_' in visible or
            any(c in visible for c in ('\x00', '\x7f', '\u200a'))):
        raise ValueError('可见末行须为 1–61 字节的纯文字，不含颜色语法、NUL、DEL 或 U+200A。')
    if type(real_bytes) is not int or real_bytes < 1 or type(spare) is not int or spare < 0:
        raise ValueError('非空真实差分至少 1 字节；已有行的可补字节数不能为负。')
    out = {'scope': '只计算专题 100 第 11 节的条件配方。无解不代表所有写法都无解。',
           'inputs': {'common_sizes': sizes, 'visible_text': visible,
                      'real_bytes': real_bytes, 'spare_existing_line_bytes': spare},
           'feasible_within_this_family': False, 'plan': None}
    if real_bytes > 255:
        return {**out, 'reason': '真实模式差分本身超过了聚合上限 255 字节。'}
    # Both the visible panel label and the real combat body follow one LF.
    upper = min(spare, FRAME - sizes[-1] - 1 - max(width, real_bytes))
    if upper < 0:
        return {**out, 'reason': '公共正文后放不下完整的可见行或战斗差分。'}
    for pad in range(upper + 1):
        count = 1 if sizes[0] + pad + MODE >= FRAME else 2
        if any(FRAME - c - pad in SEAMS[count] for c in sizes):
            continue
        out['feasible_within_this_family'] = True
        out['plan'] = {
            'shared_existing_line_DEL_padding': pad, 'fake_count': count,
            'cases': [{'original_common': c, 'adjusted_common': c + pad,
                       'remaining_combat_bytes': min(255, FRAME - c - pad - 1)} for c in sizes],
            'recipe': {'first_mode_name': f'可见文本 + DEL×{61 - width} + U+200B',
                       'bridge_effect': 'DEL×253 + U+200B' if count == 2 else None,
                       'second_mode_name': 'DEL×61 + U+200B' if count == 2 else None,
                       'last_fake_effect': 'DEL×300'}}
        return out
    return {**out, 'reason': '现有余量内没有同一个补量能让所有长度都避开字节断点。'}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--common', type=int, nargs='+', required=True, help='所有可能的公共正文字节数')
    parser.add_argument('--visible', required=True, help='实际的纯文本末行')
    parser.add_argument('--real-bytes', type=int, required=True, help='最长非空真实模式差分的字节数')
    parser.add_argument('--spare', type=int, required=True, help='在已有行中能共同追加的 DEL 数量上限')
    args = parser.parse_args()
    try:
        result = plan(args.common, args.visible, args.real_bytes, args.spare)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
