import json
from pathlib import Path

# # Path to your output file
output_path = (
    Path(__file__).resolve().parents[2]
    / "results" / "MCTS_with_ConsT"
    / "openai__gpt-4.1" / "run_1.json"
)


with open(output_path, "r") as f:
    data = json.load(f)

# Calculate
#  accuracy
correct = 0
total = 0

for entry in data[:]:
    predicted = str(entry["predicted_answer"])
    
    ground_truth = str(entry["ground_truth"])

    if str(predicted) == str(ground_truth):
        correct += 1
    # else:
    #     print(entry)
    total += 1

accuracy = correct / total if total > 0 else 0

print(f"Total examples: {total}")
print(f"Correct predictions: {correct}")
print(f"Accuracy: {accuracy:.2%}")
