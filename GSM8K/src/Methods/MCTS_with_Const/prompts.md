# GSM8K constraint extraction and deterministic refinement

## extraction
You are extracting Constraints-of-Thought from a math word problem.
Question: {question}
Return JSON only: {{"checks": [{{"id": 1, "intent": "what to compute and why", "constraint": "symbolic relationship", "helper": "helper name", "args": {{}}, "expected": true}}]}}.
The checks array must contain one to five constraints total. Reserve one check
for answer_matches. If more than five checks are possible, prioritize the
arithmetic relationships needed to reach the answer. Put stated input values
directly into arithmetic relationships as literals when that saves a check.
Order the constraints by their computational dependencies. Use only facts stated
or clearly implied by the question. Use consistent variable names throughout.
The solver will separately supply values for these variables. Never write Python
verification code. Select only these trusted helpers:
- value_equals: args {{"variable": "name"}}, expected: a stated numeric value.
- relation_holds: args {{"target": "name", "operator": "add|subtract|multiply|divide|maximum|minimum", "operands": [{{"variable": "name"}}, {{"literal": "2"}}]}}, expected: true.
  add/multiply/maximum/minimum accept two or more operands; subtract/divide require exactly two.
- value_in_range: args {{"variable": "name", "minimum": "0", "maximum": "10"}}, expected: true. Either bound may be omitted.
- is_integer: args {{"variable": "name"}}, expected: true. Only when whole units are required.
- comparison_holds: args {{"left": {{"variable": "a"}}, "operator": "lt|le|eq|ge|gt", "right": {{"variable": "b"}}}}, expected: true.
- answer_matches: args {{"variable": "final_result_variable"}}, expected: true.
- unsupported: include reason explaining why no helper fits.
Use the stated input quantities and include answer_matches for the requested
result. Distinguish literals from variable references. Numeric values
may be integers, decimal strings, or fraction strings. Use maximum/minimum when choosing the best or smallest outcome. The largest profit is maximum(profit_a, profit_b), not their difference. Use subtraction only for a requested difference. Do not invent restrictions,
round intermediate values, or insert a guessed final answer as an expected value.

## solution
Solve the question using the selected steps and constraints. The original question
is authoritative. Independently check that the requested quantity matches the plan;
if a constraint misrepresents the question, explain the disagreement and solve the
original question rather than forcing the answer to satisfy that constraint. Supply independently computed values for all named variables.
Question: {question}
Frozen constraints: {checks}
Selected steps: {steps}
Return JSON only with response (reasoning string), variables (object mapping names
to numeric values), and answer (numeric string). Use exact fraction strings when
needed; do not include units or explanatory text in numeric values.

## refinement
Review this mathematical solution against the original question.
Question: {question}
Frozen constraints: {checks}
Solution: {solution}
Automatic checker feedback: {feedback}
Fix real mathematical errors. FAIL means a measured mismatch. UNVERIFIED means
the requirement was not measured. ERROR means verification is unavailable, not
proof that the solution is wrong. The extracted checks can be incorrect: keep a
correct solution and explain disagreement in response rather than changing the
answer just to satisfy a mistaken check. Return the full solution JSON containing
response, variables, and answer. Do not change the frozen checks.

## control
Review this mathematical solution carefully against the question and fix any errors.
If correct, return it unchanged.
Question: {question}
Solution: {solution}
Return the full solution JSON containing response, variables, and answer.

## plan_review
You are reviewing and, if needed, re-extracting Constraints-of-Thought from a math word problem.
Question: {question}
Proposed checks: {checks}
Check every relationship against the question, especially the requested final
quantity. A maximum choice is not a difference, and a percentage must be converted
to the correct rate. Confirm all input quantities and units, variable dependencies,
and that the answer variable represents what is asked. Correct the full plan if
needed; do not merely approve its arithmetic. Preserve requirements that cannot
be checked as unsupported with a reason. Return JSON only with a checks array
using the same fixed helper schema as the proposed checks. relation_holds supports
add, subtract, multiply, divide, maximum, minimum. comparison_holds takes left and
right operand objects and operator lt/le/eq/ge/gt, expected true. Operand objects
have exactly one key: variable (name) or literal (numeric value). value_equals
args contain only variable; its numeric expected is a top-level field. Do not
supply a guessed final answer as a stated input. Order definitions before uses.
