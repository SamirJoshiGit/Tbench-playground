"""
Use this file to define pytest tests that verify the outputs of the task.

This file will be copied to /tests/test_outputs.py and run by the /tests/test.sh file
from the working directory.
"""
import json
from pathlib import Path
import pandas as pd
from sklearn.metrics import f1_score
def test_outputs():
    pred_path = Path("/app/predictions.csv")
    results_path = Path("/app/results.json")
    log_path = Path("/app/run.log")
    labelled_path = Path("/app/data/emails_labelled.csv")
    unlabelled_path = Path("/app/data/emails_unlabelled.csv")

    assert pred_path.exists(), "Missing /app/predictions.csv"
    assert results_path.exists(), "Missing /app/results.json"
    assert log_path.exists(), "Missing /app/run.log"
    assert labelled_path.exists(), "Missing /app/data/emails_labelled.csv"
    assert unlabelled_path.exists(), "Missing /app/data/emails_unlabelled.csv"

    preds = pd.read_csv(pred_path)
    truth = pd.read_csv(labelled_path)
    unlabelled = pd.read_csv(unlabelled_path)

    # predictions.csv format
    assert list(preds.columns) == ["prediction"], \
        "predictions.csv must contain exactly one column: prediction"

    assert len(preds) == len(truth), \
        "predictions.csv row count must match labelled dataset row count"

    assert len(preds) == len(unlabelled), \
        "predictions.csv row count must match unlabelled dataset row count"
    normalized_preds = preds["prediction"].astype(str).str.strip().str.lower()
    normalized_truth = truth["label"].astype(str).str.strip().str.lower()
    assert normalized_preds.isin(["spam", "ham"]).all(), \
        "Each prediction must be either 'spam' or 'ham'"
    assert normalized_truth.isin(["spam", "ham"]).all(), \
        "Ground-truth labels must be either 'spam' or 'ham'"
    f1 = f1_score(normalized_truth, normalized_preds, pos_label="spam")
    assert f1 > 0.95, f"F1 score too low: {f1:.6f}. Must be > 0.90"
    with results_path.open("r", encoding="utf-8") as f:
        results = json.load(f)

    assert isinstance(results, dict), "results.json must contain a JSON object"
    assert "f1_score" in results, "results.json missing key: f1_score"
    assert "num_rows" in results, "results.json missing key: num_rows"
    assert "positive_label" in results, "results.json missing key: positive_label"

    assert isinstance(results["f1_score"], (int, float)), \
        "results.json field f1_score must be numeric"

    assert results["num_rows"] == len(preds), \
        "results.json num_rows does not match predictions length"

    assert results["positive_label"] == "spam", \
        "results.json positive_label must be 'spam'"

    assert abs(float(results["f1_score"]) - float(f1)) < 1e-6, \
        f"Reported F1 {results['f1_score']} does not match computed F1 {f1}"

    log_text = log_path.read_text(encoding="utf-8").strip()
    assert log_text, "/app/run.log must not be empty"
