def heuristic_checks(output: str, schema: dict) -> list[str]:
    errors = []
    try:
        parsed = json.loads(output)
    except json.JSONDecodeError as e:
        return [f"json_invalid: {e}"]
    for field in schema["required"]:
        if field not in parsed:
            errors.append(f"missing_field: {field}")
    if len(output) > schema["max_chars"]:
        errors.append(f"too_long: {len(output)}")
    return errors