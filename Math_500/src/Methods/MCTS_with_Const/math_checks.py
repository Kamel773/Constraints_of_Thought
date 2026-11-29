"""Deterministic MATH-500 checks over declarative solutions.

Requires SymPy. Model text is parsed with a small AST allowlist, never eval,
exec, sympify(text), or parse_expr. Unsupported mathematics remains unverified.
"""

import ast
from dataclasses import asdict, dataclass
import inspect
import re

import sympy as sp

MAX_TEXT = 500
MAX_NODES = 100
MAX_DEPTH = 20
MAX_INTEGER_DIGITS = 50
MAX_EXPONENT = 100
FUNCTIONS = {"sqrt": sp.sqrt, "abs": sp.Abs, "sin": sp.sin, "cos": sp.cos,
             "tan": sp.tan, "exp": sp.exp, "log": sp.log}
CONSTANTS = {"pi": sp.pi, "E": sp.E}


class Unverifiable(ValueError):
    """The available information or supported mathematics cannot decide a check."""


def variable_name(name):
    if (not isinstance(name, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name)
            or name.startswith("_") or name in FUNCTIONS or name in CONSTANTS):
        raise ValueError("Invalid or reserved variable name")
    return name


def expression(value, variables=None, allow_symbols=False):
    """Parse exact scalar arithmetic, optionally substituting named values."""
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError("Expected a scalar expression string or number")
    text = str(value).strip()
    if not text or len(text) > MAX_TEXT:
        raise ValueError("Empty or oversized expression")
    try:
        tree = ast.parse(text.replace('^', '**'), mode='eval')
    except (SyntaxError, RecursionError) as exc:
        raise ValueError("Invalid plain mathematical notation") from exc
    if sum(1 for _ in ast.walk(tree)) > MAX_NODES:
        raise ValueError("Expression is too complex")
    source = text.replace('^', '**')

    def parse(node, depth=0):
        if depth > MAX_DEPTH:
            raise ValueError("Expression nesting limit exceeded")
        visit = lambda child: parse(child, depth + 1)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            token = ast.get_source_segment(source, node)
            if len(re.sub(r'[^0-9]', '', token)) > MAX_INTEGER_DIGITS:
                raise ValueError("Numeric literal is too large")
            # Bound scientific notation before constructing an exact rational.
            exponent = re.search(r'[eE]([+-]?\d+)$', token)
            if exponent and abs(int(exponent[1])) > MAX_EXPONENT:
                raise ValueError("Decimal exponent is too large")
            try:
                return sp.Rational(token)
            except (ValueError, TypeError) as exc:
                raise ValueError("Invalid numeric literal") from exc
        if isinstance(node, ast.Name):
            if node.id in CONSTANTS:
                return CONSTANTS[node.id]
            variable_name(node.id)
            if variables is not None and node.id in variables:
                return expression(variables[node.id])
            if allow_symbols:
                return sp.Symbol(node.id)
            raise Unverifiable(f"Missing solution variable: {node.id}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            item = visit(node.operand)
            return -item if isinstance(node.op, ast.USub) else item
        if isinstance(node, ast.BinOp) and type(node.op) in (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow):
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                if right.is_zero is True:
                    raise ValueError("Division by zero")
                return left / right
            # Limit explicit powers, including nested powers, before evaluation.
            if right.free_symbols or right.is_real is not True:
                raise Unverifiable("Only bounded real numeric exponents are supported")
            if abs(right) > MAX_EXPONENT:
                raise ValueError("Power exponent is too large")
            if left.is_Rational and right.is_Rational:
                if max(abs(left.p).bit_length(), left.q.bit_length()) * max(1, abs(float(right))) > 4096:
                    raise ValueError("Power result is too large")
            return left ** right
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in FUNCTIONS and len(node.args) == 1 and not node.keywords):
            argument = visit(node.args[0])
            # Keep transcendental expressions unevaluated to avoid expensive
            # automatic evaluation of adversarial nested calls.
            if node.func.id == 'sqrt':
                return sp.Pow(argument, sp.Rational(1, 2))
            return FUNCTIONS[node.func.id](argument, evaluate=False)
        raise ValueError("Only approved mathematical operations and functions are allowed")

    result = parse(tree.body)
    if result.has(sp.nan, sp.zoo, sp.oo, -sp.oo) or result.is_finite is False:
        raise ValueError("Expression must be finite and defined")
    return result


