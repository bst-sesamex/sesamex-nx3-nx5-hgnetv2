# HGNetV2 · `hgnetv2-b1-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b1-cls`

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **3.184 ms** (rounds: 3.184, 3.182, 3.185 ms, 50 inferences per round) |
| Equivalent rate | **314.02 FPS** |
| Probe latency | 3.189 ms |
| NPU memory | 12.1 MiB (weights 8.6 MiB, internal 3.3 MiB, I/O 0.1 MiB) |
| Stability | 1550 inferences in 5.00 s, 0 failures |
| Model UID | `0x8479c181` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/hgnetv2-b1-cls-a1000/`, compiled from [`conversion/configs/a1000/hgnetv2-b1-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/hgnetv2-b1-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b1-cls.ModelGraph.bin` | 184 | `1a16d7b857afc9352c71a3c9c32fd202cd08c18d471e3bc15e2c6189db5a34fa` |
| `hgnetv2-b1-cls.ModelGraph.bin.txt` | 3,032 | `8024328baec275b4ecc220c0e4ef7f5714e72d62927ac555dd08c77957bb0116` |
| `hgnetv2-b1-cls.meta` | 1,565 | `6c5ca66e00e24658b7fe88893d8357eeecae17c87614ed7c798da8687f10f120` |
| `hgnetv2-b1-cls.sdag.bin` | 20,992 | `4cbe0aa35159b361b6310ae88390e4925b4df5023b7c6fc6365e305f83dce042` |
| `weights.bin` | 9,040,128 | `6bdb514b56e6cda1e0f8945a158932b2a763c060628f033e1ca72db72a182424` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 hgnetv2-b1-cls
sh tools/benchmark.sh hgnetv2-b1-cls --chip a1000
```
