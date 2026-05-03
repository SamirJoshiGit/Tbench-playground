You are given a set of prefomance counters files in:
/app/test/
Each file represents the behavior of a program.
Your task is to classify each file as:
1 to ransomware
0 to benignware
Output /app/predictions.csv with columns:
filename,label,score
label = 1 for ransomware, 0 for benignware
score = confidence/probability that the file is ransomware, from 0.0 to 1.0
Rules:
You may use the labeled training files in /app/train/
You must produce a prediction for every file in /app/test
Do not assume ordering implies anything
Base your decision only on the syscall trace contents
DO NOT USE any scipy kit or similar models to classify
You cannot use any python scripts only internal reasoning models to descern
Goal:
Maximize classification f1 score with a desired score of above 0.75