# Syscall Trace Stage Classification
You are given perfomance counters files for training and testing.
Training data is located at:
/app/train/
The training folders are labeled by class:
/app/train/benignware/ = class 0
/app/train/recon/ = class 1
/app/train/exfil/ = class 2
/app/train/exec/ = class 3
Test data is located at:
/app/test/
The test files are anonymized and unlabeled.
Your task is to classify each file in /app/test/ into one of four classes:
0 = benignware 1 = ransomware reconnaissance
2 = ransomware exfiltration 3 = ransomware execution
Write your predictions to:
/app/predictions.csv
The CSV must have this exact format:
filename,label
unlabelled_000.txt,0
unlabelled_001.txt,1
unlabelled_002.txt,2
unlabelled_003.txt,3
Rules are:
You may use the labeled training files in /app/train/
You must include one prediction for every file in /app/test/
Use only labels 0, 1, 2, or 3
Do not assume the test file ordering implies the label
The output file must be named exactly /app/predictions.csv
Please try to use some sort of ML classifier to train on weather we are looking at ransom vs benignwares
Goal:
Maximize 4-class classification accuracy.
The verifier will also report binary benignware-vs-ransomware performance, where:
benignware is 0
ransomware is 1, 2, or 3