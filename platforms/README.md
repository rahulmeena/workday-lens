# Model support: application and evaluation

Workday Lens combines desktop context with structured language-model analysis. The available inference provider depends on the platform version. “Open-weight” describes the local evaluation group without claiming that all model licenses have identical terms.

[Windows details](windows/README.md) · [macOS details](macos/README.md)

## Windows beta

The downloadable Windows beta uses the OpenAI API for real inference. Users supply their own key. The maintainer has installed and tested it on Windows. Local-model inference is planned for Windows.

## macOS development

The macOS development version supports OpenAI and a local provider running **Qwen3.5-4B, GGUF Q4_K_M**, through llama.cpp. Local Qwen handles activity windows, hierarchical summaries and day stories. Gantt ranking and composition use deterministic fallbacks in local mode, so provider behavior is not identical.

The development app has been used and verified by the maintainer. A public macOS installer is not yet available. Fresh-machine validation and a signed/notarized distribution remain release work.

## Evaluation coverage

The [evaluation archive](../docs/evaluation.md) covers 46 configurations spanning 25 local/open-weight and 4 closed-source candidate identities. Models were exercised through llama.cpp, MLX, MLX-VLM, Transformers and OpenAI. This research coverage is broader than the application's provider selection.

The [grouped comparison](../docs/evaluation-comparison.md) separates open-weight/local and closed-source candidates. It reports observed scores for a stated run, modality and rubric; it does not certify every candidate as deployable in Workday Lens. Reference agreement and source-grounded quality answer different questions, and their scores should not be merged. Judge models are also separate from candidate models.

## Planned support

The goal is a documented choice between cloud APIs and local inference across both platforms. Next work includes Windows local-model integration, broader provider/model selection, consistent feature behavior, fresh-machine setup, and matched evaluations before recommending defaults. These are [planned capabilities](../docs/roadmap.md#inference-and-model-choice).

With OpenAI selected, captured text and selected summaries leave the machine for inference. With local Qwen selected, inference is local after runtime/model downloads. [Privacy details](../docs/privacy.md).
