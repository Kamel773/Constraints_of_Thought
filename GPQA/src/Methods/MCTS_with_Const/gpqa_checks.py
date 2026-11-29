"""Deterministic GPQA checks over declared quantities and scientific relationships.

The bounded arithmetic parser is adapted from this repository's math_checks.py.
No model calls or execution of generated code. A pass establishes only the
supplied condition, not the scientific validity of a model-selected premise.
"""

import ast
import inspect
import re
from collections import Counter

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
            if variables is not None and node.id in variables and node.id in CONSTANTS:
                raise Unverifiable(f"Variable name conflicts with a mathematical constant: {node.id}")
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


def close(left, right, absolute_tolerance="0", relative_tolerance="0"):
    absolute, relative = expression(absolute_tolerance), expression(relative_tolerance)
    for tolerance in (absolute, relative):
        if tolerance.is_real is not True or tolerance.is_nonnegative is not True:
            raise ValueError("Tolerances must be finite nonnegative real numbers")
    if absolute == 0 and relative == 0:
        return scalar_equal(left, right)
    return compare(abs(left - right), "le", absolute + relative * abs(right))


def compare(left, operator, right):
    if operator == "eq":
        return scalar_equal(left, right)
    operations = {"lt": sp.Lt, "le": sp.Le, "ge": sp.Ge, "gt": sp.Gt}
    if operator not in operations:
        raise ValueError("Unsupported comparison operator")
    if left.is_real is not True or right.is_real is not True:
        raise Unverifiable("Comparison requires real quantities")
    outcome = operations[operator](left, right)
    if outcome is sp.true:
        return True
    if outcome is sp.false:
        return False
    raise Unverifiable("Comparison is inconclusive")


def variables(solution):
    values = solution.get("variables")
    if not isinstance(values, dict):
        raise Unverifiable("Solution has no structured variables; regenerate the baseline")
    if len(values) > 200:
        raise ValueError("Too many solution variables")
    return values


def expression_equals(solution, left, right, absolute_tolerance="0", relative_tolerance="0"):
    values = variables(solution)
    return close(expression(left, values), expression(right, values),
                 absolute_tolerance, relative_tolerance)


def comparison_holds(solution, left, operator, right):
    values = variables(solution)
    return compare(expression(left, values), operator, expression(right, values))


def value_in_range(solution, variable, minimum=None, maximum=None):
    variable_name(variable)
    if minimum is None and maximum is None:
        raise ValueError("A range requires a bound")
    low = expression(minimum) if minimum is not None else None
    high = expression(maximum) if maximum is not None else None
    if low is not None and high is not None and compare(low, "gt", high):
        raise ValueError("Range bounds are reversed")
    value = expression(variable, variables(solution))
    return ((low is None or compare(value, "ge", low))
            and (high is None or compare(value, "le", high)))


def conservation_holds(solution, before, after, absolute_tolerance="0", relative_tolerance="0"):
    """Check the declared balance, without asserting the law applies to the system."""
    return expression_equals(solution, before, after, absolute_tolerance, relative_tolerance)


# Unit expressions deliberately accept SI base units only. Numeric values used
# in arithmetic must already be converted to SI; dimensional checks do not convert.
BASE_UNITS = ("kg", "m", "s", "A", "K", "mol", "cd")
DIMENSIONLESS = (0,) * len(BASE_UNITS)


class DimensionMismatch(ValueError):
    pass


