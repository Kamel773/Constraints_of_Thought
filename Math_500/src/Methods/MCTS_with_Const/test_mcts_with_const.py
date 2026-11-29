"""Offline search tests; no model requests or dataset downloads."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('constraint_mcts', Path(__file__).with_name('MCTS_with_Const.py'))
mcts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mcts)


def response(value):
    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps(value)),
                           finish_reason='stop')], usage=SimpleNamespace(prompt_tokens=1, completion_tokens=1, total_tokens=2))


class ConstraintSearchTests(unittest.TestCase):
    def fake_request(self, prompt, model, temperature, validator):
        if validator is mcts.validate_constraints:
            return response({'checks': [{'constraint': 'Find result'}]})
        if validator is mcts.validate_step:
            return response({'Step': 'Compute the assigned quantity.', 'Confidence': 0.5})
        if validator is mcts.validate_score:
            return response({'score': 0.8})
        if validator is mcts.validate_solution:
            self.assertIn('Frozen constraints:', prompt)
            return response({'response': 'Calculated result', 'variables': {'result': '2'}, 'answer': '2'})
        return response({'answer': 'yes'})

    def test_depth_and_budget_extension(self):
        checks = [{'id': i, 'constraint': f'condition {i}'} for i in range(1, 6)]
        with patch.object(mcts, 'request_valid_response', side_effect=self.fake_request), patch.object(mcts, 'MAX_ROLLOUTS', 1):
            root, trace, usages, expansions = mcts.run_search('Question', 'fake', checks)
        self.assertEqual(expansions, 5)
        nodes = mcts.tree_nodes(root)
        self.assertTrue(all(node.depth <= 5 for node in nodes))
        for node in nodes[1:]:
            self.assertEqual(node.constraint, checks[node.depth - 1])
        path = mcts.optimal_full_path(root, 5)
        self.assertEqual(len(path), 5)
        self.assertEqual([step['constraint'] for step in path], checks)
        json.dumps(mcts.serialize_tree(root, 5))
        self.assertTrue(all(not node.children for node in nodes if node.depth == 5))

    def test_exhausted_tree_stops(self):
        with patch.object(mcts, 'request_valid_response', side_effect=self.fake_request):
            root, _, _, expansions = mcts.run_search('Question', 'fake', [{'constraint': 'one'}])
        self.assertEqual(expansions, 1)
        self.assertEqual(len(mcts.optimal_full_path(root, 1)), 1)

    def test_stops_at_first_complete_path_with_other_branches_open(self):
        checks = [{'constraint': 'first'}, {'constraint': 'second'}]
        with patch.object(mcts, 'request_valid_response', side_effect=self.fake_request) as request:
            root, _, _, expansions = mcts.run_search('Question', 'fake', checks)
        self.assertEqual(expansions, 2)
        self.assertEqual(request.call_count, 2 * expansions * mcts.BRANCH_FACTOR)
        for call in request.call_args_list[-4:]:
            self.assertIn('Previous steps: ["Compute the assigned quantity."]\n', call.args[0])
        self.assertTrue(any(not node.children for node in root.children))
        self.assertEqual([step['constraint'] for step in mcts.optimal_full_path(root, 2)], checks)

    def test_complete_path_uses_local_scores(self):
        root = mcts.Node()
        for i, scores in enumerate(((0.9, 0.2), (0.6, 0.8))):
            parent = mcts.Node(str(i), parent=root)
            parent.step_score = scores[0]
            parent.value = 1 if i == 0 else 0
            root.children.append(parent)
            leaf = mcts.Node(str(i), parent=parent)
            leaf.step_score = scores[1]
            parent.children.append(leaf)
        self.assertEqual(mcts.optimal_full_path(root, 2)[0]['Step'], '1')

    def test_extraction_preserves_free_form_checks(self):
        plan = {'checks': [{'constraint': 'A free-form constraint'}]}
        with patch.object(mcts, 'completion', return_value=response(plan)) as call:
            self.assertEqual(mcts.generate_constraints('Question', 'fake')[0], plan)
            self.assertEqual(call.call_count, 1)
        with patch.object(mcts, 'completion', return_value=response({'checks': []})) as call:
            with self.assertRaisesRegex(mcts.ModelResponseError, 'constraint extraction: Expected a nonempty checks list after 3 attempts'):
                mcts.generate_constraints('Question', 'fake')
            self.assertEqual(call.call_count, 3)

    def test_extraction_retries_unreadable_responses(self):
        plan = {'checks': [{'constraint': 'Find result'}]}
        malformed = response(None)
        malformed.choices[0].message.content = '{bad json'
        for invalid in (malformed, response({}), response({'checks': []}),
                        SimpleNamespace(choices=[], usage=None)):
            with self.subTest(invalid=invalid), patch.object(
                    mcts, 'completion', side_effect=[invalid, response(plan)]) as call:
                self.assertEqual(mcts.generate_constraints('Question', 'fake')[0], plan)
                self.assertEqual(call.call_count, 2)
                self.assertEqual(call.call_args.kwargs['temperature'], 0.0)
                self.assertIn('Previous attempt failed validation', call.call_args.kwargs['messages'][0]['content'])

    def test_extraction_retries_truncated_valid_json(self):
        plan = {'checks': [{'constraint': 'Find result'}]}
        truncated = response(plan)
        truncated.choices[0].finish_reason = 'length'
        with patch.object(mcts, 'completion', side_effect=[truncated, response(plan)]) as call:
            self.assertEqual(mcts.generate_constraints('Question', 'fake')[0], plan)
            self.assertEqual(call.call_count, 2)

    def test_saved_record(self):
        plan = {'checks': [{'constraint': 'Find result'}]}
        with patch.object(mcts, 'completion', return_value=response(plan)), patch.object(
                mcts, 'request_valid_response', side_effect=self.fake_request):
            result = mcts.generate_example(0, {'problem': 'Question', 'answer': '2'}, 'fake')
        for key in ('constraints_of_thought', 'mcts_tree', 'optimal_path', 'final_solution', 'predicted_answer'):
            self.assertIn(key, result)
        self.assertEqual(result['constraints_of_thought'], plan)
        self.assertEqual(result['Correct'], 'yes')
        json.dumps(result)

    def test_generation_cli(self):
        args = mcts.parse_args(['--stage', 'generation', '--run-id', '1', '--limit', '30'])
        self.assertEqual((args.stage, args.run_id, args.limit), ('generation', 1, 30))
        dataset = unittest.mock.MagicMock()
        dataset.__len__.return_value = 500
        subset = dataset.select.return_value
        with patch.object(mcts, 'load_dataset', return_value=dataset), patch.object(
                mcts, 'run_experiment', return_value=0) as run:
            self.assertEqual(mcts.main(['--stage', 'generation', '--run-id', '1', '--limit', '30']), 0)
        dataset.select.assert_called_once_with(range(30))
        self.assertEqual(run.call_count, len(mcts.MODELS))
        run.assert_called_with(subset, mcts.MODELS[-1], 1)

    def baseline(self, example_id=0):
        return {'example_id': example_id, 'problem': f'Question {example_id}', 'ground_truth': '2',
                'predicted_answer': '1', 'Correct': 'no', 'optimal_path': [],
                'constraints_of_thought': {'checks': [dict(id=1, intent='Answer', constraint='result=2',
                    helper='value_equals', args={'variable': 'result'}, expected='2')]},
                'final_solution': {'response': 'Original', 'variables': {'result': '1'}, 'answer': '1'}}

    def test_refinement_checks_original_only(self):
        baseline = self.baseline()
        real_checker = mcts.mathematical_checks.run_checks
        with patch.object(mcts.mathematical_checks, 'run_checks', wraps=real_checker) as checker, patch.object(
                mcts, 'request_valid_response', side_effect=self.fake_request):
            result = mcts.refine_example(baseline, 'fake')
        checker.assert_called_once_with(baseline['final_solution'], baseline['constraints_of_thought']['checks'])
        self.assertEqual(result['initial_verification_results'][0]['status'], 'FAIL')
        self.assertEqual(result['final_solution']['answer'], '2')
        self.assertEqual(baseline['final_solution']['answer'], '1')
        self.assertNotIn('revised_verification_results', result)
        json.dumps(result)

    def test_invalid_constraints_become_feedback(self):
        solution = self.baseline()['final_solution']
        checks = [{'constraint': 'Free form'}, 'bad check']
        results = mcts.original_solution_checks(solution, checks)
        self.assertEqual([r['status'] for r in results], ['ERROR', 'ERROR'])

    def test_refinement_resume_and_limit(self):
        baseline = [self.baseline(0), self.baseline(1)]
        saved = []
        def load(path):
            return list(saved) if path.stem.endswith('_refinement') else baseline
        def save(path, rows):
            self.assertTrue(path.stem.endswith('_refinement'))
            saved[:] = rows
        with patch.object(mcts, 'load_results', side_effect=load), patch.object(
                mcts, 'save_results', side_effect=save), patch.object(
                mcts, 'request_valid_response', side_effect=self.fake_request) as request:
            self.assertEqual(mcts.run_refinement('fake', 1, 1), 0)
            first_count = request.call_count
            self.assertEqual(mcts.run_refinement('fake', 1, 1), 0)
            self.assertEqual(request.call_count, first_count)
        self.assertEqual([r['example_id'] for r in saved], [0])
        self.assertEqual(baseline[0]['final_solution']['answer'], '1')

    def test_refinement_cli_no_dataset_download(self):
        with patch.object(mcts, 'load_dataset') as dataset, patch.object(
                mcts, 'run_refinement', return_value=0) as run:
            self.assertEqual(mcts.main(['--stage', 'refinement', '--run-id', '1', '--limit', '30']), 0)
        dataset.assert_not_called()
        run.assert_called_with(mcts.MODELS[-1], 1, 30)

    def test_structured_final_answer(self):
        answer = {'type': 'set', 'items': ['-1', '1']}
        self.assertEqual(mcts.validate_solution(json.dumps({'response': 'Roots', 'variables': {}, 'answer': answer})), answer)


if __name__ == '__main__':
    unittest.main()
