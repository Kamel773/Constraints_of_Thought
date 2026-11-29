"""Constraint-guided MCTS with execution repairs and independent model verification."""

import argparse
import ast
import json
import math
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import csv
import hashlib
from dataclasses import asdict

from tqdm import tqdm


CADPROMPT_DIR = Path(__file__).resolve().parents[3]
DATASET_DIR = CADPROMPT_DIR / "Dataset" / "CADPrompts"
EXPERIMENT = "MCTS_with_Const"
# Set GROQ_API_KEY or OPENROUTER_API_KEY in the environment.
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
ROLLOUT_BUDGET = 7
TOP_K = 2
EXPLORATION_CONSTANT = 1.0
TEMPERATURE = 0.7
CODE_TEMPERATURE = 0.7
FIX_TEMPERATURE = 0.9
TOP_P = 1.0
CONSTRAINT_MAX_TOKENS = 5000
STEP_MAX_TOKENS = 2000
EVALUATION_MAX_TOKENS = 5000
CODE_MAX_TOKENS = 3000
FIX_MAX_TOKENS = 4000
FIX_PASSES = 3
REQUEST_TIMEOUT = 120
CODE_TIMEOUT = 120
NUM_RETRIES = 2
JSON_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}

output_format = f"""
Return ONLY a valid JSON object with the exact key "code".
"code" must be a non-empty JSON string containing a complete executable CadQuery Python script.
The script must export the final solid using .val().exportStl("{EXPERIMENT}.stl").
Assign the final model to result. Export only STL; do not export STEP files.
Use double quotes around JSON keys and string values, escape quotes and newlines inside
strings correctly, and do not use trailing commas, comments, or Markdown fences.
JSON format example: {{"code": "import cadquery as cq; result = cq.Workplane('XY').box(1, 1, 1); result.val().exportStl('{EXPERIMENT}.stl')"}}
The example illustrates the format only; construct the object requested in the description.
"""

instruction = '''
You will be given a snippet of Python code along with a corresponding compiler error message. Your task is to:

1. Analyze the error message and identify the underlying issue in the code.
2. Correct the bug(s) in the code.
3. Rewrite the corrected version of the code.

#### Compiler Error Message:
'''


class Node:
    def __init__(self, parent=None, prob=1.0, detail=None):
        self.parent = parent
        self.prob = prob
        self.detail = detail
        self.children = []
        self.visits = 0
        self.sum_of_rewards = 0.0
        self.value = 0.0

    def backprop(self, reward):
        node = self
        while node is not None:
            node.visits += 1
            node.sum_of_rewards += reward
            node.value = max(node.value, reward)
            node = node.parent

    def collect_steps(self):
        steps = []
        node = self
        while node.parent is not None:
            steps.append(node.detail)
            node = node.parent
        return list(reversed(steps))


def uct_select(node):
    for child in node.children:
        if child.visits == 0:
            return child
    return max(node.children, key=lambda child:
               child.sum_of_rewards / child.visits + EXPLORATION_CONSTANT * child.prob
               * math.sqrt(2 * math.log(max(node.visits, 1)) / child.visits))


def parse_response(raw):
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Empty model response")
    raw = raw.strip()
    if raw.startswith("```") and raw.endswith("```"):
        raw = raw.split("\n", 1)[-1].removesuffix("```").strip()
    data = json.loads(raw)
    if isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


def query_json(prompt, model, max_tokens, metrics, temperature=TEMPERATURE, *, require_code=False):
    from litellm import completion
    messages = [{"role": "user", "content": prompt}]
    for attempt in range(JSON_RETRIES + 1):
        metrics["api_calls"] += 1
        response = completion(
            model=model,
            messages=messages,
            temperature=temperature,
            top_p=TOP_P,
            max_completion_tokens=max_tokens,
            response_format=RESPONSE_FORMAT,
            timeout=REQUEST_TIMEOUT,
            num_retries=NUM_RETRIES,
        )
        # Include usage even when the returned JSON is malformed.
        usage = getattr(response, "usage", None)
        for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
            value = getattr(usage, key, None)
            if value is None or metrics[key] is None:
                metrics[key] = None
            else:
                metrics[key] += value
        try:
            data = parse_response(response.choices[0].message.content)
            if require_code and (not isinstance(data.get("code"), str) or not data["code"].strip()):
                raise ValueError("Expected a JSON object with a nonempty 'code' string")
            return data
        except ValueError as error:
            if attempt == JSON_RETRIES:
                finish_reason = getattr(response.choices[0], "finish_reason", None)
                raise ValueError(
                    f"Invalid model response after {attempt + 1} attempts: {error} "
                    f"(finish_reason={finish_reason!r})"
                ) from error
            messages = [{"role": "user", "content": prompt + (
                f"\n\nThe previous response was invalid: {error}. "
                "Return the complete requested JSON object."
            )}]


