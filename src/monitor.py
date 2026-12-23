"""Offline monitoring demo for synthetic ADF pipeline runs."""
import argparse
import csv
import json
from pathlib import Path

def analyze(rows, threshold=600):
    alerts = []
    for row in rows:
        if row["status"] == "Failed":
            action = {"Timeout": "Check source availability and retry policy",
                      "AuthenticationFailed": "Check managed identity and permissions"}.get(row["error_code"], "Inspect activity output")
            alerts.append({"run_id": row["run_id"], "severity": "P2", "action": action})
        elif row["status"] == "Succeeded" and int(row["duration_seconds"]) > threshold:
            alerts.append({"run_id": row["run_id"], "severity": "P3", "action": "Investigate SLA breach"})
    return alerts

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path(__file__).resolve().parents[1] / "data/pipeline_runs.csv")
    parser.add_argument("--threshold", type=int, default=600)
    args = parser.parse_args()
    with args.input.open(newline="", encoding="utf-8") as f:
        print(json.dumps(analyze(csv.DictReader(f), args.threshold), indent=2))
