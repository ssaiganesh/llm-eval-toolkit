import csv, json, pathlib

def write_json(report, path):
    p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(report, indent=2))

def write_csv(report, path):
    p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id","passed","latency_ms","tokens","cost_usd","output"])
        for r in report["results"]:
            w.writerow([r["id"], r["passed"], r["latency_ms"], r["tokens"],
                        r["cost_usd"], r["output"]])