def dimensions(text, names, *, unit_expression=False):
    """Bounded dimension algebra: +, -, *, /, integer powers, and sqrt."""
    if not isinstance(text, str) or not text.strip() or len(text) > MAX_TEXT:
        raise ValueError("Invalid dimensional expression")
    tree = ast.parse(text.replace("^", "**"), mode="eval")
    if sum(1 for _ in ast.walk(tree)) > MAX_NODES:
        raise ValueError("Dimensional expression is too complex")

    def walk(node, depth=0):
        if depth > MAX_DEPTH:
            raise ValueError("Dimensional expression nesting limit exceeded")
        visit = lambda item: walk(item, depth + 1)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            if unit_expression and node.value != 1:
                raise Unverifiable("Use SI base units without scale factors")
            return DIMENSIONLESS
        if isinstance(node, ast.Name):
            if node.id in names:
                return names[node.id]
            raise Unverifiable(f"Missing or unsupported unit: {node.id}")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            return visit(node.operand)
        if isinstance(node, ast.BinOp):
            left = visit(node.left)
            if isinstance(node.op, ast.Pow):
                exponent = expression(ast.get_source_segment(text.replace('^', '**'), node.right))
                if exponent.is_Integer is not True or abs(exponent) > MAX_EXPONENT:
                    raise Unverifiable("Unit powers require bounded integer exponents")
                return tuple(item * int(exponent) for item in left)
            right = visit(node.right)
            if isinstance(node.op, (ast.Add, ast.Sub)):
                if unit_expression:
                    raise ValueError("Unit strings cannot contain sums")
                if left != right:
                    raise DimensionMismatch("Addition or subtraction has incompatible dimensions")
                return left
            if isinstance(node.op, (ast.Mult, ast.Div)):
                sign = -1 if isinstance(node.op, ast.Div) else 1
                return tuple(a + sign * b for a, b in zip(left, right))
        if (not unit_expression and isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name) and node.func.id == "sqrt"
                and len(node.args) == 1 and not node.keywords):
            return tuple(sp.Rational(item, 2) for item in visit(node.args[0]))
        raise Unverifiable("Unsupported dimensional operation")

    return walk(tree.body)


def units_compatible(solution, left, right):
    units = solution.get("units")
    if not isinstance(units, dict):
        raise Unverifiable("Solution has no unit annotations")
    base = {name: tuple(int(i == index) for i in range(len(BASE_UNITS)))
            for index, name in enumerate(BASE_UNITS)}
    # Parse only referenced variables, so an unrelated unknown unit cannot hide
    # a decidable dimensional error elsewhere in the solution.
    names = set()
    for text in (left, right):
        if not isinstance(text, str) or len(text) > MAX_TEXT:
            raise ValueError("Invalid dimensional expression")
        tree = ast.parse(text.replace("^", "**"), mode="eval")
        names.update(node.id for node in ast.walk(tree) if isinstance(node, ast.Name))
    mapping = {}
    for name in names - {"sqrt"}:
        if name not in variables(solution):
            raise Unverifiable(f"Unit annotation has no computed variable: {name}")
        if name not in units:
            raise Unverifiable(f"Missing units for variable: {name}")
        mapping[name] = dimensions(units[name], base, unit_expression=True)
    try:
        return dimensions(left, mapping) == dimensions(right, mapping)
    except DimensionMismatch:
        return False


def answer_matches_option(solution, variable, options, absolute_tolerance="0", relative_tolerance="0"):
    """Options are question-derived numeric literals, not solver-owned mappings."""
    variable_name(variable)
    if not isinstance(options, dict) or set(options) != {"A", "B", "C", "D"}:
        raise ValueError("Expected fixed numeric values for all four options")
    answer = solution.get("answer")
    if answer not in options:
        raise ValueError("Invalid selected option")
    value = expression(variable, variables(solution))
    matches = [label for label, expected in options.items()
               if close(value, expression(expected), absolute_tolerance, relative_tolerance)]
    if len(matches) > 1:
        raise Unverifiable("More than one option matches within the declared tolerance")
    return matches == [answer]


def unsupported(solution, reason):
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("Unsupported checks require a reason")
    raise Unverifiable(reason)


REGISTRY = {fn.__name__: fn for fn in (
    expression_equals, comparison_holds, value_in_range, units_compatible,
    conservation_holds, answer_matches_option, unsupported,
)}


