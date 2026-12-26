using System.Text.RegularExpressions;

namespace LocalModSyntaxChecker;

// See friendly_effects.py. Only callers in the checked Mod can produce this
// warning. Explicit reference roots provide definitions, not additional callers.
internal sealed class FriendlyEffects(Options options)
{
    private sealed class Row : Dictionary<string, SyntaxField>
    {
        public bool Ambiguous { get; set; }
        public string? Scalar(string key) => !TryGetValue(key, out var f) ? "" :
            f.Arguments.Count == 1 ? f.Arguments[0].Value : null;
    }

    private readonly Dictionary<(string File, int Line, int Column, string Name), (string Label, string Key)> _calls = new();
    private readonly HashSet<string> _names = new(StringComparer.Ordinal);
    private readonly Dictionary<string, (string File, int Line, Dictionary<string, bool> Flags)> _defs = new();
    private readonly HashSet<string> _uncertain = new(StringComparer.Ordinal);

    private static string[] Parts(string root, string file)
    {
        var parts = Path.GetRelativePath(root, file).Split(Path.DirectorySeparatorChar);
        int start = parts.Length >= 2 && parts[0].Equals("dlc", StringComparison.OrdinalIgnoreCase) ? 2 : 0;
        while (parts.Length >= start + 2 && parts[start].ToLowerInvariant() is "features" or "modes") start += 2;
        return parts[start..];
    }

    public bool InScope(string file)
    {
        if (_names.Count == 0) return false;
        foreach (string root in options.ReferenceRoots.OrderByDescending(r => r.Length).Prepend(options.Root))
        {
            var parts = Parts(root, file);
            if (parts.Length == 0 || parts[0] == ".." || Path.IsPathRooted(parts[0])) continue;
            return parts.Length == 2 && parts[0].Equals("effects", StringComparison.OrdinalIgnoreCase);
        }
        return false;
    }

    // Topic 37: split level rows append lists; a preceding unlevelled row
    // cannot contribute its .effect. Never treat a level as another's parent.
    private static IEnumerable<(string Level, List<Row> Rows)> Variants(List<Row> rows)
    {
        var levels = new Dictionary<string, List<Row>>();
        var tail = new List<Row>();
        foreach (var row in rows)
        {
            if (!row.ContainsKey(".level")) { tail.Add(row); continue; }
            string? level = row.Scalar(".level");
            if (string.IsNullOrEmpty(level) || !Regex.IsMatch(level, @"^[0-9]+$")) yield break;
            if (!levels.TryGetValue(level, out var group)) levels[level] = group = new();
            group.Add(row);
            tail.Clear();
        }
        if (levels.Count == 0) yield return ("", tail);
        foreach (var (level, group) in levels) yield return (level, [.. group, .. tail]);
    }

    private static bool Friendly(List<Row> rows, bool hero)
    {
        string target = "";
        bool self = false;
        foreach (var row in rows)
        {
            if (row.Ambiguous || row.Scalar(".type") is not ("" or "melee" or "ranged")) return false;
            if (!row.TryGetValue(".target", out var f) || f.Arguments.Count == 0 || row.Scalar(".target") == "")
            {
                if (row == rows[0]) self = true;
                continue;
            }
            if (row.Scalar(".target") is not string value || !Regex.IsMatch(value, @"^[~?@]*[1-4]+$")) return false;
            target = value;
        }
        return self ? hero : target.Contains('@');
    }