def number(value):
    return expression(value)


def numeric_string(value):
    return str(number(value))


def scalar_equal(left, right):
    def elementary_values(value):
        replacements = {}
        for call in value.atoms(sp.Function):
            argument = call.args[0]
            coefficient = argument / sp.pi
            # Evaluate elementary special values only; nested transcendental
            # expressions stay unevaluated.
            simple = (argument.is_Rational and abs(argument) <= MAX_EXPONENT)
            angle = (call.func in (sp.sin, sp.cos, sp.tan)
                     and coefficient.is_Rational and abs(coefficient) <= MAX_EXPONENT)
            if simple or angle:
                replacements[call] = call.func(argument)
        result = value.xreplace(replacements)
        if result.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
            raise ValueError("Expression is undefined")
        return result

    left, right = elementary_values(left), elementary_values(right)
    if left == right:
        return True
    # Avoid unrestricted simplify/equals: their running time is unbounded.
    # Exact arithmetic and bounded polynomial/rational normalization cover the
    # initial checker; harder transcendental identities remain unverified.
    residual = left - right
    if sp.count_ops(residual) <= MAX_NODES and not residual.has(sp.Function):
        residual = sp.cancel(residual)
    if residual.is_zero is True:
        return True
    if residual.is_zero is False:
        return False
    raise Unverifiable("Symbolic equality is inconclusive")


def validate_value(value):
    if isinstance(value, dict):
        if set(value) != {'type', 'items'} or value['type'] not in ('tuple', 'set'):
            raise ValueError("Expected a tuple or finite-set value")
        if not isinstance(value['items'], list) or len(value['items']) > 50:
            raise ValueError("Expected at most 50 scalar items")
        for item in value['items']:
            expression(item)
    else:
        expression(value)


def values_equal(left, right):
    if not isinstance(left, dict) and not isinstance(right, dict):
        return scalar_equal(expression(left), expression(right))
    validate_value(left)
    validate_value(right)
    if not isinstance(left, dict) or not isinstance(right, dict) or left['type'] != right['type']:
        return False
    a, b = left['items'], right['items']
    if left['type'] == 'tuple':
        if len(a) != len(b):
            return False
        outcomes = []
        for x, y in zip(a, b):
            try:
                outcomes.append(values_equal(x, y))
            except Unverifiable:
                outcomes.append(None)
        if False in outcomes:
            return False
        if None in outcomes:
            raise Unverifiable("Tuple equality is inconclusive")
        return True
    # Set membership ignores order and duplicates. Uncertain membership is not
    # interpreted as either presence or absence.
    uncertain = False
    for source, target in ((a, b), (b, a)):
        for item in source:
            found, unknown = False, False
            for other in target:
                try:
                    if values_equal(item, other):
                        found = True
                        break
                except Unverifiable:
                    unknown = True
            if not found and not unknown:
                return False
            uncertain |= not found
    if uncertain:
        raise Unverifiable("Finite-set equality is inconclusive")
    return True


def operand(spec, variables):
    if not isinstance(spec, dict) or len(spec) != 1:
        raise ValueError("Operand requires exactly variable or literal")
    if 'literal' in spec:
        return expression(spec['literal'])
    if 'variable' not in spec:
        raise ValueError("Unknown operand key")
    name = variable_name(spec['variable'])
    if name not in variables:
        raise Unverifiable(f"Missing solution variable: {name}")
    return expression(variables[name])


def value_equals(solution, variable):
    return operand({'variable': variable}, solution['variables'])


def expression_equals(solution, left, right):
    return scalar_equal(expression(left, solution['variables']), expression(right, solution['variables']))