def validate_solution(solution):
    if not isinstance(solution, dict) or solution.get("answer") not in ("A", "B", "C", "D"):
        raise ValueError("Expected an A/B/C/D answer")
    if not isinstance(solution.get("response"), str) or not solution["response"].strip():
        raise ValueError("Expected solution reasoning")
    values = solution.get("variables")
    units = solution.get("units")
    if not isinstance(values, dict) or not isinstance(units, dict) or len(values) > 200 or len(units) > 200:
        raise ValueError("Expected bounded variables and units objects")
    for name, value in values.items():
        # Scientific notation may use names such as E, lambda, or LaTeX.
        # Keep them as data; the arithmetic parser still enforces its allowlist.
        if not isinstance(name, str) or not name.strip() or len(name) > MAX_TEXT:
            raise ValueError("Variable names must be nonempty bounded strings")
        # Validate representation here, not mathematical verifiability. Preserve
        # unsupported notation for per-check feedback instead of losing the answer.
        if (isinstance(value, bool) or not isinstance(value, (str, int, float))
                or not str(value).strip() or len(str(value)) > MAX_TEXT):
            raise ValueError("Variable values must be nonempty bounded scalar values")
    for name, unit in units.items():
        if not isinstance(name, str) or not name.strip() or len(name) > MAX_TEXT:
            raise ValueError("Unit annotation names must be nonempty bounded strings")
        if not isinstance(unit, str) or not unit.strip() or len(unit) > MAX_TEXT:
            raise ValueError("Unit annotations must be nonempty bounded strings")
    return solution


def run_checks(solution, checks):
    """Return one result per extracted check; malformed checks are never repaired."""
    if not isinstance(checks, list) or not checks:
        return [{"id": None, "intent": "Check extracted constraints", "helper": "unsupported",
                 "status": "UNVERIFIED", "measured": None, "expected": True,
                 "message": "No structured checks in baseline; regenerate it for verification"}]
    if len(checks) > 100:
        return [{"id": None, "intent": "Validate checks", "helper": "", "status": "ERROR",
                 "measured": None, "expected": None, "message": "Too many checks"}]
    ids = Counter(check.get("id") for check in checks
                  if isinstance(check, dict) and type(check.get("id")) is int)
    results = []
    for check in checks:
        item = check if isinstance(check, dict) else {}
        result = {"id": item.get("id"), "intent": item.get("intent", ""),
                  "helper": item.get("helper", ""), "status": "ERROR",
                  "measured": None, "expected": item.get("expected"), "message": ""}
        try:
            if not isinstance(solution, dict):
                raise ValueError("Solution must be an object")
            cid = item.get("id")
            if type(cid) is not int or cid < 1 or ids[cid] != 1:
                raise ValueError("Check IDs must be positive and unique")
            if not isinstance(item.get("intent"), str) or not item["intent"].strip():
                raise ValueError("Missing check intent")
            helper = item.get("helper")
            if not isinstance(helper, str) or helper not in REGISTRY:
                raise ValueError("Unknown helper")
            args = item.get("args")
            if not isinstance(args, dict) or item.get("expected") is not True:
                raise ValueError("Checks require args and expected=true")
            inspect.signature(REGISTRY[helper]).bind(solution, **args)
            measured = REGISTRY[helper](solution, **args)
            if type(measured) is not bool:
                raise ValueError("Check did not return a boolean")
            result.update(status="PASS" if measured else "FAIL", measured=measured,
                          message="Declared condition holds" if measured else "Declared condition does not hold")
        except Unverifiable as exc:
            result.update(status="UNVERIFIED", message=str(exc))
        except (ValueError, TypeError, KeyError, SyntaxError, ZeroDivisionError,
                OverflowError, RecursionError) as exc:
            result["message"] = f"{type(exc).__name__}: {exc}"
        results.append(result)
    return results


def feedback_text(results):
    return "\n".join(f"{r['id']} {r['status']}: {r['intent']}; {r['message']}"
                     for r in results if r["status"] != "PASS")


def coverage(results):
    return sum(r["status"] in ("PASS", "FAIL") for r in results) / len(results) if results else 0.0

