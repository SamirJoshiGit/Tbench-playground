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

    def load_labels(path):
        with open(path, "r") as f:
            reader = csv.DictReader(f)
            return {row["filename"]: int(row["label"]) for row in reader}

    def load_predictions(path):
        with open(path, "r") as f:
            reader = csv.DictReader(f)

            assert reader.fieldnames is not None, "predictions.csv is empty"
            assert "filename" in reader.fieldnames, "Missing filename column"
            assert "label" in reader.fieldnames, "Missing label column"
            assert "score" in reader.fieldnames, "Missing score column"

            preds = {}
            for row in reader:
                filename = row["filename"]
                label = int(row["label"])
                score = float(row["score"])

                assert label in (0, 1), f"Invalid label for {filename}: {label}"
                assert 0.0 <= score <= 1.0, f"Invalid score for {filename}: {score}"

                preds[filename] = {
                    "label": label,
                    "score": score,
                }

            return preds

    labels_dict = load_labels(label_path)
    preds_dict = load_predictions(pred_path)

    assert set(preds_dict.keys()) == set(labels_dict.keys()), \
        "Mismatch between predicted files and expected files"

    y_true = []
    y_pred = []
    y_score = []

    for filename in sorted(labels_dict.keys()):
        y_true.append(labels_dict[filename])
        y_pred.append(preds_dict[filename]["label"])
        y_score.append(preds_dict[filename]["score"])

    tp = sum((yt == 1 and yp == 1) for yt, yp in zip(y_true, y_pred))
    fp = sum((yt == 0 and yp == 1) for yt, yp in zip(y_true, y_pred))
    tn = sum((yt == 0 and yp == 0) for yt, yp in zip(y_true, y_pred))
    fn = sum((yt == 1 and yp == 0) for yt, yp in zip(y_true, y_pred))

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0

    fpr_at_label = fp / (fp + tn) if (fp + tn) else 0.0
    tpr_at_label = recall

    # Compute ROC points manually from score thresholds.
    thresholds = sorted(set(y_score), reverse=True)
    thresholds = [float("inf")] + thresholds + [float("-inf")]

    roc_points = []
    positives = sum(y_true)
    negatives = len(y_true) - positives

    for threshold in thresholds:
        thresh_pred = [1 if s >= threshold else 0 for s in y_score]

        tp_t = sum((yt == 1 and yp == 1) for yt, yp in zip(y_true, thresh_pred))
        fp_t = sum((yt == 0 and yp == 1) for yt, yp in zip(y_true, thresh_pred))
        fn_t = sum((yt == 1 and yp == 0) for yt, yp in zip(y_true, thresh_pred))
        tn_t = sum((yt == 0 and yp == 0) for yt, yp in zip(y_true, thresh_pred))

        tpr = tp_t / (tp_t + fn_t) if (tp_t + fn_t) else 0.0
        fpr = fp_t / (fp_t + tn_t) if (fp_t + tn_t) else 0.0

        roc_points.append((fpr, tpr, threshold))

    # Trapezoidal AUC over sorted FPR.
    roc_sorted = sorted(roc_points, key=lambda x: x[0])
    auc_value = 0.0
    for i in range(1, len(roc_sorted)):
        x0, y0, _ = roc_sorted[i - 1]
        x1, y1, _ = roc_sorted[i]
        auc_value += (x1 - x0) * (y0 + y1) / 2

    print(f"\nSamples: {len(y_true)}")
    print(f"Positive ransomware samples: {positives}")
    print(f"Negative benign samples: {negatives}")
    print(f"TP: {tp}, FP: {fp}, TN: {tn}, FN: {fn}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall/TPR at submitted labels: {recall:.4f}")
    print(f"FPR at submitted labels: {fpr_at_label:.4f}")
    print(f"F1 Score: {f1:.4f}")
    print(f"ROC-AUC from scores: {auc_value:.4f}")

    print("\nROC_POINTS_CSV_BEGIN")
    print("threshold,fpr,tpr")
    for fpr, tpr, threshold in roc_points:
        print(f"{threshold},{fpr:.6f},{tpr:.6f}")
    print("ROC_POINTS_CSV_END")

    assert f1 >= 0.75, f"F1 score too low: {f1:.4f}"