#!/usr/bin/env python3
"""Inspect published Workday Lens aggregates with Python's standard library."""

import argparse
import csv
import hashlib
import itertools
import json
import math
from pathlib import Path


RESULTS = Path(__file__).resolve().parents[1] / "evaluations" / "results"
METRICS = (
    "final_score", "faithfulness_score", "coverage_score", "precision_score",
    "usefulness_score", "noise_score", "hallucination_rate",
)
LOWER_IS_BETTER = {"noise_score", "hallucination_rate"}


def read_csv(name):
    with (RESULTS / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def table(headers, rows):
    print("| " + " | ".join(headers) + " |")
    print("| " + " | ".join("---" for _ in headers) + " |")
    for row in rows:
        print("| " + " | ".join(str(value).replace("|", "\\|") for value in row) + " |")


def score(row, metric):
    """Missing measurements stay missing, even when a placeholder is numeric."""
    if not row.get(metric) or int(row.get(metric + "_n") or 0) == 0:
        return None
    value = float(row[metric])
    return value if math.isfinite(value) else None


def summary():
    data = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))
    runs = read_csv("judge-runs.csv")
    quality = sum(int(row["succeeded"]) for row in runs
                  if row["suite"] in {"reference", "source_grounded"})
    table(["Measure", "Count"], [
        ["Local/open-weight model identities", data["local_model_identities"]],
        ["Closed-source generation models", data["api_model_identities"]],
        ["Configurations", data["configurations"]],
        ["Generation records", data["generation_records"]],
        ["Completed quality judgments", quality],
        ["All completed judgments", data["judge_statuses"]["succeeded"]],
        ["Distinct judged source buckets", data["unique_judged_source_items"]],
    ])
    print("\nRepeated judgments and overlapping time buckets are not independent examples.")


def models():
    table(["ID", "Model / configuration", "Runtime", "Input", "Succeeded", "Failed"],
          ([r["config_id"], r["model"], r["runtime"], r["modality"],
            r["succeeded"], r["failed"]] for r in read_csv("configurations.csv")))


def scores(run, metric):
    configs = {r["config_id"]: r for r in read_csv("configurations.csv")}
    rows = [r for r in read_csv("judge-scores.csv") if r["run"] == run]
    print("Historical development results; sample sizes and evidence subsets differ.")
    print("Scores are sorted within each run/suite/judge cohort, without pooling judges.")
    key = lambda row: (row["run"], row["suite"], row["judge"])
    for cohort, group in itertools.groupby(sorted(rows, key=key), key=key):
        def order(row):
            value = score(row, metric)
            return (value is None, 0 if value is None else
                    value if metric in LOWER_IS_BETTER else -value, row["config_id"])

        ordered = sorted(group, key=order)
        print("\n## " + " / ".join(cohort))
        direction = "lower" if metric in LOWER_IS_BETTER else "higher"
        print(f"\n{metric}: {direction} is better; missing measurements appear last.\n")
        output = []
        for row in ordered:
            config = configs[row["config_id"]]
            value = score(row, metric)
            output.append([
                row["config_id"], config["model"], config["modality"],
                "—" if value is None else f"{value:.4f}",
                row.get(metric + "_n") or "0", row["failed"],
            ])
        table(["ID", "Model / configuration", "Input", metric, "Metric N", "Failed"], output)
    print("\nReference controls, differing modalities and failed configurations are retained.")
    print("See docs/evaluation.md for methods and limitations.")


def verify():
    manifest = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))
    failures = []
    for name, expected in manifest["csv_sha256"].items():
        path = RESULTS / name
        matches = path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected
        print(f"{'OK' if matches else 'FAIL'}  {name}")
        if not matches:
            failures.append(name)
    print("\nChecksums cover the seven main CSV exports; they do not validate model quality.")
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("summary", help="Show archive counts and quality-judgment totals")
    commands.add_parser("models", help="List every configuration, including failures")
    commands.add_parser("verify", help="Verify the seven main CSV checksums")
    compare = commands.add_parser("scores", help="Sort recorded scores within judge cohorts")
    compare.add_argument("--run", required=True,
                         choices=sorted({r["run"] for r in read_csv("judge-runs.csv")}))
    compare.add_argument("--metric", choices=METRICS, default="final_score")
    args = parser.parse_args()
    if args.command == "summary":
        summary()
    elif args.command == "models":
        models()
    elif args.command == "scores":
        scores(args.run, args.metric)
    else:
        return verify()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
