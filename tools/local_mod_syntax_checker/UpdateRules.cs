using System.Globalization;
using BuffGrammarChecker.Core;
using System.Text.Json;
using For_the_Darkest_Dungeon.DefinitionDarkest;

namespace LocalModSyntaxChecker;

internal static class UpdateRules
{
    private static readonly JsonDocument Document = JsonDocument.Parse(
        typeof(UpdateRules).Assembly.GetManifestResourceStream("LocalModSyntaxChecker.update_rules.json")!);
    public static JsonElement Data => Document.RootElement;

    public static void Apply()
    {
        foreach (var header in Data.GetProperty("info_boolean_fields").EnumerateObject())
            foreach (var field in header.Value.EnumerateArray())
                if (!DarkestInfoData.InfoContextMap[header.Name].Contains(field.GetString()!))
                    DarkestInfoData.InfoContextMap[header.Name].Add(field.GetString()!);
        foreach (var field in Data.GetProperty("effect_arguments").EnumerateObject())
        {
            if (!DarkestEffectsData.AllKeywords.Contains(field.Name)) DarkestEffectsData.AllKeywords.Add(field.Name);
            DarkestEffectsData.KeywordToValuesMap.Remove(field.Name);
        }
        foreach (var entry in Data.GetProperty("effect_value_overrides").EnumerateObject())
            DarkestEffectsData.KeywordToValuesMap[entry.Name] = entry.Value.EnumerateArray()
                .Select(value => value.GetString()!).ToList();
        // The vendor steal list omits newer stats. Validate names independently of transfer risks.
        foreach (var field in Data.GetProperty("buff_stat_type_keywords").EnumerateArray())
            DarkestEffectsData.KeywordToValuesMap[field.GetString()!] = DarkestEffectsData.BuffTypeValues;
        foreach (var target in Data.GetProperty("effect_targets").EnumerateArray())
            if (!DarkestEffectsData.TargetValues.Contains(target.GetString()!))
                DarkestEffectsData.TargetValues.Add(target.GetString()!);
    }