def generate_constraints(language_description, model, metrics):
    prompts = Path(__file__).with_name("prompts.md").read_text(encoding="utf-8")
    template = prompts.split("```", 2)[1]
    data = query_json(template.replace("{prompt}", language_description), model,
                      CONSTRAINT_MAX_TOKENS, metrics)
    return skip_invalid_constraints(data)


def get_prompt_for_single_constraint(description, constraint, steps):
    prompt = f"""
    You are a CAD modeling assistant.

    Your task: Convert the given **Intent** and **Constraint** into a single, clear **Step**.  
    The step must be one plain English sentence describing the CAD action (create, extrude, cut, fillet, align, etc.).  
    Do not generate code. Include a brief Reason explaining how the action satisfies the requirement and fits the preceding steps.
    The Constraint checks the final `shape`; describe an action that contributes to satisfying it without adding requirements.
    An unsupported helper means verification is unavailable; the requirement still applies.
    Use the intent and verification target to guide the action, and follow the original description.
    Geometric validity checks should guide valid modeling without introducing extra features.

    ---

    CAD Object Description:
    {description}

    Constraint-of-Thought:
    - Intent: {constraint['intent']}
    - Constraint: {constraint.get('expected')}

    ### Steps so far:
    {steps}
    ---

    Output exactly one JSON object:

    ```{{
        "Step_id": "The number of this step",
        "Step": "One sentence describing the required CAD action",
        "Reason": "Brief explanation of why this action is appropriate",
        "Confidence": 0.8
    }}```

    Rules:
    - No backslashes (\\) or line breaks inside JSON.
    - No extra text or commentary.
    - Only generate one step.
    """
    return prompt


def evaluate_step(description, step, model, metrics):
    prompt = f"""
    You are an evaluation agent tasked with assessing whether a **generated CAD modeling action** effectively contributes to building the intended 3D model.

    Your job is to evaluate a single **CAD modeling action** within the Constraints-of-Thought pipeline and 
    return a score between 0 and 1, where:
    - 1 means the code is highly useful, precise, and directly implements the intended modeling operation,
    - 0 means the code is irrelevant, incorrect, or harmful to the design,
    - Intermediate values (e.g., 0.5) indicate partial correctness, vague implementation, or incomplete alignment with the intended step.

    ### CAD Object Description:
    {description}

    ### CAD Action to evaluate:
    {step}

    ### Output format:
    # Return only a JSON object with the following format:
    {{"score": float between 0 and 1}}

    Please follow these instructions when generating JSON:

    1. Do not use any backslashes (\\) or line breaks (\\n) inside the JSON.
    2. Do not use new line (\\n) inside the JSON.
    """
    data = query_json(prompt, model, EVALUATION_MAX_TOKENS, metrics)
    score = float(data["score"])
    if not math.isfinite(score) or not 0 <= score <= 1:
        raise ValueError("Score must be between 0 and 1")
    return score


def mcts(constraints, description, model, metrics):
    root = Node()
    metrics["nodes_created"] += 1
    for _ in range(ROLLOUT_BUDGET):
        metrics["rollouts_attempted"] += 1
        node = root
        while node.children:
            node = uct_select(node)
        steps = node.collect_steps()
        if len(steps) == len(constraints):
            break
        constraint = constraints[len(steps)]
        prompt = get_prompt_for_single_constraint(description, constraint, steps)
        metrics["node_expansions"] += 1
        candidates = []
        for _ in range(TOP_K):
            data = query_json(prompt, model, STEP_MAX_TOKENS, metrics)
            if not isinstance(data.get("Step"), str) or not data["Step"].strip():
                raise ValueError("Missing CAD action")
            if not isinstance(data.get("Reason"), str) or not data["Reason"].strip():
                raise ValueError("Missing CAD action reason")
            confidence = float(data.get("Confidence", 0.0))
            if not math.isfinite(confidence) or not 0 <= confidence <= 1:
                raise ValueError("Confidence must be between 0 and 1")
            candidates.append((data, math.exp(confidence)))
        total = sum(weight for _, weight in candidates)
        for data, weight in candidates:
            detail = {**constraint, "Step": data["Step"], "Reason": data["Reason"]}
            child = Node(node, weight / total, detail)
            metrics["nodes_created"] += 1
            child.backprop(evaluate_step(description, child.detail["Step"], model, metrics))
            node.children.append(child)
        metrics["rollouts_completed"] += 1
    return root


