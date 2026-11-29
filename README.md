# Constraints of Thought

This repository contains the code and experimental results accompanying our submission to Transactions on Machine Learning Research (TMLR). It includes constraint-guided reasoning methods and baseline methods evaluated across mathematical reasoning, question answering, CAD generation, and Risk planning tasks.

## Repository structure

- `GSM8K/`, `Math_500/`, and `GPQA/`: reasoning and question-answering experiments.
- `CADPrompt/`: CAD generation experiments, including dataset files and evaluation code.
- `risk/`: Risk planning experiments, including dataset files and supporting tools.
- `Analysis/`: scripts and figures for comparing experimental results.

The task directories contain method implementations under `src/Methods/`, evaluation code under `src/Evaluation/`, and saved results in their results directories. Some methods include additional instructions in their own README files.