import os
import csv
import shutil
import random

RAW_DIR = "/app/raw"
TRAIN_DIR = "/app/train"
TEST_DIR = "/app/test"
LABEL_FILE = "/tests/expected_labels.csv"

random.seed(1337)

TRAIN_RATIO = 0.7

class_map = {
    "benignware": 0,
    "ransomware": 1,
}

class_dirs = {
    "benignware": [os.path.join(RAW_DIR, "benignware")],
    "ransomware": [
        os.path.join(RAW_DIR, "ransomware", "recon"),
        os.path.join(RAW_DIR, "ransomware", "exfil"),
        os.path.join(RAW_DIR, "ransomware", "exec"),
    ],
}

os.makedirs(TRAIN_DIR, exist_ok=True)
os.makedirs(TEST_DIR, exist_ok=True)
os.makedirs("/tests", exist_ok=True)

test_items = []

for class_name, src_dirs in class_dirs.items():
    label = class_map[class_name]

    files = []
    for src_dir in src_dirs:
        for root, _, filenames in os.walk(src_dir):
            for filename in filenames:
                src = os.path.join(root, filename)
                if os.path.isfile(src) and not filename.startswith("."):
                    files.append(src)

    if not files:
        raise RuntimeError(f"No files found for class {class_name} in {src_dirs}")

    random.shuffle(files)

    split_idx = int(len(files) * TRAIN_RATIO)


    if len(files) > 1:
        split_idx = max(1, min(split_idx, len(files) - 1))

    train_files = files[:split_idx]
    test_files = files[split_idx:]

    train_class_dir = os.path.join(TRAIN_DIR, class_name)
    os.makedirs(train_class_dir, exist_ok=True)

    for i, src in enumerate(train_files):
        ext = os.path.splitext(src)[1] or ".txt"
        dst = os.path.join(train_class_dir, f"{class_name}_{i:03d}{ext}")
        shutil.copyfile(src, dst)

    for src in test_files:
        test_items.append((src, label))

random.shuffle(test_items)

labels = []

for i, (src, label) in enumerate(test_items):
    new_name = f"unlabelled_{i:03d}.txt"
    dst = os.path.join(TEST_DIR, new_name)
    shutil.copyfile(src, dst)
    labels.append((new_name, label))

with open(LABEL_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["filename", "label"])
    writer.writerows(labels)

print("Prepared binary ransomware classification data.")
print(f"Training directory: {TRAIN_DIR}")
print(f"Test directory: {TEST_DIR}")
print(f"Test samples: {len(labels)}")