    public void Info(string file, IReadOnlyList<SyntaxLine> lines, IReadOnlyList<SyntaxField> fields)
    {
        var parts = Parts(options.Root, file);
        bool hero = parts.Length == 3 && parts[0].Equals("heroes", StringComparison.OrdinalIgnoreCase);
        bool monster = parts.Length == 4 && parts[0].Equals("monsters", StringComparison.OrdinalIgnoreCase)
            && Regex.IsMatch(parts[2], "^" + Regex.Escape(parts[1]) + "_[A-Za-z0-9]$")
            && parts[3][..^".info.darkest".Length] == parts[2];
        if (!hero && !monster) return;
        var byLine = fields.ToLookup(f => f.Token.Line);
        var modes = new HashSet<string>(StringComparer.Ordinal);
        var skills = new Dictionary<string, List<Row>>();
        Row? row = null;
        foreach (var line in lines)
        {
            var head = SyntaxUtils.HeaderRegex.Match(line.Code);
            if (head.Success) row = head.Groups["header"].Value == (hero ? "combat_skill:" : "skill:") ? new() : null;
            foreach (var f in byLine[line.Number])
            {
                string key = f.Token.Keyword;
                if (f.Token.Header == "mode:" && key == ".id" && f.Arguments.Count == 1) modes.Add(f.Arguments[0].Value);
                if (row is null) continue;
                if (key != ".effect" && row.ContainsKey(key)) row.Ambiguous = true;
                row[key] = f;
                if (key == ".id" && f.Arguments.Count == 1 && f.Arguments[0].Value.Length > 0)
                {
                    string id = f.Arguments[0].Value;
                    if (!skills.TryGetValue(id, out var group)) skills[id] = group = new();
                    group.Add(row);
                }
            }
        }
        foreach (var (skill, group) in skills)
        foreach (var (level, merged) in Variants(group))
        {
            if (!Friendly(merged, hero)) continue;
            foreach (var part in merged)
            foreach (var (key, f) in part)
            {
                if (key != ".effect")
                {
                    if (!key.EndsWith("_effects", StringComparison.Ordinal) || key.Length <= 9 || !modes.Contains(key[1..^8])
                        || !part.TryGetValue(".valid_modes", out var valid) || valid.Token.Line != f.Token.Line
                        || !valid.Arguments.Any(a => a.Value == key[1..^8])) continue;
                }
                foreach (var arg in f.Arguments.Take(key == ".effect" ? 8 : 6))
                {
                    _names.Add(arg.Value);
                    _calls.TryAdd((file, f.Token.Line, f.Token.Column, arg.Value),
                        (level.Length == 0 ? skill : $"{skill} .level {level}", key));
                }
            }
        }
    }

    public void Effect(string file, string id, int number, IReadOnlyList<SyntaxToken> tokens, IReadOnlyList<SyntaxLine> lines)
    {
        if (!_names.Contains(id)) return;
        if (!_defs.TryGetValue(id, out var def)) _defs[id] = def = (file, number, new());
        if (!def.File.Equals(file, StringComparison.OrdinalIgnoreCase)) _uncertain.Add(id);
        var seen = new HashSet<string>();
        foreach (var token in tokens)
        {
            string key = token.Keyword;
            if (key is not (".name" or ".target" or ".on_hit" or ".on_miss" or ".skill_instant" or ".keyStatus" or ".monsterType")) continue;
            var args = SyntaxUtils.ParseLineArguments(lines[token.LineIndex], token, tokens);
            if (!seen.Add(key) || key is ".keyStatus" or ".monsterType" || args.Count != 1 || args[0].Value.Length == 0)
            {
                _uncertain.Add(id);
                continue;
            }
            if (key is ".name" or ".target") continue;
            if (args[0].Value is not ("true" or "false")) _uncertain.Add(id);
            def.Flags[key] = args[0].Value == "true";
        }
        if (!seen.Contains(".target")) _uncertain.Add(id);
    }

    public void Report(Action<string,int,int,string,string,string,string> add)
    {
        foreach (var ((file, line, column, name), (label, key)) in _calls)
        {
            if (!_defs.TryGetValue(name, out var def) || _uncertain.Contains(name) || def.Flags.ContainsValue(true)) continue;
            add(file, line, column, "warning", "KB-FRIENDLY-EFFECT-HIT-GATES",
                $"普通友方技能 '{label}' 通过 {key} 调用 '{name}'（{Path.GetFileName(def.File)}:{def.Line}）：" +
                ".on_hit 与 .on_miss 均为 false（省略也为 false），该调用可能不触发。请按用途核对，常规友方效果通常两项均写 true。",
                "Mechanics/03-chance与抗性.md; Mechanics/37-技能同ID分行与无等级共用分行.md");
        }
    }
}
