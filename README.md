# LLM Eval Toolkit

A small, dependency-free Python CLI to evaluate LLM outputs before they ship.
Built from a QA automation background: treat prompts like code, test them like code.

## Problem
Prompt changes are usually judged by eyeballing a few outputs. That misses
regressions in format, factual keywords, latency and cost. This toolkit runs a
dataset of cases through a provider and scores every response with repeatable
checks, producing JSON and CSV reports you can diff in CI.

## Features
- Evaluators: exact match, keyword contains, JSON schema (subset validator),
  regex match, max length
- Latency and estimated cost tracking per case and in aggregate
- Mock provider included, so the demo runs offline with no API key
- Provider interface: add OpenAI, Anthropic or a local model in one class
- JSON + CSV reports, pass rate, mean latency, total cost
- Exit code 1 when pass rate is below a threshold, for CI gating

## Quickstart
```bash
python -m llm_eval_toolkit evaluate --dataset examples/cases.json --provider mock --out reports/report.json --csv reports/report.csv
python -m unittest discover -s tests -v   # or: pytest
```

## Dataset format
```json
[{"id":"capital","prompt":"Capital of France?","expected":"Paris",
  "checks":[{"type":"exact"}]},
 {"id":"json","prompt":"Return JSON with name and age","checks":[
   {"type":"json_schema","schema":{"type":"object","required":["name","age"],
    "properties":{"name":{"type":"string"},"age":{"type":"integer"}}}}]}]
```

## Architecture
```
llm_eval_toolkit/
  providers.py   Provider protocol + MockProvider (offline)
  evaluators.py  exact / keyword / regex / json_schema / max_length
  runner.py      runs cases, times them, aggregates latency + cost
  report.py      JSON and CSV writers
  cli.py         argparse CLI, CI exit codes
```

## Roadmap
- [ ] OpenAI / Anthropic / Ollama providers
- [ ] LLM-as-judge evaluator with rubric prompts
- [ ] Baseline comparison: fail CI on pass-rate regression vs last run
- [ ] HTML report with per-case diffs

## Author
Shankar Sai Ganesh, QA Analyst II and MTech AI Systems (NUS). Interested in
AI engineering and AI product delivery roles.
