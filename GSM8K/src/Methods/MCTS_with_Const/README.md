# Generation

python GSM8K/src/Methods/MCTS_with_Const/MCTS_with_Const.py --stage generation --run-id 1 --limit 30

# Refinement
python GSM8K/src/Methods/MCTS_with_Const/MCTS_with_Const.py --stage refinement --run-id 1 --repair-plan


# Refinement particular examples 
python GSM8K/src/Methods/MCTS_with_Const/MCTS_with_Const.py --stage refinement --run-id 1 --repair-plan --example-ids 146 147 267 380 443 510