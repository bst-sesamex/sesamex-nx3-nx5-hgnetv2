English | [简体中文](./README_cn.md)

# HGNetV2

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

PaddleClas / timm HGNetV2 image classification backbone family (`B0` through `B6`, ImageNet-1k 1000 classes). Models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Image classification
- **Paper / Reference**: https://github.com/PaddlePaddle/PaddleClas
- **Upstream**: [huggingface/pytorch-image-models (timm)](https://github.com/huggingface/pytorch-image-models)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0

Training code is not part of this repository.

### Deployment notes

- Input: 224x224 RGB image (resize short side to 256, center crop 224, ImageNet mean/std) quantized to WHD INT8 per `.meta`.
- Output: 1000-class logits; softmax and Top-K run on CPU.

## Supported models

| Model | Task | Input | Parts | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `hgnetv2-b0-cls` | Image classification | 1x3x224x224 | 1 | [318.43](benchmarks/a1000/hgnetv2-b0-cls-a1000/classify.md) | [627.68](benchmarks/c1200/hgnetv2-b0-cls-c1200/classify.md) |
| `hgnetv2-b1-cls` | Image classification | 1x3x224x224 | 1 | [314.02](benchmarks/a1000/hgnetv2-b1-cls-a1000/classify.md) | [577.15](benchmarks/c1200/hgnetv2-b1-cls-c1200/classify.md) |
| `hgnetv2-b2-cls` | Image classification | 1x3x224x224 | 1 | [231.96](benchmarks/a1000/hgnetv2-b2-cls-a1000/classify.md) | [409.86](benchmarks/c1200/hgnetv2-b2-cls-c1200/classify.md) |
| `hgnetv2-b3-cls` | Image classification | 1x3x224x224 | 1 | [188.23](benchmarks/a1000/hgnetv2-b3-cls-a1000/classify.md) | [330.68](benchmarks/c1200/hgnetv2-b3-cls-c1200/classify.md) |
| `hgnetv2-b4-cls` | Image classification | 1x3x224x224 | 1 | [158.99](benchmarks/a1000/hgnetv2-b4-cls-a1000/classify.md) | [261.08](benchmarks/c1200/hgnetv2-b4-cls-c1200/classify.md) |
| `hgnetv2-b5-cls` | Image classification | 1x3x224x224 | 1 | [91.19](benchmarks/a1000/hgnetv2-b5-cls-a1000/classify.md) | [149.04](benchmarks/c1200/hgnetv2-b5-cls-c1200/classify.md) |
| `hgnetv2-b6-cls` | Image classification | 1x3x224x224 | 1 | [49.50](benchmarks/a1000/hgnetv2-b6-cls-a1000/classify.md) | [75.46](benchmarks/c1200/hgnetv2-b6-cls-c1200/classify.md) |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. [Method](./evaluator/README.md)

## Accuracy

| Model | Dataset | Metric | FP32 (ONNX Runtime) | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `hgnetv2-b0-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 82.80 / 96.61 | - | 82.45 / 95.82 |
| `hgnetv2-b1-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 84.31 / 97.53 | - | 83.77 / 97.32 |
| `hgnetv2-b2-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 86.45 / 98.19 | - | 84.59 / 98.01 |
| `hgnetv2-b3-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 87.18 / 98.62 | - | 85.12 / 98.24 |
| `hgnetv2-b4-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 88.23 / 98.98 | - | 87.92 / 99.03 |
| `hgnetv2-b5-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 89.86 / 99.13 | - | 89.32 / 99.06 |
| `hgnetv2-b6-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 90.88 / 99.54 | - | 90.45 / 99.52 |

For the evaluation method, see [evaluator/README.md](./evaluator/README.md).

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `hgnetv2-b0-cls` | `hgnetv2-b0-cls-a1000` | 8.2 MiB | [1](conversion/configs/a1000/hgnetv2-b0-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b0-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b0-cls` | `hgnetv2-b0-cls-c1200` | 8.2 MiB | [1](conversion/configs/c1200/hgnetv2-b0-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b0-cls-c1200/classify.md) |
| NX-3000-D008-M | `hgnetv2-b1-cls` | `hgnetv2-b1-cls-a1000` | 8.6 MiB | [1](conversion/configs/a1000/hgnetv2-b1-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b1-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b1-cls` | `hgnetv2-b1-cls-c1200` | 8.6 MiB | [1](conversion/configs/c1200/hgnetv2-b1-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b1-cls-c1200/classify.md) |
| NX-3000-D008-M | `hgnetv2-b2-cls` | `hgnetv2-b2-cls-a1000` | 13.9 MiB | [1](conversion/configs/a1000/hgnetv2-b2-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b2-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b2-cls` | `hgnetv2-b2-cls-c1200` | 13.9 MiB | [1](conversion/configs/c1200/hgnetv2-b2-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b2-cls-c1200/classify.md) |
| NX-3000-D008-M | `hgnetv2-b3-cls` | `hgnetv2-b3-cls-a1000` | 19.1 MiB | [1](conversion/configs/a1000/hgnetv2-b3-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b3-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b3-cls` | `hgnetv2-b3-cls-c1200` | 19.1 MiB | [1](conversion/configs/c1200/hgnetv2-b3-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b3-cls-c1200/classify.md) |
| NX-3000-D008-M | `hgnetv2-b4-cls` | `hgnetv2-b4-cls-a1000` | 23.3 MiB | [1](conversion/configs/a1000/hgnetv2-b4-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b4-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b4-cls` | `hgnetv2-b4-cls-c1200` | 23.3 MiB | [1](conversion/configs/c1200/hgnetv2-b4-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b4-cls-c1200/classify.md) |
| NX-3000-D008-M | `hgnetv2-b5-cls` | `hgnetv2-b5-cls-a1000` | 45.2 MiB | [1](conversion/configs/a1000/hgnetv2-b5-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b5-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b5-cls` | `hgnetv2-b5-cls-c1200` | 45.2 MiB | [1](conversion/configs/c1200/hgnetv2-b5-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b5-cls-c1200/classify.md) |
| NX-3000-D008-M | `hgnetv2-b6-cls` | `hgnetv2-b6-cls-a1000` | 84.5 MiB | [1](conversion/configs/a1000/hgnetv2-b6-cls-a1000/classify.yaml) | [1](benchmarks/a1000/hgnetv2-b6-cls-a1000/classify.md) |
| NX-5000-D016-M | `hgnetv2-b6-cls` | `hgnetv2-b6-cls-c1200` | 84.5 MiB | [1](conversion/configs/c1200/hgnetv2-b6-cls-c1200/classify.yaml) | [1](benchmarks/c1200/hgnetv2-b6-cls-c1200/classify.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export assets and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp*,python}/          # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
└── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

Start at the repository root on the board. The C++ demo requires CMake, a C++17 compiler and development files for OpenCV, libbsnnrt and libbsrpc. The build directory uses the chip suffix expected by the launcher. Use `CHIP=a1000` on NX-3000-D008-M or `CHIP=c1200` on NX-5000-D016-M.

```bash
# On the board, from the repository root (use --chip a1000 on NX-3000-D008-M where supported)
CHIP=c1200
python3 tools/zoo.py list
sh tools/verify.sh --chip "$CHIP" hgnetv2-b0-cls
sh tools/run.sh hgnetv2-b0-cls --chip "$CHIP"
sh tools/benchmark.sh hgnetv2-b0-cls --chip "$CHIP"

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
cmake -S runtime/cpp -B "runtime/cpp/build-$CHIP" -DCMAKE_BUILD_TYPE=Release
cmake --build "runtime/cpp/build-$CHIP" -j2
(cd runtime/cpp && bash run_demo.sh "$CHIP")
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [PaddlePaddle/PaddleClas via timm](https://github.com/huggingface/pytorch-image-models) | Apache-2.0 |
| Training data | [ImageNet-1k (non-commercial research use)](https://image-net.org/download) | Non-commercial research |
