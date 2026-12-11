# Glyphrake

Local document parsing for PDFs, scans and images: **LiteParse** bundled with the **OCRia-nano** model weights, so OCR works offline with nothing else to download.

Maintained by [Soflution Ltd](https://github.com/Soflutionltd).

## What is in this repository

| Part | Origin | License |
|---|---|---|
| Everything except `models/` | [run-llama/liteparse](https://github.com/run-llama/liteparse), commit `cb4ae52` | Apache 2.0 ([LICENSE](LICENSE)) |
| `models/ocria-nano/` | [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano) v1.5.0, unmodified | OCRia-nano Model License, **not open source** ([models/ocria-nano/LICENSE](models/ocria-nano/LICENSE), [NOTICE](models/ocria-nano/NOTICE.md)) |

Read [models/ocria-nano/NOTICE.md](models/ocria-nano/NOTICE.md) before any commercial use of the weights: free use stops at USD 2M of annual revenue or of total funding, and competing parsing services always need a commercial license from LlamaIndex.

## Use the bundled models

LiteParse looks for the models in `$LITEPARSE_MODEL_DIR/ocria-nano`. Point it at this repository:

```bash
export LITEPARSE_MODEL_DIR="$(pwd)/models"
```

OCRia-nano also needs ONNX Runtime (MIT license), which is not bundled. Either set `ORT_DYLIB_PATH` to an existing `libonnxruntime` library, or let LiteParse fetch only the runtime with `lit models pull ocria-nano` (it also re-checks the model files against their pinned sha256).

Then parse a document:

```bash
lit parse document.pdf --format markdown
```

The original LiteParse documentation is in [README.liteparse.md](README.liteparse.md).
