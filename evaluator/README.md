English | [简体中文](./README_cn.md)

# HGNetV2 Evaluation

This document describes how the benchmark and accuracy figures in this repository are measured.

## Requirements

- Board: NX-3000-D008-M or NX-5000-D016-M with libbsnnrt `0.13.0` and PyBSNN.
- Model packages under `model/<chip>/` verified by `sh tools/verify.sh --chip <chip>`.

## NPU inference benchmark

2026-12-18 · libbsnnrt 0.13.0 · firmware master-v8.0.0 · automatic engine selection.

| Board | System | Kernel | bstnpu driver |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds.

An independent two-call probe sets N to 50 below 15 ms, 20 from 15 to under 80 ms, 8 from 80 to under 300 ms, or 3 at 300 ms and above. Single-package rates use unrounded latency. Split estimates add the reported millisecond values. A separate stability test runs for at least five seconds and counts calls by completion status. Numbered links lead to the reports. Timing does not verify accuracy.

| Model | Packages | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `hgnetv2-b0-cls` | 1 | 3.140 / 318.43 ([1](../benchmarks/a1000/hgnetv2-b0-cls-a1000/classify.md)) | 1.593 / 627.68 ([1](../benchmarks/c1200/hgnetv2-b0-cls-c1200/classify.md)) |
| `hgnetv2-b1-cls` | 1 | 3.184 / 314.02 ([1](../benchmarks/a1000/hgnetv2-b1-cls-a1000/classify.md)) | 1.733 / 577.15 ([1](../benchmarks/c1200/hgnetv2-b1-cls-c1200/classify.md)) |
| `hgnetv2-b2-cls` | 1 | 4.311 / 231.96 ([1](../benchmarks/a1000/hgnetv2-b2-cls-a1000/classify.md)) | 2.440 / 409.86 ([1](../benchmarks/c1200/hgnetv2-b2-cls-c1200/classify.md)) |
| `hgnetv2-b3-cls` | 1 | 5.313 / 188.23 ([1](../benchmarks/a1000/hgnetv2-b3-cls-a1000/classify.md)) | 3.024 / 330.68 ([1](../benchmarks/c1200/hgnetv2-b3-cls-c1200/classify.md)) |
| `hgnetv2-b4-cls` | 1 | 6.290 / 158.99 ([1](../benchmarks/a1000/hgnetv2-b4-cls-a1000/classify.md)) | 3.830 / 261.08 ([1](../benchmarks/c1200/hgnetv2-b4-cls-c1200/classify.md)) |
| `hgnetv2-b5-cls` | 1 | 10.966 / 91.19 ([1](../benchmarks/a1000/hgnetv2-b5-cls-a1000/classify.md)) | 6.710 / 149.04 ([1](../benchmarks/c1200/hgnetv2-b5-cls-c1200/classify.md)) |
| `hgnetv2-b6-cls` | 1 | 20.200 / 49.50 ([1](../benchmarks/a1000/hgnetv2-b6-cls-a1000/classify.md)) | 13.252 / 75.46 ([1](../benchmarks/c1200/hgnetv2-b6-cls-c1200/classify.md)) |

### Reproduce on the board

Install g++ with C++17 support and the libbsnnrt and libbsrpc development files on the board. Start Bash at the repository root and select the target platform.

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" hgnetv2-b0-cls
sh tools/benchmark.sh hgnetv2-b0-cls --chip "$CHIP"
```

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

This repository does not include a batch accuracy script. The table records prior results. The benchmark measures performance only.