def optimal_full_path(root):
    paths = []
    def visit(node, path, score):
        if node.detail is not None:
            path = path + [node.detail]
            score += node.value
        if not node.children:
            paths.append((score, path))
        for child in node.children:
            visit(child, path, score)
    visit(root, [], 0.0)
    return max(paths, key=lambda item: item[0])[1]


def solver_prompt_cad(object_description, constraints):

    return f"""
You are an expert Python CAD modeling assistant.

Your task is to generate a valid 3D CAD model
using CadQuery, guided by Constraints-of-Thought
(Const-o-T).

## INPUT

Natural Language Description:
{object_description}

### Requirements (Unordered Modeling Steps):
{constraints}

## OUTPUT

{output_format}
""".strip()


def generate_code(optimal_path, language_description, model, metrics):
    steps = [{"Step": item["Step"], "Reason": item.get("Reason", "")} for item in optimal_path]
    prompt = solver_prompt_cad(language_description, steps)
    return query_json(prompt, model, CODE_MAX_TOKENS, metrics, CODE_TEMPERATURE, require_code=True)


def save_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2))
    temporary.replace(path)


def run_code(path):
    try:
        result = subprocess.run(
            [sys.executable, path.name], cwd=path.parent,
            capture_output=True, text=True, timeout=CODE_TIMEOUT,
        )
        return result.returncode == 0, result.stderr or result.stdout
    except subprocess.TimeoutExpired:
        return False, f"Code exceeded {CODE_TIMEOUT} seconds"



