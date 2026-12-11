# Glyphrake

Local document parsing for PDFs, scans and images: **LiteParse** bundled with the **OCRia-nano** model weights, and ONNX Runtime, so OCR works offline with nothing else to download.

Maintained by [Soflution Ltd](https://github.com/Soflutionltd).

## What is in this repository

| Part | Origin | License |
|---|---|---|
| Everything except `models/` | [run-llama/liteparse](https://github.com/run-llama/liteparse), commit `cb4ae52` | Apache 2.0 ([LICENSE](LICENSE)) |
| `models/runtimes/` | [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime) v1.31.1 release libraries, unmodified | MIT ([models/runtimes/LICENSE](models/runtimes/LICENSE), [ThirdPartyNotices](models/runtimes/ThirdPartyNotices.txt)) |
| `models/ocria-nano/` | [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano) v1.5.0, unmodified | OCRia-nano Model License, **not open source** ([models/ocria-nano/LICENSE](models/ocria-nano/LICENSE), [NOTICE](models/ocria-nano/NOTICE.md)) |

Read [models/ocria-nano/NOTICE.md](models/ocria-nano/NOTICE.md) before any commercial use of the weights: free use stops at USD 2M of annual revenue or of total funding, and competing parsing services always need a commercial license from LlamaIndex.

## Use the bundled models

LiteParse looks for the models in `$LITEPARSE_MODEL_DIR/ocria-nano`. Point it at this repository:

```bash
export LITEPARSE_MODEL_DIR="$(pwd)/models"
```

ONNX Runtime 1.31.1 (MIT license, [models/runtimes/LICENSE](models/runtimes/LICENSE)) is bundled too, in `models/runtimes/<platform>/` for macOS arm64, Linux x64 and arm64, and Windows x64 and arm64. Each library comes from Microsoft's official release, checked against the sha256 that LiteParse pins (`scripts/fetch-onnxruntime.sh` rebuilds the folder).

- **macOS Apple Silicon:** nothing to do, `models/ocria-nano/runtime/` already points to the right library.
- **Other platforms:** set `ORT_DYLIB_PATH` to the library for your platform, for example:

```bash
export ORT_DYLIB_PATH="$(pwd)/models/runtimes/linux-x64/libonnxruntime.so"
```

Then parse a document:

```bash
lit parse document.pdf --format markdown
```

## Changes from LiteParse

- Text lines are read 4 at a time instead of 32: on one core, about 30% less CPU time per dense scanned page on Apple silicon and about 10% on an AMD EPYC server, same accuracy (`crates/liteparse/src/ocr/ocria/rec.rs`).
- `scripts/quantize-detector.py` makes an int8 copy of the line detector, used when `det.int8.onnx` is in the model directory. It is faster again on Apple silicon, makes no clear difference on x86 servers, and misreads slightly more long references, so it is off by default.

The original LiteParse documentation is in [README.liteparse.md](README.liteparse.md).
