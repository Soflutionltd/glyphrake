# OCRia-nano model weights: notice

The files in this folder are the OCRia-nano 1.5.0 model weights published by LlamaIndex, Inc.:

- Original model: https://huggingface.co/llamaindex/OCRia-nano (revision `v1.5.0`)
- Copied without modification. Every file matches the size and sha256 pinned in
  `crates/liteparse/src/ocr/ocria/package.rs`.

## License

These weights are **not open source**. They are licensed under the **OCRia-nano Model License**
(based on Open RAIL-M), included in this folder as [`LICENSE`](LICENSE). By using or redistributing
them you accept that license, including its use-based restrictions and Attachment A:

- free use is limited to research, personal use, and organizations under USD 2M in annual gross
  revenue **and** under USD 2M in total funding;
- a commercial license from LlamaIndex is required above those thresholds;
- use as part of a document parsing, OCR or extraction service that competes with LlamaParse or
  LlamaCloud is not allowed without a commercial license, whatever your size.

If you redistribute these files, you must give recipients a copy of the `LICENSE`, keep all
copyright and attribution notices, and link to the original model above.

The Apache 2.0 license of the rest of this repository does **not** apply to this folder.
