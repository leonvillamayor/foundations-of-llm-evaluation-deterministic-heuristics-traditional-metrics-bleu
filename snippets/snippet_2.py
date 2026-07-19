import json, re

REQUIRED_FIELDS = {"title", "summary", "category"}
MAX_CHARS = 2000
FORBIDDEN_PHRASES = ["as an AI", "I cannot", "consult a professional"]

def heuristic_check(output: str) -> dict:
    result = {"json_valid": False, "fields_present": False,
              "length_ok": False, "phrase_ok": False, "score": 0.0}

    # 1) JSON Schema check
    try:
        data = json.loads(output)
        result["json_valid"] = True
    except json.JSONDecodeError:
        return result

    # 2) Field presence check
    if REQUIRED_FIELDS.issubset(data.keys()):
        result["fields_present"] = True

    # 3) Length constraint
    if 0 < len(output) <= MAX_CHARS:
        result["length_ok"] = True

    # 4) Phrase filter (regex sobre el texto completo)
    pattern = re.compile("|".join(map(re.escape, FORBIDDEN_PHRASES)),
                        re.IGNORECASE)
    if not pattern.search(output):
        result["phrase_ok"] = True

    # Score compuesto: cada check vale 0.25
    checks = ["json_valid", "fields_present", "length_ok", "phrase_ok"]
    result["score"] = sum(result[c] for c in checks) / len(checks)
    return result