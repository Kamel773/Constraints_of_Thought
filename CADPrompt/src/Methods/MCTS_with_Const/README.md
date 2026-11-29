

# Generation
python .\CADPrompt\src\Methods\MCTS_with_Const\MCTS_with_Const.py --stage generate --problems .\CADPrompt\src\Methods\MCTS_with_Const\problem_ids_200.txt --output .\CADPrompt\results\MCTS_with_Const\helpers_200_run_3 --max-workers 20

# Verification
python .\CADPrompt\src\Methods\MCTS_with_Const\MCTS_with_Const.py --stage verify --problems .\CADPrompt\src\Methods\MCTS_with_Const\problem_ids_200.txt --output .\CADPrompt\results\MCTS_with_Const\helpers_200_run_3 --max-workers 20

# Refinement
python .\CADPrompt\src\Methods\MCTS_with_Const\MCTS_with_Const.py --stage refine --problems .\CADPrompt\src\Methods\MCTS_with_Const\problem_ids_200.txt --output .\CADPrompt\results\MCTS_with_Const\helpers_200_run_3 --condition both --max-workers 20


# Analyze
python .\CADPrompt\src\Methods\MCTS_with_Const\MCTS_with_Const.py --stage analyze --problems .\CADPrompt\src\Methods\MCTS_with_Const\problem_ids_200.txt --output .\CADPrompt\results\MCTS_with_Const\helpers_200_run_2

python .\CADPrompt\src\Methods\MCTS_with_Const\analyze.py .\CADPrompt\results\MCTS_with_Const\helpers_200_run_1 --problems .\CADPrompt\src\Methods\MCTS_with_Const\problem_ids_200.txt

| Action | `MCTS_with_Const.py --stage analyze` | `analyze.py` directly |
|---|---|---|
| Reads STL geometry and calculates HD | Yes | No |
| Creates/overwrites `refinement.csv` | Yes | No—reads existing CSV |
| Summarizes coverage, soundness, mutations, and refinement | Yes | Yes |
| Saves `analysis.txt` | Yes | No—prints to terminal |
| Saves `analysis_errors.json` | Yes | No |
| Makes LLM calls | No | No |