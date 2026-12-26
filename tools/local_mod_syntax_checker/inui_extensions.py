"""Detect documented Inui extensions from the current game session."""
from __future__ import annotations

from collections.abc import Iterable, Iterator
import json
import os
from pathlib import Path
import re
import subprocess


EXTENSIONS = ("buff_icon", "custom_type_effects", "dd_immune", "hero_level_cap", "level_up_buff", "hero_aura")
AURA_FIELDS = {".living_other_enemy_buffs", ".living_hero_buff_instance_ids"}
LEVEL_UP_BUFF_FIELDS = {".id", ".level", ".source", ".sourcedata", ".stack"}
INFO_FIELD = re.compile(r"\.[a-zA-Z_][a-zA-Z0-9_]*\Z")
INSTALL_FAILURE = re.compile(
    r"\[(?:FAIL|ERROR|FATAL)\]|incompatible game version|\bnot (?:installed|patching|enabled)\b|"
    r"\b(?:installation|install|patch|hook) failed\b|\bfailed to (?:install|patch|enable)\b|"
    r"\bno (?:level_up_buff blocks|hero aura parameters) found\b|"
    r"\b(?:plugin|hooks?|hero[_ ]aura) (?:is |are )?disabled\b|"
    r"(?:^|\])[ \t]*(?:failed|disabled|error)[ \t]*(?:\r?$|:)", re.I | re.M,
)
_STATUS = re.compile(
    r"\b(?P<key>disabled|fail(?:ed|ures?)?|errors?|enabled|installed|success|active|writeback)"
    r"[ \t]*=[ \t]*(?P<value>[^\s,;\]\)]*)", re.I,
)
_POSITIVE_FLAGS = {"enabled", "installed", "success", "active", "writeback"}
IMMUNITIES = {"kill", "control", "capture"}
LEGACY_IMMUNE = re.compile(r"^[ \t]*//[ \t]*DD_IMMUNE:", re.I)
TYPE_FIELD = re.compile(r"(.*)_type_additional_effect(?:_ids|s)\Z")
JSON_STRING_OR_COMMENT = re.compile(r'"(?:[^"\\]|\\.)*"|//[^\r\n]*|/\*.*?\*/', re.S)

# Match complete log records, not a quoted example, a warning, or a split message.
_PREFIX = re.compile(r"^(?:\[\d{1,4}[-/:. 0-9]+\]\s*)?(?:\[(?:INFO|DEBUG|TRACE)\]\s*)?", re.I)
_OFFSET = r"\+(?:0[xX])?[0-9a-fA-F]+"
_INSTALL_DETAIL = rf"(?:[A-Za-z_]\w*\s+{_OFFSET}|[A-Za-z_]\w*=(?:0x[0-9a-fA-F]+|[0-9]+)|{_OFFSET})"
_SUCCESS = {
    "buff_icon": re.compile(r"All hooks installed and enabled successfully\."),
    "custom_type_effects": re.compile(rf"CollectEffects detour installed at {_OFFSET}"),
    "dd_immune": re.compile(r"\[DIAG\] immune detour hit:\s+mask=0x[0-9a-fA-F]+\s+swap=(?:[01]|true|false)"),
    "level_up_buff": re.compile(rf"installed:\s+(?:(?!(?:rules|classes)=){_INSTALL_DETAIL},?\s+)*"
                                r"rules=[1-9][0-9]*\s+classes=[1-9][0-9]*"),
    "hero_aura": re.compile(rf"installed:\s+apply\s+{_OFFSET}(?:,?\s+{_INSTALL_DETAIL})*"),
}


def confirmed_log(name: str, text: str) -> bool:
    if INSTALL_FAILURE.search(text):
        return False
    # A contradictory status anywhere in this session vetoes a success line.
    # Only unambiguous zero/one or booleans count, including padded/hex forms.
    for flag in _STATUS.finditer(text):
        expect_on = flag['key'].casefold() in _POSITIVE_FLAGS
        valid = r"true|(?:0x)?0*1" if expect_on else r"false|(?:0x)?0+"
        if not re.fullmatch(valid, flag['value'], re.I):
            return False
    pattern = _SUCCESS.get(name)
    for line in text.splitlines():
        message = _PREFIX.sub("", line.strip(), count=1)
        if re.search(r"\b(?:example|expected|sample|preview|dry[ _-]?run|simulated|test)\b", message, re.I):
            continue
        if pattern and pattern.fullmatch(message):
            return True
        if name == "hero_level_cap" and message.startswith("installed:"):
            # Legacy only: require all four successful writes in the installation
            # summary, never count unrelated records elsewhere in the file.
            writes = re.findall(r"\bwriteback=([^\s,;\]\)]+)", message)
            if (writes == ["true"] * 4 and re.search(r"\bwriteback=true[\]\)]?$", message)
                    and not re.search(r"\b(?:fail\w*|disabled|false|not|error\w*)\b", message, re.I)):
                return True
    return False