def relation_value(solution, operator, operands):
    values = [operand(item, solution['variables']) for item in operands]
    if operator == 'add':
        return sum(values)
    if operator == 'subtract':
        return values[0] - values[1]
    if operator == 'multiply':
        return sp.prod(values)
    if operator == 'divide':
        if values[1].is_zero is True:
            raise ValueError("Division by zero")
        return values[0] / values[1]
    result = values[0]
    for item in values[1:]:
        choose_item = compare(item, 'gt' if operator == 'maximum' else 'lt', result)
        if choose_item:
            result = item
    return result


def relation_holds(solution, target, operator, operands):
    return scalar_equal(value_equals(solution, target), relation_value(solution, operator, operands))


def compare(left, operator, right):
    if operator == 'eq':
        return scalar_equal(left, right)
    if left.is_real is not True or right.is_real is not True:
        raise Unverifiable("Ordering requires real scalar values")
    result = {'lt': sp.Lt, 'le': sp.Le, 'ge': sp.Ge, 'gt': sp.Gt}[operator](left, right)
    if result is sp.true:
        return True
    if result is sp.false:
        return False
    raise Unverifiable("Symbolic comparison is inconclusive")


def comparison_holds(solution, left, operator, right):
    return compare(operand(left, solution['variables']), operator, operand(right, solution['variables']))


def value_in_range(solution, variable, minimum=None, maximum=None,
                   minimum_inclusive=True, maximum_inclusive=True):
    value = value_equals(solution, variable)
    if minimum is not None and not compare(value, 'ge' if minimum_inclusive else 'gt', expression(minimum)):
        return False
    return maximum is None or compare(value, 'le' if maximum_inclusive else 'lt', expression(maximum))


def is_integer(solution, variable):
    result = value_equals(solution, variable).is_integer
    if result is None:
        raise Unverifiable("Integrality is inconclusive")
    return bool(result)


def answer_matches(solution, variable):
    variable_name(variable)
    if variable not in solution['variables']:
        raise Unverifiable(f"Missing solution variable: {variable}")
    return values_equal(solution['answer'], solution['variables'][variable])


REGISTRY = {fn.__name__: fn for fn in (value_equals, relation_holds, expression_equals,
            comparison_holds, value_in_range, is_integer, answer_matches)}


def validate_specs(checks):
    if not isinstance(checks, list) or not checks or len(checks) > 200:
        raise ValueError("Expected 1 to 200 checks")
    ids = set()
    for check in checks:
        if not isinstance(check, dict):
            raise ValueError("Check must be an object")
        cid = check.get('id')
        if type(cid) is not int or cid < 1 or cid in ids:
            raise ValueError("Check IDs must be unique positive integers")
        ids.add(cid)
        for key in ('intent', 'constraint'):
            if not isinstance(check.get(key), str) or not check[key].strip():
                raise ValueError(f"Missing {key}")
        helper = check.get('helper')
        if helper == 'unsupported':
            if not isinstance(check.get('reason'), str) or not check['reason'].strip():
                raise ValueError("Unsupported check needs a reason")
            continue
        if helper not in REGISTRY or not isinstance(check.get('args'), dict):
            raise ValueError("Unknown helper or invalid args")
        args = check['args']
        try:
            inspect.signature(REGISTRY[helper]).bind(None, **args)
        except TypeError as exc:
            raise ValueError(str(exc)) from exc
        for key in ('variable', 'target'):
            if key in args:
                variable_name(args[key])
        if helper == 'value_equals':
            expression(check.get('expected'))
        elif check.get('expected') is not True:
            raise ValueError("Logical checks require expected=true")
        if helper == 'relation_holds':
            op, items = args['operator'], args['operands']
            if op not in ('add', 'subtract', 'multiply', 'divide', 'maximum', 'minimum'):
                raise ValueError("Unknown relation operator")
            if not isinstance(items, list) or len(items) > 50:
                raise ValueError("Invalid operands")
            minimum = 1 if op in ('maximum', 'minimum') else 2
            if len(items) < minimum or (op in ('subtract', 'divide') and len(items) != 2):
                raise ValueError("Wrong operand count")
            for item in items:
                _validate_operand(item)
        if helper == 'comparison_holds':
            if args['operator'] not in ('lt', 'le', 'eq', 'ge', 'gt'):
                raise ValueError("Unknown comparison operator")
            _validate_operand(args['left'])
            _validate_operand(args['right'])
        if helper == 'expression_equals':
            for key in ('left', 'right'):
                if not isinstance(args[key], str):
                    raise ValueError("Equation expressions must be strings")
                expression(args[key], allow_symbols=True)
        if helper == 'value_in_range':
            low, high = args.get('minimum'), args.get('maximum')
            if low is None and high is None:
                raise ValueError("Range needs a bound")
            for key in ('minimum_inclusive', 'maximum_inclusive'):
                if key in args and type(args[key]) is not bool:
                    raise ValueError("Inclusivity flags must be booleans")
            for bound in (low, high):
                if bound is not None:
                    expression(bound)
            if low is not None and high is not None and compare(expression(low), 'gt', expression(high)):
                raise ValueError("Reversed range")
    return checks


