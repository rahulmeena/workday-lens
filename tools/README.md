# Evaluation explorer

A small Python utility for inspecting the published Workday Lens aggregate tables. It reads local CSV/JSON files, requires no third-party packages or API keys, and makes no network calls.

Run these commands from the repository root with **Python 3.9 or newer**:

```bash
python3 tools/explore_results.py summary
python3 tools/explore_results.py models
python3 tools/explore_results.py scores --run R01
python3 tools/explore_results.py scores --run R01 --metric faithfulness_score
python3 tools/explore_results.py scores --run R05 --metric coverage_score
python3 tools/explore_results.py verify
```

On Windows, use `py -3` if that is how Python is installed. Paths are resolved relative to the script, so the utility also works when invoked from another directory.

## Commands

| Command | Output |
| --- | --- |
| `summary` | Archive counts and completed quality judgments, excluding opportunity assessments from the quality total |
| `models` | Every model/runtime/modality configuration, including failed runs |
| `scores --run RUN` | Recorded scores grouped by run, suite and judge, with sample counts and failures |
| `verify` | SHA-256 verification of the seven CSV exports listed in the summary manifest; nonzero exit status on mismatch |

Scores are printed as Markdown tables. Redirect output to a file to keep a local comparison:

```bash
python3 tools/explore_results.py scores --run R01 > source-grounded-results.md
```

## Interpretation

- Runs with multiple judges remain separate. The utility does not merge different rubrics or recompute final scores.
- `final_score` uses the recorded 0–100 scale. Faithfulness, coverage, precision, usefulness, noise and hallucination rate use the recorded 0–1 scales.
- Noise and hallucination rate sort ascending; the other supported scores sort descending. Missing or unmeasured scores remain missing and appear last.
- `Metric N` is the metric's recorded denominator, not a count of independent test examples.
- Modalities and reference controls remain visible. The source inputs and sample sizes are not matched across every model.
- Checksums detect changes relative to the published manifest; they do not establish benchmark validity.

[Evaluation methods](../docs/evaluation.md) · [Metric dictionary](../docs/evaluation-metrics.md) · [Aggregate files](../evaluations/README.md)
