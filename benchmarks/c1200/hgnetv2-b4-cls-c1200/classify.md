# HGNetV2 · `hgnetv2-b4-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b4-cls`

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
| Latency (median) | **3.830 ms** (rounds: 3.830, 3.830, 3.834 ms, 50 inferences per round) |
| Equivalent rate | **261.08 FPS** |
| Probe latency | 3.865 ms |
| NPU memory | 32.6 MiB (weights 23.2 MiB, internal 9.2 MiB, I/O 0.1 MiB) |
| Stability | 1299 inferences in 5.00 s, 0 failures |
| Model UID | `0x68f2b2f9` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b4-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b4-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b4-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b4-cls.ModelGraph.bin` | 240 | `7fce4e2fc245618dfc9417e1ed9ebe1943f9c5bfe1d00ed6428491608d8b85a1` |
| `hgnetv2-b4-cls.ModelGraph.bin.txt` | 4,034 | `fd658e461e64d5987b4858c236ce79533fdd529ba2d7d93d7a23c46a445039d5` |
| `hgnetv2-b4-cls.meta` | 1,564 | `49e842b2c13b61f55f38e942f2b10f575275e0ed5787c1b3065cf1fe7a3c4410` |
| `hgnetv2-b4-cls.sdag.bin` | 30,976 | `aa15ef1be10568ccaecf32af02fbd0dbe945be37ceba5f1d9449398eb8cfc6ab` |
| `weights.bin` | 24,377,344 | `8dbb2ce0747b6eea2b7c118819e0cc7178f63a9ee017512cfc0fe2e14a67b12c` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b4-cls
sh tools/benchmark.sh hgnetv2-b4-cls --chip c1200
```