def strip_json_comments(text: str) -> str:
    # Keep diagnostic line and column numbers aligned with the source.
    return JSON_STRING_OR_COMMENT.sub(
        lambda m: m[0] if m[0].startswith('"') else re.sub(r"[^\r\n]", " ", m[0]), text
    )


def plugin_field_locations(data, array_key: str):
    """Yield (JSON path, on the correct item) for every recognized extension key."""
    pending = [(data, ())]
    while pending:
        node, path = pending.pop()
        if isinstance(node, list):
            pending.extend((v, (*path, i)) for i, v in enumerate(node) if isinstance(v, (dict, list)))
        elif isinstance(node, dict):
            for key, value in node.items():
                if (key in {"buff_icon", "immune_kill", "immune_control", "immune_capture"}
                        or TYPE_FIELD.fullmatch(key)):
                    direct = len(path) == 2 and path[0] == array_key and isinstance(path[1], int)
                    legal = direct and (array_key == 'buffs' or bool(TYPE_FIELD.fullmatch(key)))
                    location = '$' + ''.join(f'[{p}]' if isinstance(p, int) else f'.{p}' for p in (*path, key))
                    yield location, legal
                if isinstance(value, (dict, list)):
                    pending.append((value, (*path, key)))


def running_games() -> list[dict]:
    if os.name != "nt":
        return []
    script = r'''
$items = @(Get-Process -Name Darkest -ErrorAction SilentlyContinue | ForEach-Object {
    try {
        if ($_.Path -and ([IO.Path]::GetFileName((Split-Path $_.Path))) -ieq 'win64') {
            [pscustomobject]@{
                executable = $_.Path
                started = [DateTimeOffset]::new($_.StartTime).ToUnixTimeMilliseconds()
                modules = @($_.Modules | Where-Object { $_.FileName } | ForEach-Object FileName)
            }
        }
    } catch {}
})
ConvertTo-Json -InputObject $items -Compress -Depth 3
'''
    try:
        powershell = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32/WindowsPowerShell/v1.0/powershell.exe"
        # Path strings in the process output can contain non-ASCII characters.
        script = "[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)\n" + script
        result = subprocess.run([str(powershell), "-NoProfile", "-NonInteractive", "-Command", script],
                                capture_output=True, encoding="utf-8", timeout=5, check=True)
        return json.loads(result.stdout)
    except (OSError, ValueError, UnicodeError, subprocess.SubprocessError):
        return []


def _aura_disabled(game: Path) -> bool:
    # A positive setting is never proof. Contradictory or unreadable settings veto a log.
    cfg = game / "DDModLoader/cfg/hero_aura.cfg"
    try:
        if cfg.stat().st_size > 1_000_000:
            return True
        text = cfg.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        return False
    except (OSError, UnicodeError):
        return True
    return any(not re.fullmatch(r"1\s*(?:(?:[#;]|//).*)?", value.strip())
               for value in re.findall(r"(?im)^[ \t]*enabled[ \t]*=([^\r\n]*)", text))


def active_features(game: Path, sessions: list[dict]) -> set[str]:
    game = game.resolve()
    executables = {game / folder / "Darkest.exe" for folder in ("win64", "_windows/win64", "_windowsnosteam/win64")}
    sessions = [s for s in sessions if Path(s["executable"]).resolve() in executables]
    if len(sessions) != 1:
        return set()
    session = sessions[0]
    exe = Path(session["executable"]).resolve()
    modules = {Path(name).resolve() for name in session["modules"]}
    if exe.with_name("dbghelp.dll") not in modules:
        return set()
    started_ms = session["started"]
    active = set()
    for name in EXTENSIONS:
        plugin = game / "mods/DD Mod Lib" / f"{name}.dll"
        log = game / "DDModLoader/log" / f"{name}.log"
        try:
            if not plugin.is_file() or plugin.resolve() not in modules:
                continue
            stat = log.stat()
            birth_ns = getattr(stat, "st_birthtime_ns", stat.st_ctime_ns)
            if min(birth_ns, stat.st_mtime_ns) // 1_000_000 < started_ms or stat.st_size > 8_000_000:
                continue
            text = log.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            continue
        if name == "hero_aura" and _aura_disabled(game):
            continue
        if confirmed_log(name, text):
            active.add(name)
    return active


