# HGNetV2 · `hgnetv2-b3-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b3-cls`

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **3.024 ms** (rounds: 3.020, 3.030, 3.024 ms, 50 inferences per round) |
| Equivalent rate | **330.68 FPS** |
| Probe latency | 3.084 ms |
| NPU memory | 25.7 MiB (weights 19.1 MiB, internal 6.4 MiB, I/O 0.1 MiB) |
| Stability | 1640 inferences in 5.00 s, 0 failures |
| Model UID | `0xf8c2be3e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b3-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b3-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b3-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b3-cls.ModelGraph.bin` | 240 | `7fce4e2fc245618dfc9417e1ed9ebe1943f9c5bfe1d00ed6428491608d8b85a1` |
| `hgnetv2-b3-cls.ModelGraph.bin.txt` | 4,034 | `fd658e461e64d5987b4858c236ce79533fdd529ba2d7d93d7a23c46a445039d5` |
| `hgnetv2-b3-cls.meta` | 1,564 | `9c7bd6fa32ae740186f584e2292ee5426d82fe6bcd759c254894fdbdf3effc01` |
| `hgnetv2-b3-cls.sdag.bin` | 27,392 | `dab619a7c7eb05acd378f7377f3e8eb1233a844fd8659162ec44ca0f57b9b137` |
| `weights.bin` | 19,993,408 | `495b531ce181d964fc388ff35c3818fbd098438b786df487bf821321b4781a69` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b3-cls
sh tools/benchmark.sh hgnetv2-b3-cls --chip c1200
```
