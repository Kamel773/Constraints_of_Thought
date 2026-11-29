import json
from pathlib import Path

# # Path to your output file
output_path = (
    Path(__file__).resolve().parents[2]
    / "results" / "MCTS_with_ConsT"
    / "openai__gpt-4.1" / "run_2_refinement.json"
)


with open(output_path, "r") as f:
    data = json.load(f)

# Calculate
#  accuracy
correct = 0
total = 0



for entry in data[:]:
    Correct = str(entry["Correct"])

    if Correct == 'yes':
        correct += 1
    total += 1

accuracy = correct / total if total > 0 else 0

print(f"Total examples: {total}")
print(f"Correct predictions: {correct}")
print(f"Accuracy: {accuracy:.2%}")

# print(30 * '*')
# for subject in subjects:
#     for entry in data:
#         Correct = str(entry["verified_answer_Correct"])
#         if subject != entry["Subject"]:
#             continue
#         if Correct == 'yes':
#             correct += 1
#         total += 1

#     accuracy = correct / total if total > 0 else 0
#     print(f"{subject}: {accuracy:.2%}")
