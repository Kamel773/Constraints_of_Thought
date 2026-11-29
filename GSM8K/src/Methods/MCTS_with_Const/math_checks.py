"""Deterministic checks over declarative mathematical solutions; no eval or exec."""

from dataclasses import asdict, dataclass
from fractions import Fraction
import math
import re


class Unverifiable(ValueError):
    pass


def number(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError("Expected a finite numeric value")
    text = str(value).strip().replace(",", "")
    if len(text) > 200:
        raise ValueError("Numeric value too long")
    # Accept harmless numeric presentation without extracting numbers from prose.
    if text.startswith("$") and not text.endswith("$"):
        text = text[1:].strip()
    match = re.fullmatch(r"\\frac\{([+-]?\d+)\}\{([+-]?\d+)\}", text)
    if match:
        text = f"{match[1]}/{match[2]}"
    try:
        result = Fraction(text)
    except (ValueError, ZeroDivisionError):
        # A bounded arithmetic parser, never eval/exec: models sometimes emit 12*3
        # instead of its numeric result. Names, calls, powers and prose are rejected.
        import ast
        import operator
        operations = {ast.Add: operator.add, ast.Sub: operator.sub,
                      ast.Mult: operator.mul, ast.Div: operator.truediv}
        try:
            tree = ast.parse(text, mode="eval")
            if sum(1 for _ in ast.walk(tree)) > 40:
                raise ValueError("Arithmetic value is too complex")
            def calculate(node):
                if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                    return Fraction(ast.get_source_segment(text, node))
                if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
                    value = calculate(node.operand)
                    return -value if isinstance(node.op, ast.USub) else value
                if isinstance(node, ast.BinOp) and type(node.op) in operations:
                    return operations[type(node.op)](calculate(node.left), calculate(node.right))
                raise ValueError("Only numeric literals and +, -, *, / are allowed")
            result = calculate(tree.body)
        except (ValueError, SyntaxError, ZeroDivisionError, TypeError, OverflowError) as exc:
            raise ValueError("Expected a finite number, fraction, or arithmetic expression using + - * /") from exc
    return result


def numeric_string(value):
    value = number(value)
    return str(value.numerator) if value.denominator == 1 else str(value)


def operand(spec, variables):
    if not isinstance(spec, dict) or len(spec) != 1:
        raise ValueError("Operand must be {variable: name} or {literal: number}")
    if "literal" in spec:
        return number(spec["literal"])
    if "variable" not in spec or not isinstance(spec["variable"], str):
        raise ValueError("Invalid operand")
    name = spec["variable"]
    if name not in variables:
        raise Unverifiable(f"Missing solution variable: {name}")
    return number(variables[name])


def value_equals(solution, variable):
    return operand({"variable": variable}, solution["variables"])


def relation_value(solution, operator, operands):
    values = [operand(item, solution["variables"]) for item in operands]
    if operator == "add":
        expected = sum(values)
    elif operator == "subtract":
        expected = values[0] - values[1]
    elif operator == "multiply":
        expected = math.prod(values)
    elif operator == "divide":
        expected = values[0] / values[1]
    elif operator == "maximum":
        expected = max(values)
    elif operator == "minimum":
        expected = min(values)
    else:
        raise ValueError("Unknown arithmetic operator")
    return expected


def relation_holds(solution, target, operator, operands):
    return value_equals(solution, target) == relation_value(solution, operator, operands)


def comparison_holds(solution, left, operator, right):
    a, b = operand(left, solution["variables"]), operand(right, solution["variables"])
    return {"lt": a < b, "le": a <= b, "eq": a == b, "ge": a >= b, "gt": a > b}[operator]


def value_in_range(solution, variable, minimum=None, maximum=None):
    value = value_equals(solution, variable)
    return ((minimum is None or value >= number(minimum)) and
            (maximum is None or value <= number(maximum)))


def is_integer(solution, variable):
    return value_equals(solution, variable).denominator == 1


def answer_matches(solution, variable):
    return number(solution["answer"]) == value_equals(solution, variable)


REGISTRY = {name: function for name, function in (
    ("value_equals", value_equals), ("relation_holds", relation_holds),
    ("value_in_range", value_in_range), ("is_integer", is_integer),
    ("answer_matches", answer_matches), ("comparison_holds", comparison_holds))}


def validate_specs(checks):
    import inspect
    if not isinstance(checks, list) or not checks:
        raise ValueError("Expected nonempty checks")
    ids = set()
    for check in checks:
        if not isinstance(check, dict):
            raise ValueError("Each check must be an object")
        cid = check.get("id")
        if type(cid) not in (int, str) or cid in ids:
            raise ValueError("Check IDs must be unique strings or integers")
        ids.add(cid)
        for key in ("intent", "constraint"):
            if not isinstance(check.get(key), str) or not check[key].strip():
                raise ValueError(f"Missing {key}")
        helper = check.get("helper")
        if helper == "unsupported":
            if not isinstance(check.get("reason"), str) or not check["reason"].strip():
                raise ValueError("Unsupported check needs a reason")
            continue
        if helper not in REGISTRY or not isinstance(check.get("args"), dict):
            raise ValueError("Unknown helper or invalid args")
        args = check["args"]
        try:
            inspect.signature(REGISTRY[helper]).bind(None, **args)
        except TypeError as exc:
            raise ValueError(f"Check {cid}, helper {helper}: {exc}") from exc
        for key in ("variable", "target"):
            if key in args and (not isinstance(args[key], str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", args[key])):
                raise ValueError("Invalid variable name")
        if helper == "value_equals":
            try:
                number(check.get("expected"))
            except ValueError as exc:
                raise ValueError(f"Check {cid}: expected must be numeric, got {check.get('expected')!r}") from exc
        elif type(check.get("expected")) is not bool or check["expected"] is not True:
            raise ValueError("Logical checks require expected=true")
        if helper == "relation_holds":
            op = args["operator"]
            values = args["operands"]
            if op not in ("add", "subtract", "multiply", "divide", "maximum", "minimum") or not isinstance(values, list):
                raise ValueError(f"Check {cid}: invalid operator {op!r} or operands (must be an array)")
            minimum_count = 1 if op in ("maximum", "minimum") else 2
            if len(values) < minimum_count or (op in ("subtract", "divide") and len(values) != 2):
                raise ValueError(f"Check {cid}: {op} has {len(values)} operands; "
                                 "subtract/divide need exactly two, add/multiply at least two, min/max at least one. "
                                 "Split chained calculations into separate relationships.")
            for index, item in enumerate(values):
                try:
                    operand(item, {})
                except Unverifiable:
                    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", item["variable"]):
                        raise ValueError("Invalid operand variable")
                except (ValueError, TypeError) as exc:
                    raise ValueError(f"Check {cid}: args.operands[{index}]={item!r}: {exc}") from exc
        if helper == "comparison_holds":
            if args["operator"] not in ("lt", "le", "eq", "ge", "gt"):
                raise ValueError("Invalid comparison operator")
            for item in (args["left"], args["right"]):
                try:
                    operand(item, {})
                except Unverifiable:
                    pass
        if helper == "value_in_range":
            low, high = args.get("minimum"), args.get("maximum")
            if low is None and high is None:
                raise ValueError("Range requires a bound")
            if low is not None:
                number(low)
            if high is not None:
                number(high)
            if low is not None and high is not None and number(low) > number(high):
                raise ValueError("Reversed range")
    return checks


def normalize_specs(checks):
    """Canonicalize only an unambiguous misplaced expected value; never infer math."""
    import copy
    checks = copy.deepcopy(checks)
    if not isinstance(checks, list):
        return checks
    for check in checks:
        if not isinstance(check, dict):
            continue
        args = check.get("args")
        if check.get("helper") == "relation_holds" and isinstance(args, dict):
            aliases = {"+": "add", "-": "subtract", "*": "multiply", "/": "divide",
                       "max": "maximum", "min": "minimum"}
            operator = args.get("operator")
            if isinstance(operator, str):
                args["operator"] = aliases.get(operator, operator)
        if check.get("helper") != "value_equals":
            continue
        if isinstance(args, dict) and "value" in args:
            value = args["value"]
            if "expected" in check and number(check["expected"]) != number(value):
                raise ValueError(f"Check {check.get('id')}: conflicting value and expected")
            check["expected"] = value
            del args["value"]
    return checks


def retain_unverifiable_specs(checks):
    """Preserve identifiable requirements with invalid specs as explicitly unverified."""
    if not isinstance(checks, list) or not checks:
        raise ValueError("Expected nonempty checks")
    kept = []
    for index, check in enumerate(checks, 1):
        if not isinstance(check, dict) or any(
                not isinstance(check.get(k), str) or not check[k].strip()
                for k in ("intent", "constraint")):
            raise ValueError("Cannot recover a check without an intent and constraint")
        try:
            candidate = normalize_specs([check])[0]
            candidate["id"] = index
            validate_specs([candidate])
        except (ValueError, TypeError, KeyError) as exc:
            candidate = {"id": index, "intent": check["intent"], "constraint": check["constraint"],
                         "helper": "unsupported", "reason": f"Invalid extracted check: {exc}",
                         "original_spec": check}
        kept.append(candidate)
    return validate_specs(kept)


def prepare_search(checks):
    """Initialize inputs and topologically order computational requirements."""
    inputs = {}
    pending = []
    for check in checks:
        if check["helper"] == "value_equals":
            name = check["args"]["variable"]
            value = numeric_string(check["expected"])
            if name in inputs and number(inputs[name]) != number(value):
                raise ValueError(f"Conflicting stated inputs for {name}")
            inputs[name] = value
        else:
            pending.append(check)
    known = set(inputs)
    ordered = []
    while pending:
        ready = []
        for check in pending:
            args = check.get("args", {})
            refs = set()
            if check["helper"] == "relation_holds":
                refs = {item["variable"] for item in args["operands"] if "variable" in item}
            elif check["helper"] == "comparison_holds":
                refs = {item["variable"] for item in (args["left"], args["right"]) if "variable" in item}
            elif "variable" in args:
                refs = {args["variable"]}
            if refs <= known:
                ready.append(check)
        if not ready:
            raise ValueError("Constraint dependencies are cyclic or refer to undefined variables")
        # Finish computational definitions before testing the final answer.
        check = min(ready, key=lambda c: c["helper"] == "answer_matches")
        pending.remove(check)
        ordered.append(check)
        if check["helper"] == "relation_holds":
            target = check["args"]["target"]
            # An additional equation can constrain an already defined value.
            known.add(target)
    return inputs, ordered


def recover_dependencies(checks):
    """Keep usable checks; report unresolved graph requirements as unverified."""
    import copy
    checks = copy.deepcopy(checks)
    def unsupported(check, reason):
        return {"id": check["id"], "intent": check["intent"], "constraint": check["constraint"],
                "helper": "unsupported", "reason": reason, "original_spec": check}
    inputs = {}
    conflicts = set()
    for check in checks:
        if check["helper"] == "value_equals":
            name = check["args"]["variable"]
            value = number(check["expected"])
            if name in inputs and inputs[name] != value:
                conflicts.add(name)
            inputs[name] = value
    checks = [unsupported(c, "Conflicting extracted input values")
              if c["helper"] == "value_equals" and c["args"]["variable"] in conflicts else c for c in checks]
    known = set(inputs) - conflicts
    pending = [c for c in checks if c["helper"] not in ("value_equals", "unsupported")]
    while pending:
        progress = False
        for check in pending[:]:
            args = check["args"]
            refs = set()
            if check["helper"] == "relation_holds":
                refs = {v["variable"] for v in args["operands"] if "variable" in v}
            elif check["helper"] == "comparison_holds":
                refs = {v["variable"] for v in (args["left"], args["right"]) if "variable" in v}
            elif "variable" in args:
                refs = {args["variable"]}
            if refs <= known:
                pending.remove(check)
                if check["helper"] == "relation_holds":
                    known.add(args["target"])
                progress = True
        if not progress:
            blocked = {c["id"] for c in pending}
            checks = [unsupported(c, "Cyclic or undefined extracted variable dependencies")
                      if c["id"] in blocked else c for c in checks]
            break
    validate_specs(checks)
    prepare_search(checks)
    return checks


def validate_solution(solution):
    if not isinstance(solution, dict) or not isinstance(solution.get("variables"), dict):
        raise ValueError("Solution requires variables object")
    try:
        number(solution.get("answer"))
    except ValueError as exc:
        raise ValueError("Invalid answer: return only a number or fraction, without units, prose, null, or placeholders") from exc
    for name, value in solution["variables"].items():
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            raise ValueError("Invalid solution variable")
        try:
            number(value)
        except ValueError as exc:
            raise ValueError(f"Invalid variables.{name}: provide a numeric value; omit unused nonnumeric variables, "
                             "and put explanations in response") from exc
    if not isinstance(solution.get("response"), str) or not solution["response"].strip():
        raise ValueError("Solution requires response")
    return solution


@dataclass
class Result:
    id: object
    intent: str
    helper: str
    status: str
    measured: object = None
    expected: object = None
    message: str = ""


def run_checks(solution, checks):
    results = []
    for check in checks:
        result = Result(check.get("id"), check.get("intent", ""), check.get("helper", ""),
                        "ERROR", expected=check.get("expected"))
        try:
            validate_specs([check])
            if result.helper == "unsupported":
                raise Unverifiable(check["reason"])
            measured = REGISTRY[result.helper](solution, **check["args"])
            result.measured = str(measured) if isinstance(measured, Fraction) else measured
            expected = number(result.expected) if result.helper == "value_equals" else result.expected
            result.status = "PASS" if measured == expected else "FAIL"
            if result.helper == "relation_holds":
                args = check["args"]
                values = [str(operand(v, solution["variables"])) for v in args["operands"]]
                actual = value_equals(solution, args["target"])
                calculated = relation_value(solution, args["operator"], args["operands"])
                result.message = (f"{args['target']}={actual}; {args['operator']}({', '.join(values)})"
                                  f"={calculated}; residual={actual - calculated}")
            elif result.helper == "answer_matches":
                result.message = (f"answer={solution['answer']}; {check['args']['variable']}="
                                  f"{value_equals(solution, check['args']['variable'])}")
        except Unverifiable as exc:
            result.status, result.message = "UNVERIFIED", str(exc)
        except (ValueError, TypeError, KeyError, ZeroDivisionError) as exc:
            result.message = f"{type(exc).__name__}: {exc}"
        results.append(asdict(result))
    return results


def feedback_text(results):
    return "\n".join(f"{r['id']} {r['status']}: {r['intent']}; measured={r['measured']}; "
                     f"expected={r['expected']}; {r['message']}" for r in results if r["status"] != "PASS")


def coverage(results):
    return sum(r["status"] in ("PASS", "FAIL") for r in results) / len(results) if results else 0.0