    // Apply accepted, object-specific corrections without changing the bundled vendor snapshot.
    // Match by parsed buff index, never by ID (IDs can repeat) or localized diagnostic text.
    public static IEnumerable<ValidationIssue> BuffIssues(ValidationResult result, string text, bool nativeBuffs)
    {
        if (!result.JsonValid) return result.Issues;
        using var doc = JsonDocument.Parse(text, new JsonDocumentOptions { MaxDepth = 128 });
        if (doc.RootElement.ValueKind != JsonValueKind.Object ||
            !doc.RootElement.TryGetProperty("buffs", out var buffs) || buffs.ValueKind != JsonValueKind.Array)
            return result.Issues;
        var issues = new List<ValidationIssue>();
        static string? Field(JsonElement obj, string name) => obj.ValueKind == JsonValueKind.Object &&
            obj.TryGetProperty(name, out var v) && v.ValueKind == JsonValueKind.String ? v.GetString() : null;
        static bool Exempt(JsonElement b) => BuffSpecialIdRules.IgnoresRule(Field(b, "id") ?? "") ||
            (Field(b, "description_tooltip_id") != null && b.TryGetProperty("remove_if_not_active", out var flag) &&
             flag.ValueKind == JsonValueKind.False);
        var extras = Data.GetProperty("buff_json_optional_subtypes");
        foreach (var original in result.Issues)
        {
            if (original.BuffIndex is not int i || i < 0 || i >= buffs.GetArrayLength() ||
                buffs[i].ValueKind != JsonValueKind.Object) { issues.Add(original); continue; }
            var b = buffs[i];
            b.TryGetProperty("rule_data", out var data);
            var rule = Field(b, "rule_type");
            var state = Field(data, "string");
            var issue = original;
            if (issue.Code == "UNEXPECTED_STAT_SUB_TYPE" && extras.TryGetProperty(Field(b,"stat_type") ?? "", out var allowed))
            {
                var sub = Field(b, "stat_sub_type");
                if (allowed.EnumerateArray().Any(v => v.GetString() == sub)) continue;
                issue = issue with { Code = "INVALID_STAT_SUB_TYPE", Message = $"该属性的已知副类型为 {allowed}，或留空。" };
            }
            if (issue.Code == "HAS_BUFF_UNMATCHABLE_VALUE" && rule == "has_buff" && state == "riposte") continue;
            if (issue.Code == "INVALID_RULE_STRING_VALUE" && rule is "actorStatus" or "is_actor_status")
            {
                if (state == "dazed") continue; // Accepted syntax for both rules; not a runtime assertion.
                var side = rule == "actorStatus" ? "目标" : "自身";
                issue = issue with { Message = $"未知的{side}状态 {state}；可选 {string.Join("、", BuffRuleSemantics.ActorStatuses)}、dazed。" };
            }
            if (issue.Code == "INVALID_RULE_FLOAT_VALUE" && rule is "hpabove" or "hpbelow" or "target_hpabove" or "target_hpbelow")
                issue = issue with { Severity = ValidationSeverity.Info, Code = "HP_RULE_OUTSIDE_NORMAL_RANGE",
                    Message = "条件超出常规 0～1 生命比例；负血或当前生命高于新上限的怪物须按实际可达值判断。" };
            if (issue.Code == "INVALID_RULE_FLOAT_VALUE" && rule == "monster_type_count_min" &&
                data.ValueKind == JsonValueKind.Object && data.TryGetProperty("float",out var f) &&
                f.ValueKind == JsonValueKind.Number && f.TryGetDouble(out var n) && n == 0) continue;
            issues.Add(issue);
        }
        int index = -1;
        foreach (var b in buffs.EnumerateArray())
        {
            index++;
            if (b.ValueKind != JsonValueKind.Object) continue;
            // This diagnostic is about the definition, independent of Rule exemptions or Effect overrides.
            if (nativeBuffs && Field(b, "duration_type") == "combat_end" &&
                b.TryGetProperty("remove_on_battle_complete", out var remove) && remove.ValueKind == JsonValueKind.True &&
                Field(b, "id") is string id && !string.IsNullOrWhiteSpace(id))
            {
                var note = Data.GetProperty("buff_combat_end_removal").GetProperty("message").GetString();
                issues.Add(new ValidationIssue(ValidationSeverity.Warning, "COMBAT-END-REMOVAL",
                    $"buffs[{index}] ({id}): {note}", $"$.buffs[{index}].remove_on_battle_complete",
                    BuffId: id, BuffIndex: index));
            }
            if (Exempt(b) || !b.TryGetProperty("rule_data", out var data) || data.ValueKind != JsonValueKind.Object) continue;
            var path = $"$.buffs[{index}].rule_data.";
            var rule = Field(b, "rule_type");
            if (rule == "monster_type_count_min" && data.TryGetProperty("float",out var f) &&
                f.ValueKind == JsonValueKind.Number && f.TryGetDouble(out var n) && n == 0)
                issues.Add(new ValidationIssue(ValidationSeverity.Error, "INVALID_RULE_FLOAT_VALUE",
                    $"buffs[{index}]: monster_type_count_min 数量 0 正反均不成立；检查场上没有该类型时用数量 1 并取反。",
                    path + "float", BuffId: Field(b, "id"), BuffIndex: index));
        }
        return issues;
    }

    public static bool IsInfoBoolean(string header, string keyword) =>
        Data.GetProperty("info_boolean_fields").TryGetProperty(header, out var fields) &&
        fields.EnumerateArray().Any(field => field.GetString() == keyword);

