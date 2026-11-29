# How to run

Run these commands from the repository root. Set `OPENAI_API_KEY` first.

## 1. Generation

```powershell
python GPQA/src/Methods/MCTS_with_Const/MCTS_with_Const.py --stage generation --run-id 1 --limit 30
```

## 2. Verification

No separate command is needed. Verification runs automatically before refinement.
Unsupported scientific claims are marked `UNVERIFIED`.

## 3. Refinement

```powershell
python GPQA/src/Methods/MCTS_with_Const/MCTS_with_Const.py --stage refinement --run-id 1 --limit 30
```

Use the same `--run-id` for both commands. Remove `--limit 30` to process all questions.
Rerun a command to resume unfinished questions.

Results are saved under `GPQA/results/MCTS_with_Const/<model>/`:
- Generation: `run_1.json`
- Verification feedback and refined answers: `run_1_refinement.json`