def _validate_operand(spec):
    try:
        operand(spec, {})
    except Unverifiable:
        pass


def validate_solution(solution):
    if not isinstance(solution, dict) or not isinstance(solution.get('variables'), dict):
        raise ValueError("Solution requires a variables object")
    if not isinstance(solution.get('response'), str) or not solution['response'].strip():
        raise ValueError("Solution requires a nonempty response")
    if len(solution['variables']) > 200:
        raise ValueError("Too many solution variables")
    for name, value in solution['variables'].items():
        variable_name(name)
        try:
            validate_value(value)
        except Unverifiable as exc:
            raise ValueError(f"Variable {name} must have an independently computed value") from exc
    if 'answer' not in solution:
        raise ValueError("Missing answer")
    # Unsupported answer forms may remain strings, as promised by prompts.md.
    # They can be displayed but never pass a supported scalar check by accident.
    answer = solution['answer']
    if isinstance(answer, str):
        if not answer.strip() or len(answer) > MAX_TEXT or any(ord(c) < 32 for c in answer):
            raise ValueError("Empty, oversized, or malformed answer")
    else:
        validate_value(answer)
    return solution


@dataclass
class Result:
    id: object
    intent: str
    helper: str
    status: str
    measured: object = None
    expected: object = None
    message: str = ''


def run_checks(solution, checks):
    """Return JSON-serializable per-check results without calling any model."""
    validate_solution(solution)
    # Validate the collection as well as each entry to catch duplicate IDs.
    validate_specs(checks)
    results = []
    for check in checks:
        result = Result(check['id'], check['intent'], check['helper'], 'ERROR',
                        expected=check.get('expected'))
        try:
            if result.helper == 'unsupported':
                raise Unverifiable(check['reason'])
            if result.helper == 'answer_matches':
                try:
                    validate_value(solution['answer'])
                except (ValueError, Unverifiable) as exc:
                    raise Unverifiable("Answer representation is unsupported") from exc
            measured = REGISTRY[result.helper](solution, **check['args'])
            if result.helper == 'value_equals':
                result.measured = str(measured)
                passed = scalar_equal(measured, expression(result.expected))
            else:
                result.measured = measured
                passed = measured
            result.status = 'PASS' if passed else 'FAIL'
            result.message = 'Condition verified' if passed else 'Condition does not hold'
        except Unverifiable as exc:
            result.status, result.message = 'UNVERIFIED', str(exc)
        except (ValueError, TypeError, KeyError, ZeroDivisionError, OverflowError, RecursionError) as exc:
            result.message = f'{type(exc).__name__}: {exc}'
        results.append(asdict(result))
    return results


def feedback_text(results):
    return '\n'.join(f"{r['id']} {r['status']}: {r['intent']}; measured={r['measured']}; "
                     f"expected={r['expected']}; {r['message']}" for r in results if r['status'] != 'PASS')


def coverage(results):
    return sum(r['status'] in ('PASS', 'FAIL') for r in results) / len(results) if results else 0.0