def write_code(path, data):
    code = data.get("code")
    if not isinstance(code, str) or not code.strip():
        raise ValueError("Expected a nonempty code string")
    # Keep LLM-added assertions out of the saved CAD script.
    try:
        tree = ast.parse(code)
    except SyntaxError:
        # Save invalid code so the execution repair loop receives compiler feedback.
        path.write_text(code)
        return
    assertions = [node for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    if assertions:
        class RemoveAssertions(ast.NodeTransformer):
            def visit_Assert(self, node):
                return ast.copy_location(ast.Pass(), node)
        code = ast.unparse(RemoveAssertions().visit(tree)) + "\n"
    path.write_text(code)



SCHEMA_VERSION = 2


def validate_specs(data):
    """Validate declarative data only; never evaluate model-written expressions."""
    from cad_checks import REGISTRY
    import inspect
    checks = data.get("checks")
    if not isinstance(checks, list):
        raise ValueError("Expected a checks array; legacy assert plans must be re-extracted")
    ids = set()
    def number(x):
        return type(x) in (int, float) and math.isfinite(x)
    for check in checks:
        if not isinstance(check, dict):
            raise ValueError("Each check must be an object")
        cid = check.get("id")
        if type(cid) not in (str, int) or cid in ids:
            raise ValueError("Check IDs must be unique strings or integers")
        ids.add(cid)
        if not isinstance(check.get("intent"), str) or not check["intent"].strip():
            raise ValueError(f"Missing intent for check {cid}")
        h = check.get("helper")
        if h == "unsupported":
            if not isinstance(check.get("reason"), str) or not check["reason"].strip():
                raise ValueError("Unsupported checks require a reason")
            continue
        if h not in REGISTRY:
            raise ValueError(f"Unknown helper: {h}")
        args = check.get("args", {})
        if not isinstance(args, dict):
            raise ValueError("Helper args must be an object")
        inspect.signature(REGISTRY[h][0]).bind(None, **args)
        expected = check.get("expected")
        kind = REGISTRY[h][1]
        if h in ("is_valid", "through_hole"):
            valid = type(expected) is bool
        elif kind == "equals":
            valid = type(expected) is int and expected >= 0
        elif kind in ("vec", "sorted_vec"):
            size = 2 if h == "top_face_dims" else 3
            valid = isinstance(expected, list) and len(expected) == size and all(number(v) and v > 0 for v in expected)
        else:
            valid = number(expected) and expected >= 0
        if not valid:
            raise ValueError(f"Invalid expected value for {h}: {expected!r}")
        if "diameter" in args and (not number(args["diameter"]) or args["diameter"] <= 0):
            raise ValueError("Diameter must be positive")
        if h == "aspect_ratio" and any(not isinstance(args.get(k, d), str) or args.get(k, d) not in ("x", "y", "z") for k, d in (("num", "z"), ("den", "x"))):
            raise ValueError("Aspect ratio axes must be x, y, or z")
    return checks


def skip_invalid_constraints(data):
    """Keep valid checks; generation can fall back to the original description."""
    valid = []
    rejected = list(data.get("validation_rejections", []))
    checks = data.get("checks", [])
    if not isinstance(checks, list):
        rejected.append({"check": checks, "reason": "Expected a checks array"})
        checks = []
    for check in checks:
        try:
            validate_specs({"checks": valid + [check]})
        except (ValueError, TypeError) as error:
            rejected.append({"check": check, "reason": str(error)})
        else:
            valid.append(check)
    data["checks"] = valid
    data["validation_rejections"] = rejected
    if "accepted_checks" in data:
        data["accepted_checks"] = [c for c in data["accepted_checks"] if c in valid]
    return data


def new_metrics():
    return {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0,
            "api_calls": 0, "rollouts_completed": 0}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def provenance(checks_path, geometry):
    return {"schema_version": SCHEMA_VERSION, "checks_sha256": digest(checks_path),
            "helper_sha256": digest(Path(__file__).with_name("cad_checks.py")),
            "geometry_sha256": digest(geometry)}


def load_checks(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return skip_invalid_constraints(data)


def execute_cad(code_path, model, metrics, fix_passes=FIX_PASSES):
    """Run the script and repair execution errors up to three times by default."""
    stl_path = code_path.with_suffix(".stl")
    for attempt in range(fix_passes + 1):
        stl_path.unlink(missing_ok=True)
        ok, error = run_code(code_path)
        metrics["execution_attempts"] = attempt + 1
        if ok and (not stl_path.is_file() or stl_path.stat().st_size == 0):
            ok = False
            error = f"Script ran but did not create a nonempty {stl_path.name}. Check that result contains a solid and STL export succeeds."
        if ok:
            return
        if attempt == fix_passes:
            raise RuntimeError(error)
        code = code_path.read_text(encoding="utf-8")
        prompt = f"{instruction}{error}\n#### Python function\n\n```{code}```\n" + output_format
        metrics["execution_repair_calls"] = metrics.get("execution_repair_calls", 0) + 1
        write_code(code_path, query_json(prompt, model, FIX_MAX_TOKENS, metrics,
                                        FIX_TEMPERATURE, require_code=True))


def extract_stage(folder, out, model, metrics):
    checks_path = out / "checks.json"
    description = (folder / "Prompt_with_specific_measurements.txt").read_text(encoding="utf-8")
    request_hash = hashlib.sha256(description.encode()).hexdigest()
    if checks_path.exists():
        data = load_checks(checks_path)
        if data.get("request_sha256") != request_hash:
            raise ValueError("Request changed; use a new output directory for fresh extraction")
        return data, description
    from cad_checks import lint
    data = generate_constraints(description, model, metrics)
    kept, rejected = lint(data["checks"])
    data.update(schema_version=SCHEMA_VERSION, request_sha256=request_hash,
                accepted_checks=kept,
                lint_rejections=[{"check": c, "reason": r} for c, r in rejected])
    # Keep original checks: run_checks handles duplicates and records invalid specs.
    save_json(checks_path, data)
    return data, description


def generate_stage(folder, out, model, metrics, args):
    metrics.update(
        rollout_budget=ROLLOUT_BUDGET,
        rollouts_attempted=0,
        node_expansions=0,
        nodes_created=0,
        reused_checks=(out / "checks.json").exists(),
        reused_plan=False,
    )
    checks, description = extract_stage(folder, out, model, metrics)
    baseline = out / "baseline"
    baseline.mkdir(exist_ok=True)
    completion_path = baseline / "complete.json"
    stl_path = baseline / f"{EXPERIMENT}.stl"
    has_stl = stl_path.is_file() and stl_path.stat().st_size > 0
    if completion_path.exists() and has_stl:
        completed = json.loads(completion_path.read_text())
        for name, expected in completed["artifacts"].items():
            if digest(baseline / name) != expected:
                raise ValueError("Completed baseline changed; use a new output directory")
        if completed["checks_sha256"] != digest(out / "checks.json"):
            raise ValueError("Baseline checks changed; use a new output directory")
        metrics["status"] = "cached"
        return
    plan_path = baseline / "plan.json"
    if plan_path.exists():
        plan = json.loads(plan_path.read_text())
        if plan.get("checks_sha256") != digest(out / "checks.json"):
            raise ValueError("Cached plan uses different checks")
        metrics["reused_plan"] = True
    else:
        root = mcts(checks["accepted_checks"], description, model, metrics)
        plan = {"optimal_path": optimal_full_path(root), "checks_sha256": digest(out / "checks.json")}
        save_json(plan_path, plan)
    code_path = baseline / f"{EXPERIMENT}.py"
    if not code_path.exists() or not has_stl:
        write_code(code_path, generate_code(plan["optimal_path"], description, model, metrics))
    execute_cad(code_path, model, metrics, args.fix_passes)
    save_json(completion_path, {"checks_sha256": digest(out / "checks.json"),
              "artifacts": {p.name: digest(p) for p in [code_path, code_path.with_suffix('.stl')]}})


def verify_stage(out, geometry, results_path, feedback_path=None):
    from cad_checks import load_step, run_checks, feedback_text, Result
    specs = load_checks(out / "checks.json")["checks"]
    try:
        if geometry.suffix == ".py":
            # Run generated code in an isolated process and temporary directory.
            import tempfile
            with tempfile.TemporaryDirectory() as temporary:
                report = Path(temporary) / "checks.json"
                worker = (
                    "import json, runpy, sys; from dataclasses import asdict; "
                    "sys.path.insert(0, sys.argv[1]); "
                    "from cad_checks import run_checks; "
                    "namespace = runpy.run_path(sys.argv[2], run_name='__main__'); "
                    "results = run_checks(namespace['result'], json.loads(sys.argv[3])); "
                    "open(sys.argv[4], 'w', encoding='utf-8').write(json.dumps([asdict(r) for r in results]))"
                )
                completed = subprocess.run(
                    [sys.executable, "-c", worker, str(Path(__file__).resolve().parent),
                     str(geometry.resolve()), json.dumps(specs), str(report)],
                    cwd=temporary, capture_output=True, text=True, timeout=CODE_TIMEOUT,
                )
                if completed.returncode:
                    raise RuntimeError(completed.stderr or completed.stdout)
                results = [Result(**item) for item in json.loads(report.read_text(encoding="utf-8"))]
        else:
            r = load_step(str(geometry))
            results = run_checks(r, specs)
        meta = provenance(out / "checks.json", geometry)
    except Exception as exc:
        results = [Result(s["id"], s["intent"], s["helper"], "ERROR",
                          expected=s.get("expected"), message=f"{type(exc).__name__}: {exc}") for s in specs]
        meta = {"error": str(exc), "geometry": str(geometry)}
    results_path.parent.mkdir(parents=True, exist_ok=True)
    save_json(results_path, [asdict(r) for r in results])
    save_json(results_path.with_suffix(".meta.json"), meta)
    if feedback_path:
        feedback_path.write_text(feedback_text(results), encoding="utf-8")
    return results


def refinement_stage(folder, out, model, metrics, args):
    from cad_checks import Result, feedback_text
    description = (folder / "Prompt_with_specific_measurements.txt").read_text(encoding="utf-8")
    baseline = out / "baseline"
    code_path = baseline / f"{EXPERIMENT}.py"
    geometry = code_path
    # Require separately saved verification; do not run verification implicitly.
    report_path = args.output / "verify" / "generated" / f"{folder.name}.json"
    meta = json.loads(report_path.with_suffix(".meta.json").read_text())
    if meta != provenance(out / "checks.json", geometry):
        raise ValueError("Verification is stale; run the verify stage again")
    results = [Result(**r) for r in json.loads(report_path.read_text())]
    feedback = feedback_text(results)
    for condition in (["verifier", "control"] if args.condition == "both" else [args.condition]):
        branch = out / "refinement" / condition
        branch.mkdir(parents=True, exist_ok=True)
        branch_metrics = new_metrics()
        branch_metrics.update(condition=condition, baseline_sha256=digest(code_path), verification=meta)
        status_path = branch / "metrics.json"
        if status_path.exists():
            previous = json.loads(status_path.read_text())
            if previous.get("status") in ("complete", "unchanged_no_failures"):
                if previous.get("baseline_sha256") != digest(code_path) or previous.get("verification") != meta:
                    raise ValueError("Refinement baseline/checks changed; use a new output directory")
                branch_stl = branch / f"{EXPERIMENT}.stl"
                if previous["status"] == "unchanged_no_failures" or (branch_stl.is_file() and branch_stl.stat().st_size > 0):
                    tqdm.write(f"{folder.name}: skipping completed {condition} refinement")
                    continue
        try:
            if condition == "verifier" and not feedback:
                branch_metrics["status"] = "unchanged_no_failures"
                branch_metrics["checker_incomplete"] = any(r.status in ("ERROR", "UNVERIFIED") for r in results)
                continue
            text = Path(__file__).with_name("prompts.md").read_text(encoding="utf-8")
            section = text.split("## 2." if condition == "verifier" else "## 3.", 1)[1]
            template = section.split("```", 2)[1]
            prompt = template.replace("{prompt}", description).replace("{code}", code_path.read_text(encoding="utf-8")).replace("{feedback_text}", feedback)
            prompt += "\n" + output_format
            branch_code = branch / f"{EXPERIMENT}.py"
            branch_metrics["refinement_calls"] = 1
            write_code(branch_code, query_json(prompt, model, CODE_MAX_TOKENS, branch_metrics,
                                               CODE_TEMPERATURE, require_code=True))
            execute_cad(branch_code, model, branch_metrics, args.fix_passes)
            branch_metrics["status"] = "complete"
        except Exception as exc:
            branch_metrics.update(status="failed", error=f"{type(exc).__name__}: {exc}")
        finally:
            save_json(status_path, branch_metrics)
    failures = [c for c in (["verifier", "control"] if args.condition == "both" else [args.condition])
                if json.loads((out / 'refinement' / c / 'metrics.json').read_text()).get('status') == 'failed']
    if failures:
        raise RuntimeError(f"Refinement failed: {failures}; see branch metrics")


def template_path(template, problem_id):
    return Path(template.replace("{id}", problem_id)).resolve()


def process_problem(pid, args):
    """Each worker owns one problem directory and its metrics."""
    failed = 0
    folder = args.dataset / pid
    out = args.output / "problems" / pid
    out.mkdir(parents=True, exist_ok=True)
    metrics = new_metrics()
    metrics.update(stage=args.stage, model=args.model, max_workers=args.max_workers)
    started = time.perf_counter()
    try:
        if args.stage == "extract":
            extract_stage(folder, out, args.model, metrics)
        elif args.stage == "generate":
            generate_stage(folder, out, args.model, metrics, args)
        elif args.stage in ("verify", "ground-truth"):
            target = template_path(args.gt_step_template, pid) if args.stage == "ground-truth" else out / "baseline" / f"{EXPERIMENT}.py"
            kind = "ground_truth" if args.stage == "ground-truth" else "generated"
            results = verify_stage(out, target, args.output / 'verify' / kind / f'{pid}.json', out / f'{kind}_feedback.txt')
            if any(r.status == "ERROR" for r in results):
                raise RuntimeError("Checker ERROR; see saved per-check results")
        elif args.stage == "mutate":
            from mutate import mutation_score
            code = template_path(args.gt_code_template, pid).read_text(encoding="utf-8")
            specs = load_checks(out / 'checks.json')['checks']
            result = mutation_score(code, specs, args.max_mutants)
            dest = args.output / 'mutation'
            dest.mkdir(exist_ok=True)
            save_json(dest / f'{pid}.json', result)
        elif args.stage == "refine":
            refinement_stage(folder, out, args.model, metrics, args)
        metrics.setdefault('status', 'complete')
    except Exception as exc:
        failed += 1
        metrics.update(status='failed', error=f'{type(exc).__name__}: {exc}')
        print(f'{pid}: {metrics["error"]}')
    finally:
        metrics['wall_clock_time'] = time.perf_counter() - started
        metrics_path = out / f'{args.stage}_metrics.json'
        if metrics.get('status') != 'cached' or not metrics_path.exists():
            if args.stage == 'generate':
                # Match the comparison scripts while keeping the existing field.
                metrics['llm_calls'] = metrics['api_calls']
            save_json(metrics_path, metrics)
    return failed


def run_parallel_batch(ids, args):
    """Keep at most max_workers independent example jobs active."""
    failed = 0
    with ThreadPoolExecutor(max_workers=args.max_workers) as executor:
        futures = {executor.submit(process_problem, pid, args): pid for pid in ids}
        for future in tqdm(as_completed(futures), total=len(futures), desc=args.stage):
            try:
                failed += future.result()
            except Exception as exc:
                failed += 1
                tqdm.write(f"{futures[future]}: worker failed: {type(exc).__name__}: {exc}")
    return failed


def main():
    parser = argparse.ArgumentParser(description="Separate CAD generation, deterministic verification, and refinement")
    parser.add_argument("--stage", required=True, choices=["extract", "generate", "verify", "ground-truth", "mutate", "refine", "analyze"])
    parser.add_argument("--problems", type=Path, required=True, help="Fixed manifest, one problem ID per line")
    parser.add_argument("--output", type=Path, required=True, help="New experiment directory; legacy outputs are not reused")
    parser.add_argument("--dataset", type=Path, default=DATASET_DIR)
    parser.add_argument("--model", default=MODELS[0])
    parser.add_argument("--max-workers", type=int, default=None, help="Concurrent generation/verification/refinement examples (default: 20); other stages remain sequential")
    parser.add_argument("--fix-passes", type=int, default=FIX_PASSES)
    parser.add_argument("--condition", choices=["both", "verifier", "control"], default="both")
    parser.add_argument("--gt-step-template", help="Ground-truth STEP path containing {id}")
    parser.add_argument("--gt-code-template", help="Ground-truth program path containing {id}; assigns result")
    parser.add_argument("--gt-stl-template", help="Ground-truth STL path containing {id}, for analysis")
    parser.add_argument("--max-mutants", type=int, default=10)
    args = parser.parse_args()
    if args.max_workers is None:
        args.max_workers = 20 if args.stage in ("generate", "verify", "refine") else 1
    if args.max_workers < 1:
        parser.error("--max-workers must be positive")
    if args.stage not in ("generate", "verify", "refine") and args.max_workers != 1:
        parser.error("--max-workers applies only to generation, verification and refinement")
    ids = [x.strip() for x in args.problems.read_text().splitlines() if x.strip()]
    if not ids or len(ids) != len(set(ids)) or any(Path(x).name != x or x in (".", "..") or '/' in x or '\\' in x for x in ids):
        parser.error("Manifest must contain unique simple problem IDs")
    if args.fix_passes < 0 or args.max_mutants < 1:
        parser.error("Invalid repair/mutation budget")
    if args.stage == 'ground-truth' and not args.gt_step_template:
        parser.error("ground-truth requires --gt-step-template")
    if args.stage == 'mutate' and not args.gt_code_template:
        parser.error("mutate requires --gt-code-template")
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    manifest = args.output / "problem_ids.txt"
    if manifest.exists() and manifest.read_text().splitlines() != ids:
        parser.error("Output directory belongs to a different problem manifest")
    manifest.write_text("\n".join(ids) + "\n")
    if args.stage == "analyze":
        prepare_analysis(args, ids)
        result = subprocess.run([sys.executable, str(Path(__file__).with_name('analyze.py')),
                                 str(args.output), '--problems', str(manifest)], capture_output=True, text=True)
        (args.output / 'analysis.txt').write_text(result.stdout + result.stderr, encoding='utf-8')
        print(result.stdout + result.stderr)
        return result.returncode
    if args.stage in ("generate", "verify", "refine"):
        failed = run_parallel_batch(ids, args)
    else:
        failed = sum(process_problem(pid, args) for pid in tqdm(ids, desc=args.stage))
    if args.stage == 'ground-truth':
        write_ground_truth_audit(args, ids)
    return int(failed > 0)


def write_ground_truth_audit(args, ids):
    rows = []
    counts = {s: 0 for s in ("PASS", "FAIL", "ERROR", "UNVERIFIED")}
    missing = []
    fully_passed = 0
    for pid in ids:
        path = args.output / 'verify' / 'ground_truth' / f'{pid}.json'
        if not path.exists():
            missing.append(pid)
            rows.append({'problem_id': pid, 'status': 'MISSING', 'bucket': '', 'notes': ''})
            continue
        report = json.loads(path.read_text())
        fully_passed += bool(report) and all(r['status'] == 'PASS' for r in report)
        for r in report:
            counts[r['status']] += 1
            if r['status'] != 'PASS':
                rows.append({'problem_id': pid, **r, 'bucket': '', 'notes': ''})
    # Preserve manual diagnoses separately from rerunnable measurements.
    save_json(args.output / 'ground_truth_failures.json', rows)
    runnable = counts['PASS'] + counts['FAIL']
    summary = {'problems': len(ids), 'missing': missing, 'counts': counts,
               'soundness': counts['PASS'] / runnable if runnable else None,
               'coverage': runnable / sum(counts.values()) if sum(counts.values()) else None,
               'fully_passing_models': fully_passed}
    save_json(args.output / 'ground_truth_summary.json', summary)
    print(json.dumps(summary, indent=2))
    print('Ground-truth failures saved. Review buckets: a=helper, b=units/tolerance/frame, c=extraction.')


def prepare_analysis(args, ids):
    """Use the existing normalized point-cloud/ICP HD implementation consistently."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('cad_hd', CADPROMPT_DIR / 'src' / 'Evaluation' / 'Evaluation.py')
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)
    import open3d as o3d
    def hd(source, target):
        for mesh_path in (source, target):
            if not mesh_path.is_file():
                raise FileNotFoundError(f"Missing mesh: {mesh_path}")
            if mesh_path.stat().st_size == 0:
                raise ValueError(f"Empty mesh: {mesh_path}")
        o3d.utility.random.seed(evaluator.SEED)
        dst = evaluator.pc_normalize(evaluator.stl_to_points(target, evaluator.N_POINTS))
        o3d.utility.random.seed(evaluator.SEED)
        src = evaluator.pc_normalize(evaluator.stl_to_points(source, evaluator.N_POINTS))
        _, aligned, _, _ = evaluator.iterative_closest_point(src, dst, evaluator.ICP_ITERS, evaluator.ICP_TOL)
        return evaluator.hausdorff_distance(dst, aligned)
    rows, errors = [], []
    for pid in ids:
        out = args.output / 'problems' / pid
        target = template_path(args.gt_stl_template, pid) if args.gt_stl_template else args.dataset / pid / 'Ground_Truth.stl'
        baseline = out / 'baseline' / f'{EXPERIMENT}.stl'
        row = {'problem_id': pid, 'hd_before': '', 'hd_verifier': '', 'hd_control': ''}
        try:
            row['hd_before'] = hd(baseline, target)
        except Exception as exc:
            errors.append({'problem_id': pid, 'condition': 'baseline', 'error': str(exc)})
        for condition in ('verifier', 'control'):
            try:
                branch = out / 'refinement' / condition
                branch_metrics = json.loads((branch / 'metrics.json').read_text())
                if branch_metrics.get('manual_repair'):
                    raise RuntimeError('Manual repair excluded from model-only refinement comparison; original failure archived')
                status = branch_metrics['status']
                if status == 'unchanged_no_failures':
                    row['hd_' + condition] = row['hd_before']
                elif status == 'complete':
                    candidate = branch / f'{EXPERIMENT}.stl'
                    row['hd_' + condition] = row['hd_before'] if digest(candidate) == digest(baseline) else hd(candidate, target)
                else:
                    raise RuntimeError(f'Branch status: {status}')
            except Exception as exc:
                errors.append({'problem_id': pid, 'condition': condition, 'error': str(exc)})
        rows.append(row)
    with (args.output / 'refinement.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['problem_id', 'hd_before', 'hd_verifier', 'hd_control'])
        writer.writeheader()
        writer.writerows(rows)
    save_json(args.output / 'analysis_errors.json', errors)


if __name__ == '__main__':
    raise SystemExit(main())