    public static bool IsValidArgument(string kind, string value) => kind switch
    {
        "boolean" => value.Equals("true", StringComparison.OrdinalIgnoreCase) || value.Equals("false", StringComparison.OrdinalIgnoreCase),
        "numeric_boolean" => value is "0" or "1",
        "integer" => System.Text.RegularExpressions.Regex.IsMatch(value, @"^[+-]?[0-9]+$"),
        "number" => double.TryParse(value, NumberStyles.Float, CultureInfo.InvariantCulture, out var number) && double.IsFinite(number),
        "string" => !string.IsNullOrWhiteSpace(value),
        _ => false
    };

    public static void ReportPartialCoverage(string file, string text,
        Action<string,int,int,string,string,string,string> add)
    {
        var parts = file.Replace('\\', '/').Split('/');
        var domain = Data.GetProperty("partial_domains").EnumerateObject()
            .FirstOrDefault(entry => parts.Contains(entry.Name, StringComparer.OrdinalIgnoreCase));
        if (domain.Value.ValueKind != JsonValueKind.Undefined && file.EndsWith(".json", StringComparison.OrdinalIgnoreCase))
        {
            add(file, 1, 1, "info", "KB-COVERAGE-PARTIAL", domain.Value.GetString()!, "tools/local_mod_syntax_checker/update_rules.json");
            try
            {
                using var document = JsonDocument.Parse(text);
                ValidateJsonNode(document.RootElement, domain.Name, "$", file, add);
            }
            catch (JsonException error)
            {
                add(file, (int)(error.LineNumber ?? 0) + 1, (int)(error.BytePositionInLine ?? 0) + 1,
                    "error", "JSON-INVALID", error.Message, "JSON");
            }
        }
    }

    private static bool IsValidJsonValue(string kind, JsonElement value) => kind switch
    {
        "boolean" => value.ValueKind is JsonValueKind.True or JsonValueKind.False,
        "string" => value.ValueKind == JsonValueKind.String && !string.IsNullOrWhiteSpace(value.GetString()),
        "integer" => value.ValueKind == JsonValueKind.Number && value.TryGetDouble(out var number) &&
            double.IsFinite(number) && number == Math.Truncate(number),
        "string_array" => value.ValueKind == JsonValueKind.Array && value.EnumerateArray().All(item => item.ValueKind == JsonValueKind.String),
        _ => value.ValueKind == JsonValueKind.String && Data.GetProperty("json_enums").TryGetProperty(kind, out var allowed) &&
            allowed.EnumerateArray().Any(item => item.GetString() == value.GetString())
    };

    private static void ValidateJsonNode(JsonElement node, string domain, string path, string file,
        Action<string,int,int,string,string,string,string> add)
    {
        if (node.ValueKind == JsonValueKind.Object)
        {
            var fields = Data.GetProperty("json_fields").GetProperty(domain).EnumerateObject()
                .ToDictionary(field => field.Name, field => field.Value.GetString()!);
            var required = new HashSet<string>();
            if (node.TryGetProperty("type", out var type) && type.ValueKind == JsonValueKind.String &&
                Data.GetProperty("json_required_by_type").TryGetProperty(domain, out var types) &&
                types.TryGetProperty(type.GetString()!, out var conditional))
                foreach (var field in conditional.EnumerateObject())
                {
                    fields[field.Name] = field.Value.GetString()!;
                    required.Add(field.Name);
                }
            foreach (var field in fields)
            {
                bool exists = node.TryGetProperty(field.Key, out var value);
                if (!exists && !required.Contains(field.Key)) continue;
                if (!exists || !IsValidJsonValue(field.Value, value))
                    add(file, 1, 1, "error", "KB-UPDATE-JSON-ARGUMENT", $"{path}.{field.Key} 要求 {field.Value}。", "tools/local_mod_syntax_checker/update_rules.json");
            }
            foreach (var field in node.EnumerateObject()) ValidateJsonNode(field.Value, domain, path + "." + field.Name, file, add);
        }
        else if (node.ValueKind == JsonValueKind.Array)
        {
            int index = 0;
            foreach (var item in node.EnumerateArray()) ValidateJsonNode(item, domain, $"{path}[{index++}]", file, add);
        }
    }
}
