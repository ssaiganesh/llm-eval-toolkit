import time
from .evaluators import run_checks

def run_dataset(cases, provider):
    rows = []
    for case in cases:
        start = time.perf_counter()
        resp = provider.complete(case["prompt"])
        latency_ms = (time.perf_counter() - start) * 1000
        checks = run_checks(resp.text, case)
        tokens = resp.input_tokens + resp.output_tokens
        rows.append({
            "id": case.get("id", case["prompt"][:40]),
            "prompt": case["prompt"], "output": resp.text,
            "passed": all(c["passed"] for c in checks), "checks": checks,
            "latency_ms": round(latency_ms, 3), "tokens": tokens,
            "cost_usd": round(tokens / 1000 * provider.cost_per_1k_tokens, 6),
        })
    passed = sum(r["passed"] for r in rows)
    summary = {
        "provider": provider.name, "total": len(rows), "passed": passed,
        "pass_rate": round(passed / len(rows), 4) if rows else 0,
        "mean_latency_ms": round(sum(r["latency_ms"] for r in rows) / len(rows), 3) if rows else 0,
        "total_cost_usd": round(sum(r["cost_usd"] for r in rows), 6),
    }
    return {"summary": summary, "results": rows}
