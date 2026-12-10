# macOS

The macOS development app has been used and verified by the maintainer. A public installer is planned; fresh-machine validation and signed/notarized distribution remain release work.

## Capture pipeline

A Swift menu-bar helper uses Accessibility notifications and conservative polling to collect application/window context and changed accessibility text. It buffers events locally during short backend outages. Capture can be paused from the menu bar; screenshots are disabled by default.

```mermaid
flowchart LR
    A[Swift accessibility helper] --> B[Local retry buffer]
    B --> C[FastAPI ingest]
    C --> D[Activity windows]
    D --> E[OpenAI or local Qwen]
    E --> F[Hierarchical summaries and timeline]
```

## Analysis and observability

- Structured activity windows roll up through 5-minute, 15-minute, hourly, 4-hour, daily and weekly summaries.
- Local Qwen3.5-4B Q4_K_M runs through llama.cpp for activity windows, rollups and day stories.
- The OpenAI provider is also available; the provider paths do not yet have identical feature behavior.
- Local Gantt ranking/composition use deterministic fallbacks.
- The resource monitor reports process usage, queue backlog and Qwen throughput.

## Release priorities

Package runtime/model setup, validate installation on a fresh machine, sign/notarize distribution, and migrate API-key storage to Keychain. The local API currently has no user authentication and must remain on loopback.

[Release roadmap](../../docs/roadmap.md) · [Model support](../README.md) · [Privacy](../../docs/privacy.md) · [Agent memory](../../integrations/README.md)
