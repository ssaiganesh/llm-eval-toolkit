import argparse, json, sys
from .providers import get_provider
from .runner import run_dataset
from .report import write_json, write_csv

def main(argv=None):
    parser = argparse.ArgumentParser(prog="llm-eval")
    sub = parser.add_subparsers(dest="cmd", required=True)
    ev = sub.add_parser("evaluate")
    ev.add_argument("--dataset", required=True)
    ev.add_argument("--provider", default="mock")
    ev.add_argument("--out", default="reports/report.json")
    ev.add_argument("--csv", default=None)
    ev.add_argument("--min-pass-rate", type=float, default=0.0)
    args = parser.parse_args(argv)
    cases = json.loads(open(args.dataset).read())
    report = run_dataset(cases, get_provider(args.provider))
    write_json(report, args.out)
    if args.csv:
        write_csv(report, args.csv)
    s = report["summary"]
    print(f"{s['passed']}/{s['total']} passed ({s['pass_rate']:.0%}) "
          f"mean latency {s['mean_latency_ms']}ms cost ${s['total_cost_usd']}")
    print(f"Report: {args.out}")
    return 0 if s["pass_rate"] >= args.min_pass_rate else 1

if __name__ == "__main__":
    sys.exit(main())
