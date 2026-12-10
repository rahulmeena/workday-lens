# Windows

The Windows beta is available through [navya.ai](https://navya.ai/download) and has been installed and tested by the maintainer on a Windows machine.

## Capture and analysis

Windows uses a modified NVDA Speech Logger add-on with a Python relay/uploader. The backend groups desktop observations into activity windows and uses the OpenAI API to produce structured summaries. Users supply their own API key.

```mermaid
flowchart LR
    A[NVDA accessibility events] --> B[Python relay]
    B --> C[Local backend and storage]
    C --> D[OpenAI analysis]
    D --> E[Activity timeline]
```

## Distribution status

| Area | Status |
| --- | --- |
| Windows beta | Downloadable; maintainer-tested |
| ARM64 | Separate packaging work; native validation remains release work |
| Local-model inference | Planned for Windows |
| Hierarchical timeline and local Qwen parity | Newer macOS features are not all present in the Windows beta |

The Windows packaging stack includes a launcher, PyInstaller and Inno Setup. Installer provenance and repeatable fresh-machine checks are part of the [release roadmap](../../docs/roadmap.md#release-foundations).

## Data handling

The desktop app stores activity locally. OpenAI inference transmits selected captured text and context to OpenAI. Local storage therefore does not make the Windows beta an offline inference workflow. Windows API-key storage uses DPAPI.

[Privacy and limitations](../../docs/privacy.md) · [Model support](../README.md) · [Architecture](../../architecture/README.md)
