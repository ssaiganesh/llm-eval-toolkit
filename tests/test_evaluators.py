import unittest
from llm_eval_toolkit.evaluators import run_checks, validate_schema
from llm_eval_toolkit.providers import MockProvider
from llm_eval_toolkit.runner import run_dataset

class TestEvaluators(unittest.TestCase):
    def test_exact(self):
        self.assertTrue(run_checks("Paris", {"expected":"paris","checks":[{"type":"exact"}]})[0]["passed"])
    def test_keyword_missing(self):
        r = run_checks("hello", {"checks":[{"type":"keyword","keywords":["world"]}]})[0]
        self.assertFalse(r["passed"])
    def test_json_schema(self):
        case = {"checks":[{"type":"json_schema","schema":{"type":"object","required":["name"]}}]}
        self.assertTrue(run_checks('{"name":"Ada"}', case)[0]["passed"])
        self.assertFalse(run_checks('{"age":3}', case)[0]["passed"])
        self.assertFalse(run_checks('not json', case)[0]["passed"])
    def test_schema_nested(self):
        errs = validate_schema({"a":{"b":"x"}}, {"type":"object","properties":{"a":{"type":"object","properties":{"b":{"type":"integer"}}}}})
        self.assertEqual(len(errs), 1)
    def test_runner_mock(self):
        report = run_dataset([{"id":"c","prompt":"capital of France?","expected":"Paris","checks":[{"type":"exact"}]}], MockProvider())
        self.assertEqual(report["summary"]["pass_rate"], 1.0)

if __name__ == "__main__":
    unittest.main()