def detect(game: Path | None) -> set[str]:
    if game is None or not (game / "mods/DD Mod Lib").is_dir():
        return set()
    try:
        return active_features(game, running_games())
    except (OSError, KeyError, TypeError, ValueError, RuntimeError):
        # Incomplete process/module information must never opt a Mod into extensions.
        return set()


def hero_buffs(header: str, tail: str, sources: set[str]) -> tuple[list[str], str | None]:
    """Parse one enabled hero Info line, keeping quoted IDs and repeated groups intact."""
    tokens = re.findall(r'"[^"\r\n]*"|[^\s"]+', tail)
    aura = header == "battle_modifier:"
    if not tokens:
        return [], f"{header} 缺少参数。"
    if not aura and not tokens[0].startswith("."):
        tokens.insert(0, ".id")
    fields = AURA_FIELDS if aura else LEVEL_UP_BUFF_FIELDS
    ids = []
    counts = {}
    start = 0
    while start < len(tokens):
        key = tokens[start]
        end = start + 1
        while end < len(tokens) and not INFO_FIELD.fullmatch(tokens[end]):
            end += 1
        values = [t[1:-1] if t.startswith('"') else t for t in tokens[start+1:end]]
        start = end
        if key not in fields:
            if INFO_FIELD.fullmatch(key):
                continue
            return [], f"{header} 不支持参数 {key}。"
        if aura or key == ".id":
            counts[key] = counts.get(key, 0) + len(values)
            if not values or not all(v.strip() for v in values) or (aura and counts[key] > 8):
                return [], f"{key} 需要 1～8 个非空 Buff ID。" if aura else ".id 需要非空 Buff ID。"
            ids.extend(values)
            continue
        if not ids:
            return [], "level_up_buff: 请先声明 .id 或裸写 Buff ID。"
        if len(values) != 1:
            return [], f"{key} 需要且仅接受一个参数。"
        v = values[0]
        numeric = re.fullmatch(r"[+-]?[0-9]+", v)
        # Avoid unbounded int conversion on malformed, overlong input lines.
        if numeric and key in {".level", ".source"}:
            compact = v.lstrip("+-0") or "0"
            number = int(compact) if len(compact) <= 2 and not v.startswith("-") else -1
        if key == ".level":
            valid = numeric and 1 <= number <= 20
        elif key == ".source":
            source_names = {x.casefold() for x in sources}
            valid = (0 <= number <= 33 if numeric else
                     v.casefold() in source_names or ("bsrc_" + v.casefold()) in source_names)
        elif key == ".sourcedata":
            valid = numeric
        else:  # .stack
            valid = v in {"true", "false"}
        if not valid:
            return [], f"level_up_buff: {key} 的值 {v!r} 不合法。"
    if not ids:
        return [], f"{header} 缺少 Buff ID。"
    return ids, None


def _known_info_tokens(tokens: Iterable[str], fields: set[str]) -> Iterator[str]:
    skipping = False
    for token in tokens:
        if INFO_FIELD.fullmatch(token):
            skipping = token not in fields
        if not skipping:
            yield token


def check_info(header: str, tail: str, hero: bool) -> str | None:
    if header == "level_cap:" and hero:
        tokens = re.findall(r'"[^"\r\n]*"|[^\s]+', tail)
        known = " ".join(_known_info_tokens(tokens, {".max", ".cap"}))
        if re.fullmatch(r"(?:\.(?:max|cap)\s+)?[+-]?[0-9]+", known):
            return None
        return "level_cap: 需要一个整数，可用 .max 或 .cap。"
    tokens = re.findall(r'"[^"\r\n]*"|[^\s,]+', tail.lower())
    known = list(_known_info_tokens(tokens, {"." + name for name in IMMUNITIES}))
    if not known:
        return "immune: 需要至少一个免疫参数。"
    tokens = iter(known)
    for token in tokens:
        if token in IMMUNITIES:
            continue
        if token.startswith(".") and token[1:] in IMMUNITIES and next(tokens, "") in {"true", "false", "1", "0"}:
            continue
        return f"immune: 不支持参数 {token}。"
    return None


def game_for_mod(mod: Path) -> Path | None:
    """Resolve only the installation enclosing this local/Workshop Mod."""
    for parent in mod.parents:
        if parent.name.casefold() == "darkestdungeon" and parent / "mods" in mod.parents:
            return parent
        if tuple(x.casefold() for x in parent.parts[-4:]) == ("steamapps", "workshop", "content", "262060"):
            game = parent.parents[2] / "common/DarkestDungeon"
            return game if game.is_dir() else None
    return None
