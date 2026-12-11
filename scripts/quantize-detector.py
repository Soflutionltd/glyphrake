#!/usr/bin/env python3
"""Write the int8 copy of the ocria-nano text-line detector that the engine prefers when present.

usage: quantize-detector.py <det.onnx> <det.int8.onnx> <page image> [...]
needs: pip install onnxruntime onnx pillow numpy sympy

The page images only calibrate activation ranges: a dozen scans like the ones to read is enough, and
nothing of them ends up in the model beyond those ranges. Weights use 7 bits (`reduce_range`): with
8, ONNX Runtime's uint8 x int8 products saturate on x86-64 CPUs without VNNI and the boxes change
from one CPU to the next. The last three convolutions stay in float, they set the box edges.
"""
import os
import sys
import tempfile

import numpy as np
import onnx
from onnxruntime.quantization import CalibrationDataReader, CalibrationMethod, QuantFormat, QuantType, quantize_static
from onnxruntime.quantization.shape_inference import quant_pre_process
from PIL import Image

LONG_SIDE = 1600
FLOAT_TAIL = 3


def page_input(path: str) -> np.ndarray:
    """The detector's input for a page, as `Detector::detect_at` builds it."""
    page = Image.open(path).convert("RGB")
    scale = min(1.0, LONG_SIDE / max(page.size))
    width, height = (max(32, round(side * scale / 32) * 32) for side in page.size)
    pixels = np.asarray(page.resize((width, height), Image.BOX), np.float32)
    return (pixels / 127.5 - 1).transpose(2, 0, 1)[None]


class Pages(CalibrationDataReader):
    def __init__(self, paths: list[str]):
        self.paths = iter(paths)

    def get_next(self):
        path = next(self.paths, None)
        return None if path is None else {"x": page_input(path)}


def main() -> None:
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    source, target, *pages = sys.argv[1:]
    with tempfile.TemporaryDirectory() as work:
        prepared = os.path.join(work, "det.onnx")
        quant_pre_process(source, prepared, skip_symbolic_shape=True)
        convs = [node.name for node in onnx.load(prepared).graph.node if node.op_type == "Conv"]
        quantize_static(
            prepared,
            target,
            Pages(pages),
            quant_format=QuantFormat.QDQ,
            per_channel=True,
            reduce_range=True,
            activation_type=QuantType.QUInt8,
            weight_type=QuantType.QInt8,
            op_types_to_quantize=["Conv", "Add", "Concat", "Resize"],
            nodes_to_exclude=convs[-FLOAT_TAIL:],
            calibrate_method=CalibrationMethod.MinMax,
        )
    print(f"{target}: {os.path.getsize(target)} bytes (from {os.path.getsize(source)})")


if __name__ == "__main__":
    main()
