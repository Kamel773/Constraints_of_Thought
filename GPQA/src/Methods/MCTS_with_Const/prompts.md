# GPQA prompts

## constraints
Extract a search plan and verification checks for the GPQA question below.
Leave the calculations, scientific conclusions, and answer selection to the solver.

Question:
{question}

Search plan (Constraint-of-thoughts):
- Return one to five steps in dependency order. Use only the steps needed to
  distinguish the alternatives. A one-step plan is sufficient only when that
  step can resolve the question by itself. Count the steps before returning JSON.
- Work backward from the requested decision. Cover every independent clue that
  can change the choice, then include the decisive comparison. For a question
  combining an IR spectrum and candidate molecular formulas, plan to infer
  functional groups, derive elemental or unsaturation requirements, and compare
  the formulas against those requirements.
- Give each step a distinct Intent and one concrete Constraint. Name the relevant
  quantities or entities, the relationship to apply or establish, and any
  question-specific condition that governs it. Avoid generic steps like
  "analyze the question" or "choose the answer".
- Use question givens and earlier steps as inputs. State established laws with
  their applicability conditions. When a premise is disputed or is itself part
  of an option, ask the solver to establish it before using it.
- For quantitative questions, target the requested quantity and preserve relevant
  units, signs, or limiting conditions. For qualitative questions, identify the
  mechanism or criterion that distinguishes the competing claims. For example,
  "Identify which elementary step controls the rate under the stated conditions"
  is more actionable than "Analyze the reaction".
- If the question asks for an exception, a false statement, or a combination of
  claims, preserve that selection rule in the plan. Do not name a winning option.

Verification checks (checks):
- Return at least one check. Prioritize distinct, consequential conditions that
  could fail for a plausible wrong solution, such as a balance equation or a
  question-given bound. Reuse quantity names consistently between plan and checks.
- Compare independently computed solver quantities against a question-given
  condition or an applicable relationship. Avoid identities such as x = x,
  defining both sides by the same formula, or encoding qualitative claims as
  invented numbers or Boolean flags.
- Use unsupported for material premises beyond the helper contract. State the
  scientific fact or applicability condition that would need to be established.
  A fully qualitative question may have only unsupported checks.

Return only a JSON object with these two keys:
- "Constraint-of-thoughts": array of objects with integer "Step_id" (consecutive
  from 1) and nonempty strings "Intent" and "Constraint".
- "checks": array of objects with unique positive integer "id", nonempty string
  "intent", string "helper", object "args", and boolean "expected" set to true.

Available helpers and args (expected must always be true):
- expression_equals: left and right (arithmetic expression strings).
- comparison_holds: left, operator (lt/le/eq/ge/gt), right (expression strings).
- value_in_range: variable (name), minimum and/or maximum (numeric expressions; inclusive).
- units_compatible: left and right (expressions using solver variable names).
- conservation_holds: before and after (expressions for the declared balance).
- answer_matches_option: variable (a single identifier such as radius_ratio),
  options (an object keyed
  by A, B, C, and D, with each value taken from the corresponding option in the
  question). Use this helper only when all four choices are comparable scalar
  quantities and can be converted unambiguously to the same SI units. Preserve
  the original label-to-value mapping. The helper checks whether the computed
  result uniquely matches the solver's selected option.
- unsupported: reason (why available deterministic helpers cannot decide this claim).
expression_equals, conservation_holds, and answer_matches_option optionally accept
absolute_tolerance and relative_tolerance (nonnegative numeric expressions; default zero).
Use a tolerance only when justified by rounding or precision in the question.
Tolerance rule: abs(actual-expected) <= absolute_tolerance + relative_tolerance*abs(expected).

Expressions use named variables, decimal numbers, +, -, *, /, **, sqrt, abs, sin,
cos, tan, exp, log, pi, E. Independent numeric values must be supplied by the solver;
missing values and unsupported expressions cannot verify a condition.
Use valid nonreserved variable names consistently across checks. For dimensional
checks only +, -, *, /, bounded integer powers and sqrt are supported. Units use
kg, m, s, A, K, mol, cd, products, quotients, integer powers, or 1 for dimensionless.
Do not use derived-unit abbreviations or prefixes. Numeric variables must be in SI.
Dimension checks verify annotations, not conversions or the truth of scientific laws.

## step
You are an expert graduate-level STEM reasoning assistant solving a GPQA question.
Generate the next precise scientific reasoning step using the supplied intent and constraint.

Question:
{question}

Reasoning so far:
{steps}

Next constraint:
{constraint}

Return only a JSON object:
{{"Step":"reasoning for this step","Confidence":0.5}}
Confidence must be a number between zero and one.

## evaluation
Judge the candidate step given the reasoning so far and the current constraint.
Score from zero (incorrect, contradictory, or off-task) to one (scientifically
sound and directly advances the constraint). Lower the score for unsupported
assumptions, repetition, or a step that promises work without doing it.

Question:
{question}

Reasoning so far:
{steps}

Current constraint:
{constraint}

Candidate step:
{step}

Return only a JSON object: {{"score":0.5}}

## solution
You are an expert graduate-level STEM reasoning executor solving a GPQA question.
Use the search path as a starting point. Verify its assumptions and calculations,
complete any missing reasoning, and compare the relevant answer choices.
Explain the decisive evidence for your conclusion in the response field.

Question:
{question}

Steps:
{steps}

Extracted checks (compute your own variable values; do not copy expected values
to force a pass):
{checks}

Supply independently evaluated scalar values in variables, using the names in
the checks. Values may be numeric strings such as "3/2" or "sqrt(2)", never formulas
referring to other variables. Use SI values and annotate units using kg, m, s, A,
K, mol, cd, products, quotients, integer powers, or "1" for dimensionless.
Do not fabricate quantities for qualitative questions; empty objects are allowed.
Use the outer A/B/C/D labels on the final answer choices, even if the question
also contains a lettered list and an answer choice refers to one of its entries.

Return only a JSON object with four keys: "response" (your reasoning),
"variables" (an object of scalar values), "units" (an object of unit strings),
and "answer" (the single uppercase letter of your selected choice).

## refinement
Review and revise the original GPQA solution once using the verification feedback.
Resolve failed conditions when appropriate. ERROR means a malformed check, and
UNVERIFIED means the checker could not decide; neither proves the solution wrong.
Compute values independently when addressing verification feedback.
Even all PASS results establish only declared conditions, not the correctness of
scientific premises or the final answer. Independently review the question.

Question:
{question}

Original solution:
{solution}

Verification feedback:
{feedback}

Return only one JSON object with two fields. In "response", explain the decisive
reasoning for your choice. In "answer", give the selected uppercase letter
(A, B, C, or D). Replace the example values below with your own.
{{"response":"revised reasoning","answer":"A"}}
