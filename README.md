<p align="center"><img src="assets/workday-lens-logo.svg" width="88" alt="Workday Lens" /></p>

# Workday Lens · [navya.ai](https://navya.ai)

**A private memory of your workday.**

Turn a day of desktop activity into a timeline you can understand. Workday Lens by Navya AI follows the context of your work across apps, documents, browsers and meetings, then turns it into clear insights: what you worked on, where your focus went, and how the day unfolded.

That history becomes a lasting, structured memory on your machine, from short activity windows to daily and weekly summaries. It is also a foundation for giving your AI agents useful work context. Developers can retrieve summaries through the local API today; dedicated agent connectors are on the [roadmap](docs/roadmap.md#memory-for-your-agents). [Explore the agent-memory direction →](integrations/README.md)

[Windows beta download](https://navya.ai/download) · [How it works](#how-it-works) · [Model support](#model-support) · [Evaluation](docs/evaluation.md) · [Architecture](architecture/README.md)

## Product preview

### Daily dashboard

![Workday Lens daily dashboard](docs/images/navya-dashboard.webp)

### Detailed timeline

![Workday Lens hierarchical activity timeline](docs/images/navya-timeline.webp)

*The evaluation below contains real aggregate benchmark results. Private work history is not published.*

## Evaluation

Development included **46 model/runtime/modality/prompt configurations across 25 local/open-weight and 4 closed-source model identities**, spanning quantized local models, text/image inputs and hierarchical summaries. The saved archive contains **27,666 generation records** and **55,878 completed LLM judgments**: 33,981 quality judgments plus 21,897 exploratory workflow-opportunity assessments.

The evaluation workflow combines GPT-5.4/GPT-5.5/GPT-5.4-mini judges, reference agreement, source-grounded faithfulness/coverage/precision, schema validity, latency and token-use tracking. Four retained 50-card prompt sweeps show how prompt changes were compared, including regressions.

![Faithfulness and coverage for all 16 source-grounded configurations, sorted by overall score from highest to lowest](docs/images/evaluation-source-grounded.svg)

All **16 configurations** from the source-grounded evaluation appear together, sorted by recorded mean overall score from highest to lowest. The bars show faithfulness and coverage, with sample counts beside each row.

**[Open-weight vs. closed-source results →](docs/evaluation-comparison.md)** · [Evaluation methods](docs/evaluation.md) · [All model results](docs/evaluation-models.md) · [Judge scores](docs/evaluation-judges.md) · [Prompt experiments](docs/evaluation-prompts.md) · [Aggregate results](evaluations/README.md)

*These are retrospective development results with uneven coverage, not a controlled leaderboard. Counts include failed generation configurations; 24 of the 25 local model identities produced successful outputs. Repeated judgments cover 589 distinct source buckets, not 55,878 independent examples. The report distinguishes measured quality, heuristics and unavailable metrics.*

## What it does

- **Reconstructs context:** turns accessibility events and application metadata into structured activity descriptions, goals, projects, and next steps.
- **Summarizes at multiple scales:** builds from short windows to 5-minute, 15-minute, hourly, daily, and weekly summaries in the macOS development version.
- **Makes results inspectable:** drill into the timeline, source excerpts, model responses, token usage, and latency.
- **Builds reusable work context:** keeps structured summaries, goals, projects and their time ranges accessible through a local API for developer-built agent workflows.
- **Supports local inference:** the macOS development version can run Qwen through llama.cpp; a configured OpenAI provider is also available.
- **Keeps you in control:** local capture buffers, local storage, pause/resume, and optional screenshots disabled by default on macOS.

This is a personal activity tool. It infers context from incomplete evidence; its summaries are not an authoritative record of productivity. It does not autonomously operate your desktop.

## Memory for your agents

Your work does not begin when you open a chat. Workday Lens preserves the context around it: the project you were working on, the task you returned to, and the details behind a daily summary. The aim is to let the agents you choose start with that context instead of asking you to reconstruct it each time.

Today, developers can use the local API to retrieve selected summaries and inspect their underlying activity. Ready-made connectors for assistants such as Claude and Codex, portable context exports, and controls for scoped sharing are planned. [Current API and integration roadmap →](integrations/README.md)

## Platform status

| Version | Status | Availability |
| --- | --- | --- |
| Windows beta | Installed and tested by the maintainer on a Windows machine | [Download from navya.ai](https://navya.ai/download) |
| Windows ARM64 | Separate packaging implementation; native ARM64 validation remains release work | In development |
| macOS | Development version used and verified by the maintainer | Public installer planned |

The macOS development version includes the newer capture pipeline, hierarchical timeline, local Qwen integration, and resource monitor. These features are **not all present in the downloadable Windows beta**.

## Model support

The inference provider depends on the version you run. **Evaluating a model does not mean it is integrated into the desktop app.**

| Version / workflow | Inference | Maturity |
| --- | --- | --- |
| Windows beta | OpenAI API with your own API key | Existing beta; local-model support planned |
| macOS development | OpenAI API **or local Qwen3.5-4B Q4_K_M via llama.cpp** | Integration verified by the maintainer; public installer planned |
| Evaluation workflow | 25 local/open-weight and 4 closed-source model identities investigated | Research coverage; not a list of supported app providers |

Local Qwen handles activity windows, hierarchical summaries and day stories; Gantt ranking/composition currently use deterministic fallbacks in local mode. Broader local-model choice, Windows local inference, and packaged setup are [roadmap work](docs/roadmap.md#inference-and-model-choice). [Provider details →](platforms/README.md)

## How it works

```mermaid
flowchart LR
    W[Windows: NVDA + Python relay] --> I[Platform ingest]
    M[macOS: Swift accessibility helper] --> I
    I --> B[Local buffers + SQLite]
    B --> Q[Window assembly + worker queues]
    Q --> L[Structured LLM analysis]
    L --> R[Hierarchical summaries]
    R --> T[Timeline + day story]
    L -. source evidence .-> T
```

*The diagram describes the two implementations. The hierarchy and local Qwen path are in the macOS development version; Windows beta uses its earlier analysis pipeline.*

The engineering focus is turning noisy, continuous desktop observations into useful context with bounded prompts, background processing, recoverable queues, and inspectable evidence. The [architecture guide](architecture/README.md) explains the implementation and tradeoffs.

| Layer | Implementation |
| --- | --- |
| Native capture | Swift, AppKit, Accessibility APIs, CGEventTap; NVDA/Python on Windows |
| Backend | Python, FastAPI, Pydantic, SQLAlchemy, SQLite |
| Inference | Structured prompts, OpenAI API, local Qwen via llama.cpp |
| Frontend | TypeScript, React, Next.js, TanStack Query |
| Distribution | Windows launcher, PyInstaller, Inno Setup; macOS packaging planned |

## Privacy and limitations

**Local storage does not mean every inference mode is offline.** With the OpenAI provider enabled, captured text and selected contextual summaries are sent to OpenAI using your API key. Local Qwen keeps inference on the machine after runtime/model downloads.

Accessibility text can contain sensitive information. Redaction is best effort. The local API has no user authentication and must remain bound to loopback. Read [privacy and data handling](docs/privacy.md) before enabling capture. Never post real activity logs, screenshots, databases, or keys in issues.

## Explore the project

| Area | Contents |
| --- | --- |
| [Architecture](architecture/README.md) | Capture pipeline, background analysis, hierarchical context and tradeoffs |
| [Platforms](platforms/README.md) | Windows and macOS status, inference providers and distribution |
| [Integrations](integrations/README.md) | Local activity API and the agent-memory roadmap |
| [Evaluations](evaluations/README.md) | Aggregate results across model, runtime and prompt configurations |
| [Tools](tools/README.md) | Python utility for exploring evaluation scores and verifying exports |
| [Documentation](docs/README.md) | Metrics, privacy, prompt experiments and development priorities |

## What comes next

[Roadmap](docs/roadmap.md) · [Agent memory](integrations/README.md) · [Evaluation methods](docs/evaluation.md) · [Privacy and data handling](docs/privacy.md)

## About

Built by [Rahul Meena](https://github.com/rahulmeena). [navya.ai](https://navya.ai) hosts the product introduction and Windows beta download.
