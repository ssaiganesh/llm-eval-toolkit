import json, re

def _exact(out, check, case):
    return out.strip().lower() == str(case.get("expected","")).strip().lower(), "exact match"

def _keyword(out, check, case):
    words = check.get("keywords", [])
    missing = [w for w in words if w.lower() not in out.lower()]
    return not missing, f"missing keywords: {missing}" if missing else "all keywords present"

def _regex(out, check, case):
    ok = re.search(check["pattern"], out) is not None
    return ok, "regex matched" if ok else f"no match for {check['pattern']}"

def _max_length(out, check, case):
    ok = len(out) <= check["limit"]
    return ok, f"length {len(out)} <= {check['limit']}" if ok else f"length {len(out)} > {check['limit']}"

_TYPES = {"string": str, "integer": int, "number": (int, float),
          "boolean": bool, "object": dict, "array": list}

def validate_schema(value, schema, path="$"):
    """Small JSON-schema subset: type, required, properties, items."""
    errors = []
    t = schema.get("type")
    if t and not isinstance(value, _TYPES[t]):
        return [f"{path}: expected {t}"]
    if t == "object":
        for req in schema.get("required", []):
            if req not in value:
                errors.append(f"{path}: missing required '{req}'")
        for k, sub in schema.get("properties", {}).items():
            if k in value:
                errors += validate_schema(value[k], sub, f"{path}.{k}")
    if t == "array" and "items" in schema:
        for i, item in enumerate(value):
            errors += validate_schema(item, schema["items"], f"{path}[{i}]")
    return errors

def _json_schema(out, check, case):
    try:
        value = json.loads(out)
    except json.JSONDecodeError as e:
        return False, f"invalid JSON: {e}"
    errors = validate_schema(value, check["schema"])
    return not errors, "; ".join(errors) if errors else "schema valid"

EVALUATORS = {"exact": _exact, "keyword": _keyword, "regex": _regex,
              "max_length": _max_length, "json_schema": _json_schema}

def run_checks(output, case):
    results = []
    for check in case.get("checks", [{"type": "exact"}]):
        fn = EVALUATORS.get(check["type"])
        if fn is None:
            results.append({"type": check["type"], "passed": False,
                            "detail": "unknown evaluator"})
            continue
        passed, detail = fn(output, check, case)
        results.append({"type": check["type"], "passed": passed, "detail": detail})
    return results
