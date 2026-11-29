"""Focused regression tests; run with python -m unittest discover -s this_folder."""
import json
import unittest

from math_checks import (Unverifiable, expression, values_equal, validate_specs,
                         validate_solution, run_checks, coverage, feedback_text)


def check(helper, args, expected=True, **extra):
    return dict(id=1, intent='Test condition', constraint='Test relationship',
                helper=helper, args=args, expected=expected, **extra)


class MathChecksTests(unittest.TestCase):
    def setUp(self):
        self.solution = dict(response='Exact calculation', variables={'x': 'sqrt(2)', 'n': '2'}, answer='sqrt(2)')

    def status(self, spec, solution=None):
        return run_checks(solution or self.solution, [spec])[0]['status']

    def test_exact_arithmetic(self):
        self.assertTrue(values_equal('0.1 + 0.2', '3/10'))
        self.assertTrue(values_equal('sqrt(8)/2', 'sqrt(2)'))
        self.assertTrue(values_equal('sin(pi/2)', '1'))
        self.assertFalse(values_equal('1/3', '0.333333'))

    def test_substitution(self):
        self.assertEqual(self.status(check('expression_equals', {'left': 'x^2', 'right': 'n'})), 'PASS')
        self.assertEqual(self.status(check('expression_equals', {'left': 'x^2', 'right': '3'})), 'FAIL')
        self.assertEqual(self.status(check('expression_equals', {'left': 'missing', 'right': '3'})), 'UNVERIFIED')

    def test_stated_value(self):
        self.assertEqual(self.status(check('value_equals', {'variable': 'n'}, '2')), 'PASS')
        self.assertEqual(self.status(check('value_equals', {'variable': 'n'}, '3')), 'FAIL')

    def test_all_relations(self):
        for op, result in [('add', '4'), ('subtract', '0'), ('multiply', '4'), ('divide', '1'),
                           ('maximum', '2'), ('minimum', '2')]:
            solution = dict(response='Calculation', variables={'r': result}, answer=result)
            spec = check('relation_holds', {'target': 'r', 'operator': op,
                         'operands': [{'literal': '2'}, {'literal': '2'}]})
            self.assertEqual(self.status(spec, solution), 'PASS')

    def test_domains(self):
        self.assertEqual(self.status(check('is_integer', {'variable': 'x'})), 'FAIL')
        self.assertEqual(self.status(check('is_integer', {'variable': 'n'})), 'PASS')
        spec = check('value_in_range', {'variable': 'n', 'minimum': '2', 'maximum': '3'})
        self.assertEqual(self.status(spec), 'PASS')
        spec['args']['minimum_inclusive'] = False
        self.assertEqual(self.status(spec), 'FAIL')
        self.assertEqual(self.status(check('comparison_holds', {'left': {'variable': 'x'},
                         'operator': 'gt', 'right': {'literal': '0'}})), 'PASS')

    def test_answer_and_missing_values(self):
        self.assertEqual(self.status(check('answer_matches', {'variable': 'x'})), 'PASS')
        self.assertEqual(self.status(check('answer_matches', {'variable': 'missing'})), 'UNVERIFIED')

    def test_structured_values(self):
        value = lambda kind, items: {'type': kind, 'items': items}
        self.assertTrue(values_equal(value('set', ['1', '2', '2']), value('set', ['2', '1'])))
        self.assertFalse(values_equal(value('tuple', ['1', '2']), value('tuple', ['2', '1'])))
        self.assertFalse(values_equal(value('tuple', ['1']), value('set', ['1'])))
        self.assertTrue(values_equal(value('set', []), value('set', [])))
        self.assertFalse(values_equal(value('set', []), value('set', ['1'])))
        solution = dict(response='Roots', variables={'roots': value('set', ['-1', '1'])},
                        answer=value('set', ['1', '-1']))
        self.assertEqual(self.status(check('answer_matches', {'variable': 'roots'}), solution), 'PASS')

    def test_unsupported_and_error(self):
        self.assertEqual(self.status(check('unsupported', {}, reason='Completeness needs proof')), 'UNVERIFIED')
        spec = check('expression_equals', {'left': '1/n', 'right': '1'})
        solution = dict(response='Calculation', variables={'n': '0'}, answer='0')
        self.assertEqual(self.status(spec, solution), 'ERROR')
        solution['answer'] = '(0, 1]'
        self.assertEqual(self.status(check('answer_matches', {'variable': 'n'}), solution), 'UNVERIFIED')

    def test_reject_unsafe_or_oversized_expressions(self):
        for text in ["__import__('os')", 'x.__class__', '[1,2]', '(lambda: 1)()',
                     'sqrt(x=2)', '2**10000', '1e99999', '1/0', 'True', '2x']:
            with self.subTest(text=text), self.assertRaises((ValueError, Unverifiable)):
                expression(text)

    def test_schema_errors(self):
        specs = [check('is_integer', {'variable': 'n'}, False),
                 check('relation_holds', {'target': 'n', 'operator': 'divide', 'operands': []}),
                 check('value_in_range', {'variable': 'n'}),
                 check('value_in_range', {'variable': 'n', 'minimum': '3', 'maximum': '1'}),
                 check('comparison_holds', {'left': {'variable': 'n', 'literal': '2'},
                       'operator': 'eq', 'right': {'literal': '2'}})]
        for spec in specs:
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                validate_specs([spec])
        with self.assertRaises(ValueError):
            validate_specs([check('is_integer', {'variable': 'n'})] * 2)
        with self.assertRaises(ValueError):
            validate_solution(dict(response='Explanation', variables={'n': True}, answer='1'))

    def test_reporting(self):
        specs = [check('is_integer', {'variable': 'x'}),
                 dict(id=2, intent='Proof', constraint='All roots', helper='unsupported', reason='Needs proof')]
        results = run_checks(self.solution, specs)
        json.dumps(results)
        self.assertEqual(coverage(results), 0.5)
        self.assertIn('FAIL', feedback_text(results))
        self.assertIn('UNVERIFIED', feedback_text(results))


if __name__ == '__main__':
    unittest.main()
