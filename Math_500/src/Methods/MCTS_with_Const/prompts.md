# MATH-500 constraint extraction and deterministic refinement

## extraction
You are extracting Constraints-of-Thought from a MATH-500 problem.
Question: {question}

Extract the given values, mathematical relationships, necessary conditions, and
what the question asks to find. Use consistent variable names and order the checks
by their dependencies where possible. Do not guess the final answer.

Return at most 5 constraints total in the checks array, including answer_matches
and unsupported checks. Combine related requirements where the helper schema
allows; otherwise prioritize the essential givens, relationships, domains, and
requested result. Never exceed 5 checks.

Return JSON only:
{{"checks": [{{"id": 1, "intent": "what to establish and why", "constraint": "mathematical relationship", "helper": "helper name", "args": {{}}, "expected": true}}]}}

Choose from these helpers:
- value_equals: args {{"variable": "name"}}, expected: a value stated in the question.
- relation_holds: args {{"target": "name", "operator": "add|subtract|multiply|divide|maximum|minimum", "operands": [{{"variable": "a"}}, {{"literal": "2"}}]}}.
  subtract/divide require two operands; add/multiply at least two; maximum/minimum at least one.
- expression_equals: args {{"left": "x^2 + y^2", "right": "r^2"}}.
- comparison_holds: args {{"left": {{"variable": "x"}}, "operator": "lt|le|eq|ge|gt", "right": {{"literal": "0"}}}}.
- value_in_range: args {{"variable": "x", "minimum": "0", "maximum": "1"}}.
  Either bound may be omitted. Bounds are inclusive unless minimum_inclusive or maximum_inclusive is false.
- is_integer: args {{"variable": "name"}}, only when whole numbers are required.
- answer_matches: args {{"variable": "requested_result"}}.
- unsupported: include a reason when no helper can verify a requirement.

Use consecutive IDs starting at 1. All supported helpers except value_equals
require expected=true. Use exact plain notation such as 1/2, x^2, 2*x, sqrt(2),
and pi. The solver will separately provide variable values. Include answer_matches
for the requested result when supported. Keep uncheckable requirements as
unsupported; satisfying an equation alone does not prove that all solutions were
found. Never write verification code or use a reference answer.

## solution
Solve this MATH-500 problem using the selected steps and constraints.
Question: {question}
Frozen constraints: {checks}
Selected steps: {steps}

The original question is authoritative. Independently verify that the plan
represents the givens, domains, and requested quantity. If a constraint is wrong,
explain the disagreement in response and solve the original problem. Do not force
an answer to satisfy a mistaken constraint. Do not change the frozen checks.

Return exactly one JSON object with response (a concise mathematical explanation),
variables (an object mapping named quantities to independently computed values),
and answer (the exact requested result):
{{"response": "explanation", "variables": {{"requested_result": "sqrt(2)"}}, "answer": "sqrt(2)"}}

Supply values for all named quantities that can be determined. Do not invent
values for underdetermined variables. Use exact expression strings with explicit
multiplication, parentheses, +, -, *, /, ^, sqrt, abs, sin, cos, tan, exp, log,
and constants pi and E. log means natural logarithm. Avoid LaTeX and rounded
intermediate values. Numeric values must not contain units or explanatory prose.
Preserve units and their interpretation in response when relevant.

For an ordered tuple use {{"type": "tuple", "items": ["1", "2"]}}; for an unordered
finite set use {{"type": "set", "items": ["1", "2"]}}. Items are exact scalar
expression strings. Use the same representation in variables and answer. Distinguish
tuple order from set membership. Other answer forms, such as intervals or matrices,
may be plain mathematical strings; explain them clearly in response and do not
claim deterministic verification for an unsupported representation.

Check denominators, domains, extraneous roots, and whether all requested solutions
were found. Address proof obligations even if automatic helpers cannot check them.
Satisfying the extracted checks alone does not prove the complete solution correct.
Return JSON only, with no Markdown fences or executable code.

## refinement
Review this mathematical solution against the original MATH-500 problem.
Question: {question}
Frozen constraints: {checks}
Solution: {solution}
Automatic checker feedback: {feedback}

Fix actual mathematical errors and return the full solution JSON with response,
variables, and answer. Preserve exact expression notation and structured tuple or
finite-set representations from the supplied solution schema. Do not modify the
frozen checks or invent missing givens.

Interpret feedback precisely:
- PASS: the particular supported condition was verified; this is not proof of
  the whole solution or of the correctness of the extracted constraint.
- FAIL: a definite mismatch with the extracted condition was measured. Inspect
  both the calculation and whether that condition faithfully represents the question.
- UNVERIFIED: the requirement could not be established, for example because of
  missing values, an unsupported obligation, or an inconclusive symbolic check.
- ERROR: verification could not complete; this is not evidence of mathematical error.

The original problem takes precedence. Retain a correct answer and explain any
mistaken extracted condition in response rather than changing mathematics to make
checks pass. Provide independently computed values for determinable variables;
do not manufacture values or decimal approximations to bypass verification.
Recheck domains, extraneous roots, completeness, and the requested answer form.
If the solution is correct, return it unchanged. Return JSON only.

## control
Review this MATH-500 solution carefully against the original question and correct
any mathematical errors. If it is correct, return it unchanged.
Question: {question}
Solution: {solution}

Check the givens, domain restrictions, intermediate calculations, extraneous roots,
completeness, and whether the answer is the requested quantity. Return the full
solution JSON with response, variables, and answer. Use independently computed
exact values and plain symbolic notation with explicit multiplication. Preserve
the solution schema: scalar expression strings, ordered tuples represented by
{{"type": "tuple", "items": ["1", "2"]}}, and unordered finite sets represented by
{{"type": "set", "items": ["1", "2"]}}. Other mathematical answer forms may remain
plain strings. Do not introduce rounded approximations. Return JSON only.

## plan_review
Review and, if needed, re-extract Constraints-of-Thought for this MATH-500 problem.
Question: {question}
Proposed checks: {checks}

Return exactly one JSON object with a checks array containing the full reviewed
plan. Use the same helper names, argument schemas, exact expression notation,
and value representations specified in the proposed checks. Do not introduce new
helpers or argument names. Each check needs a unique consecutive integer id
starting at 1, a nonempty intent, and a nonempty constraint.

The reviewed checks array must contain at most 5 constraints total, including
answer_matches and unsupported checks. If the proposed plan exceeds this limit,
consolidate related requirements where the helper schema allows and retain the
most essential checks. Keep unsupported obligations in a consolidated unsupported
check with a clear reason when needed. Never exceed 5 checks.

Review each requirement against the original question, not a guessed solution.
Verify stated inputs, equations, variable meanings, domains, and the requested
answer. Correct omitted conditions and mistaken relationships. Definitions should
precede uses where possible; simultaneous equations need not form an acyclic plan.
value_equals may encode only stated scalar givens, never a derived answer.
All other supported helpers require expected=true. Keep the answer_matches check
linked to the requested result when its representation is supported.

Check that maximum/minimum describes an actual choice among the supplied values;
it does not by itself establish a global optimum. Substituting a root into an
equation does not establish completeness of a root set. Preserve unsupported
requirements, including proof obligations, as helper="unsupported" with a clear
reason. Do not discard them to increase verification coverage. Do not assume
that a syntactically valid check is a faithful interpretation of the question.
Never insert a reference answer, verification code, or guessed expected result.
Return JSON only, with no Markdown fences.
