# HGNetV2 · `hgnetv2-b1-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b1-cls`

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
| Latency (median) | **1.733 ms** (rounds: 1.733, 1.731, 1.733 ms, 50 inferences per round) |
| Equivalent rate | **577.15 FPS** |
| Probe latency | 1.732 ms |
| NPU memory | 12.4 MiB (weights 8.6 MiB, internal 3.6 MiB, I/O 0.1 MiB) |
| Stability | 2854 inferences in 5.00 s, 0 failures |
| Model UID | `0x023ac77d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b1-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b1-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b1-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b1-cls.ModelGraph.bin` | 184 | `1a16d7b857afc9352c71a3c9c32fd202cd08c18d471e3bc15e2c6189db5a34fa` |
| `hgnetv2-b1-cls.ModelGraph.bin.txt` | 3,032 | `8024328baec275b4ecc220c0e4ef7f5714e72d62927ac555dd08c77957bb0116` |
| `hgnetv2-b1-cls.meta` | 1,560 | `180dd8ceefc914524c140be24e627787f853a81c0bc91572afa4dce260e62b26` |
| `hgnetv2-b1-cls.sdag.bin` | 17,920 | `6a0f53fbb0970c32735967747a9e6baea622b06cda934384d4d3edf1a4b21587` |
| `weights.bin` | 9,040,320 | `e47de71b49a5b664520c53d62773cdac2f42644957a5bc143d0dfc379df7a472` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b1-cls
sh tools/benchmark.sh hgnetv2-b1-cls --chip c1200
```
