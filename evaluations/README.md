# Evaluation results

Aggregate measurements from Workday Lens development, collected May 10–July 1, 2026 and exported on November 10, 2026.

**25 local/open-weight model identities · 4 closed-source generation models · 33,981 quality judgments**

[Methods and limitations](../docs/evaluation.md) · [All models](../docs/evaluation-models.md) · [Judge scores](../docs/evaluation-judges.md) · [Prompt experiments](../docs/evaluation-prompts.md) · [Metric dictionary](../docs/evaluation-metrics.md)

[Explore the tables locally with Python](../tools/README.md).

## Aggregate tables

| File | Contents |
| --- | --- |
| [Summary](results/summary.json) | Verified counts, collection dates and checksums for the main CSV exports |
| [Configurations](results/configurations.csv) | All 46 normalized model/runtime/modality/prompt configurations, including failures |
| [Generation levels](results/generation-levels.csv) | Generation status, latency and token aggregates by hierarchy level |
| [Judge scores](results/judge-scores.csv) | Quality and opportunity aggregates with per-metric denominators |
| [Judge levels](results/judge-levels.csv) | Judge results by hierarchy level |
| [Judge runs](results/judge-runs.csv) | Completed/failed counts and recorded judge identities |
| [Runtime metadata](results/runtime-metadata.csv) | Recorded hardware/runtime fields; missing metadata remains unknown |
| [Stored metrics](results/stored-metrics.csv) | All 32 stored metric names, including documented heuristics and placeholders |
| [Prompt sweeps](results/prompts) | Four retained 50-card experiments with all tested variants |

## Reading the results

Quality judgments comprise 25,884 reference-based assessments and 8,097 source-grounded assessments. A separate 21,897 assessments explore workflow opportunities. Repeated judgments cover 589 distinct source buckets, with overlapping time ranges and unequal coverage across models. These totals are not independent test examples or a controlled leaderboard.

Missing values, failures and zero scores are distinct. Perplexity has no numeric measurements, and timeline ordering was a constant placeholder. Consult the metric dictionary before comparing scores.

The exports contain aggregate numbers and model/configuration labels. Personal activity text, source IDs, screenshots, individual model responses, judge rationales and API credentials are excluded.
