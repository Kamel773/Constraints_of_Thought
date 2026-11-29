"""Offline regression tests for model response validation (no CAD/API dependencies)."""
import ast
import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock


SOURCE = Path(__file__).resolve().parents[1] / "src/Methods/MCTS_with_Const/MCTS_with_Const.py"


class CodeResponseRetryTests(unittest.TestCase):
    def setUp(self):
        tree = ast.parse(SOURCE.read_text())
        functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)
                     and node.name in {"parse_response", "query_json"}]
        self.completion = Mock()
        self.namespace = dict(json=json, completion=self.completion, TEMPERATURE=0.7,
                              JSON_RETRIES=2, TOP_P=1, RESPONSE_FORMAT={},
                              REQUEST_TIMEOUT=120, NUM_RETRIES=2)
        exec(compile(ast.Module(body=functions, type_ignores=[]), str(SOURCE), "exec"), self.namespace)
        self.metrics = dict(api_calls=0, prompt_tokens=0, completion_tokens=0, total_tokens=0)

    def response(self, content):
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content),
                                                       finish_reason="stop")],
                               usage=SimpleNamespace(prompt_tokens=2, completion_tokens=3, total_tokens=5))

    def query(self, **kwargs):
        return self.namespace["query_json"]("Generate code", "test-model", 100, self.metrics, **kwargs)

    def test_invalid_code_is_retried_and_usage_counted(self):
        for invalid in ({}, {"code": ""}, {"code": "  "}, {"code": None}, {"code": 42}):
            with self.subTest(invalid=invalid):
                self.setUp()
                self.completion.side_effect = [self.response(json.dumps(invalid)),
                                               self.response('{"code": "print(1)"}')]
                self.assertEqual(self.query(require_code=True), {"code": "print(1)"})
                self.assertEqual(self.metrics["api_calls"], 2)
                self.assertEqual(self.metrics["total_tokens"], 10)
                self.assertIn("previous response was invalid", self.completion.call_args.kwargs["messages"][0]["content"])

    def test_invalid_code_exhausts_bounded_retries(self):
        self.completion.return_value = self.response('{"code": ""}')
        with self.assertRaisesRegex(ValueError, "after 3 attempts.*nonempty.*finish_reason='stop'"):
            self.query(require_code=True)
        self.assertEqual(self.metrics["api_calls"], 3)

    def test_non_code_json_is_still_accepted(self):
        self.completion.return_value = self.response('{"score": 0.8}')
        self.assertEqual(self.query(), {"score": 0.8})

    def test_malformed_json_is_retried(self):
        self.completion.side_effect = [self.response('{"code":'), self.response('{"code": "print(1)"}')]
        self.assertEqual(self.query(require_code=True), {"code": "print(1)"})


if __name__ == "__main__":
    unittest.main()
