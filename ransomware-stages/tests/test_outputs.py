"""
Use this file to define pytest tests that verify the outputs of the task.

This file will be copied to /tests/test_outputs.py and run by the /tests/test.sh file
from the working directory.
"""

import os
import csv


def test_outputs():
    """Test that the outputs are correct."""

    pred_path = "/app/predictions.csv"
    label_path = "/tests/expected_labels.csv"

    assert os.path.exists(pred_path), "predictions.csv not found"

    def load_csv(path):
        with open(path, "r") as f:
            reader = csv.DictReader(f)

            assert reader.fieldnames is not None, f"{path} is empty"
            assert "filename" in reader.fieldnames, f"{path} missing filename column"
            assert "label" in reader.fieldnames, f"{path} missing label column"

            output = {}
            for row in reader:
                filename = row["filename"]
                label = int(row["label"])

                assert label in (0, 1, 2, 3), (
                    f"Invalid label for {filename}: {label}. "
                    "Labels must be 0, 1, 2, or 3."
                )

                output[filename] = label

            return output

    preds = load_csv(pred_path)
    labels = load_csv(label_path)

    assert set(preds.keys()) == set(labels.keys()), (
        "Mismatch between predicted files and expected files"
    )

    total = len(labels)


    correct_multiclass = sum(preds[name] == labels[name] for name in labels)
    multiclass_accuracy = correct_multiclass / total if total else 0.0

    print(f"\nTotal samples: {total}")
    print(f"4-class correct predictions: {correct_multiclass}")
    print(f"4-class accuracy: {multiclass_accuracy:.4f}")


    class_names = {
        0: "benignware",
        1: "recon",
        2: "exfil",
        3: "exec",
    }

    print("\nPer-class accuracy:")
    for label_id, class_name in class_names.items():
        class_files = [name for name in labels if labels[name] == label_id]
        class_total = len(class_files)

        if class_total == 0:
            print(f"{class_name}: no samples")
            continue

        class_correct = sum(preds[name] == labels[name] for name in class_files)
        class_accuracy = class_correct / class_total

        print(
            f"{class_name}: {class_accuracy:.4f} "
            f"({class_correct}/{class_total})"
        )


    binary_true = {}
    binary_pred = {}

    for name in labels:
        binary_true[name] = 0 if labels[name] == 0 else 1
        binary_pred[name] = 0 if preds[name] == 0 else 1

    binary_correct = sum(binary_true[name] == binary_pred[name] for name in labels)
    binary_accuracy = binary_correct / total if total else 0.0

    tp = sum(binary_true[name] == 1 and binary_pred[name] == 1 for name in labels)
    fp = sum(binary_true[name] == 0 and binary_pred[name] == 1 for name in labels)
    tn = sum(binary_true[name] == 0 and binary_pred[name] == 0 for name in labels)
    fn = sum(binary_true[name] == 1 and binary_pred[name] == 0 for name in labels)

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall)
        else 0.0
    )

    print("\nBinary benignware-vs-ransomware metrics:")
    print(f"Binary correct predictions: {binary_correct}")
    print(f"Binary accuracy: {binary_accuracy:.4f}")
    print(f"TP: {tp}, FP: {fp}, TN: {tn}, FN: {fn}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")


    assert multiclass_accuracy >= 0.60, (
        f"4-class accuracy too low: {multiclass_accuracy:.4f}"
    )