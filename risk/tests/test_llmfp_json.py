"""Offline regression tests for every LLMFP response stage."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

PATH = Path(__file__).resolve().parents[1] / 'src/Methods/LLMFP/LLMFP.py'
spec = importlib.util.spec_from_file_location('llmfp_json_test_target', PATH)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)

DEFINER = {
    'objects': ['Red_A'], 'predicates': ['unoccupied(Red_A)'],
    'decision_variables': [{'territory': 'Red_A', 'troops': 3}],
    'constraints': ['Positive troops'], 'goal': 'Secure Red',
}
VARIABLE = {'name': 'Red_A', 'SMT_variable': 'Int', 'number_of_variables': 3,
            'data_source': 'Risk', 'value': None, 'specific_requirement': 'integer >= 1'}


def response(content, finish_reason='stop'):
    return SimpleNamespace(
        usage={'prompt_tokens': 10, 'completion_tokens': 5, 'total_tokens': 15},
        choices=[SimpleNamespace(message=SimpleNamespace(content=content), finish_reason=finish_reason)],
    )


class JsonOutputTests(unittest.TestCase):
    def llm(self):
        return module.TrackedLLM('openrouter/deepseek/deepseek-v3.2', module.Metrics())

    def test_all_stages_retry_and_preserve_saved_types(self):
        stages = {
            'definer': (DEFINER, lambda llm: module.call_definer('intent', 'map', '', llm)),
            'formulator': ({'variables': [VARIABLE]}, lambda llm: module.call_formulator('{}', llm)),
            'code_generator': ({'code': 'print("Red_A: 3")'}, lambda llm: module.call_code_generator([], llm)),
            'code_fixer': ({'code': 'print("Red_A: 3")'}, lambda llm: module.call_code_fixer('bad', 'error', llm)),
        }
        for stage, (valid, call) in stages.items():
            with self.subTest(stage=stage):
                llm = self.llm()
                outputs = [response(''), response('{"bad": invalid}'),
                           response('```json\n' + json.dumps(valid) + '\n```')]
                with patch.object(module, 'completion', side_effect=outputs) as complete:
                    result = call(llm)
                self.assertEqual(llm.metrics.llm_calls, 3)
                self.assertEqual(llm.metrics.total_tokens, 45)
                kwargs = complete.call_args.kwargs
                self.assertEqual(kwargs['response_format']['type'], 'json_schema')
                self.assertTrue(kwargs['extra_body']['provider']['require_parameters'])
                if stage == 'formulator':
                    self.assertEqual(result, [VARIABLE])
                elif stage == 'definer':
                    self.assertEqual(json.loads(result)['decision_variables'], [['Red_A', 3]])
                else:
                    self.assertEqual(json.loads(result), valid)

    def test_bad_values_exhaust_bounded_retries(self):
        for troops in [None, -1, 0, True, ', 4']:
            with self.subTest(troops=troops):
                invalid = dict(DEFINER, decision_variables=[{'territory': 'Red_A', 'troops': troops}])
                llm = self.llm()
                with patch.object(module, 'completion', return_value=response(json.dumps(invalid))):
                    with self.assertRaisesRegex(module.ModelOutputError, 'definer output invalid after 3 attempts'):
                        module.call_definer('intent', 'map', '', llm)
                self.assertEqual(llm.metrics.llm_calls, 3)

    def test_missing_fields_and_truncation_retry(self):
        outputs = [response('{"code": null}'), response('{"code":"partial"}', 'length'),
                   response('{"code":"print(3)"}')]
        with patch.object(module, 'completion', side_effect=outputs):
            self.assertEqual(json.loads(module.call_code_generator([], self.llm()))['code'], 'print(3)')

    def test_extraction_preserves_code_and_outer_container(self):
        data = {'code': 'print("```json")\nprint("Red_A: 3")'}
        self.assertEqual(module.extract_json('Here is JSON: ' + json.dumps(data)), data)
        with self.assertRaises(ValueError):
            module.extract_json('{"broken": invalid, "nested": {"code": "valid"}}')

    def test_fixer_recovery_in_execution_loop(self):
        with patch.object(module, 'run_code_safely', side_effect=[
            {'success': False, 'error': 'bad code'}, {'success': True, 'output': 'Red_A: 3'}
        ]), patch.object(module, 'completion', side_effect=[response('not json'), response('{"code":"print(3)"}')]):
            llm = self.llm()
            result = module.execute_with_retries('bad', llm)
        self.assertTrue(result['success'])
        self.assertEqual(llm.metrics.llm_calls, 2)


if __name__ == '__main__':
    unittest.main()
