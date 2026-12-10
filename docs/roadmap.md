# Roadmap

These are development priorities, not release-date commitments.

## Release foundations

- Converge Windows/macOS adapters around a shared ingest contract while preserving the working Windows distribution.
- Package and verify a signed/notarized macOS app on a fresh machine.
- Establish reproducible Windows builds and maintain dependency notices.
- Record per-platform smoke tests and installer provenance for future releases.

## Privacy and reliability

- App exclusions, retention controls, and deletion workflows.
- macOS Keychain integration for API keys.
- Stronger local API trust boundaries and redaction coverage.
- Tests for interrupted uploads, duplicate events, queue recovery, and time-zone boundaries.

## Inference and model choice

- Bring local inference to Windows while retaining the existing OpenAI API path.
- Package and validate the existing macOS Qwen3.5-4B integration on fresh machines.
- Add documented provider/model selection for additional local and cloud models, guided by measured quality and resource use.
- Close feature gaps between providers, including local Gantt ranking/composition.
- Compare candidate defaults on matched source inputs, with quality, memory, latency and cost reported separately.

Today, Windows beta uses OpenAI for real inference; the macOS development version already implements OpenAI and local Qwen. [Current support and limitations](../platforms/README.md).

## Context quality

- Build on the [published evaluation archive](evaluation.md): 46 configurations, reference/source-grounded judgments, runtime metrics and prompt-regression sweeps.
- Publish a synthetic/consented evaluation set with a held-out split for activity/goal extraction and summary fidelity.
- Calibrate and blind judge rubrics against human labels; extend source-grounded coverage to newer local models.
- Standardize model revisions, prompts, hardware and input cohorts for reproducible latency, memory, token-use and evidence-loss comparisons.
- Better project continuity across apps and summary levels.
- Pagination and incremental updates for long histories.

Historical aggregate scores and their limitations are published. A shareable dataset and controlled comparisons are the next step before making general quality or performance claims.

## Memory for your agents

- Turn the existing local activity/rollup API into a documented, versioned interface for agent context.
- Add portable context exports and ready-made connectors for assistants such as Claude and Codex, including an MCP interface.
- Let users select projects, time ranges and fields before sharing context with an agent.
- Preserve timestamps, source links and uncertainty when context is exported or summarized again.
- Evaluate retrieval usefulness and evidence fidelity in downstream agent tasks.

Structured summaries and hierarchy access already exist in the macOS development version. Packaged connectors, context exports and scoped sharing controls are planned; see [the current foundation](../integrations/README.md).
