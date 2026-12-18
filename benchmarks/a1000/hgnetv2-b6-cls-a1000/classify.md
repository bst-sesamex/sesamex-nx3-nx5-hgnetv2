# HGNetV2 · `hgnetv2-b6-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b6-cls`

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
| Latency (median) | **20.200 ms** (rounds: 20.208, 20.200, 20.199 ms, 20 inferences per round) |
| Equivalent rate | **49.50 FPS** |
| Probe latency | 20.205 ms |
| NPU memory | 118.3 MiB (weights 84.4 MiB, internal 33.7 MiB, I/O 0.1 MiB) |
| Stability | 247 inferences in 5.00 s, 0 failures |
| Model UID | `0xf4a283c5` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/hgnetv2-b6-cls-a1000/`, compiled from [`conversion/configs/a1000/hgnetv2-b6-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/hgnetv2-b6-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b6-cls.ModelGraph.bin` | 544 | `c633e390dc360372c411e7343a792a39ffb16d591e3da5a87495ce04b256460d` |
| `hgnetv2-b6-cls.ModelGraph.bin.txt` | 9,493 | `d485d271a0559afba74862e577a564e4bbc7d7ce7d428265b8f4c16110a99ff6` |
| `hgnetv2-b6-cls.meta` | 1,568 | `1ef60ed07aba4fd829aa14a7732bf9fddd308ca630e1fbcca8c9ad7ca6fdeccb` |
| `hgnetv2-b6-cls.sdag.bin` | 81,664 | `42bee25c8d2d3072f13ed68d981520fae32ac8525078c33acca211406315a7f1` |
| `weights.bin` | 88,479,744 | `2f15db1d52ad50c572d8fc0e2cf3d025f4452407bd7a464ad7257cdc05550467` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 hgnetv2-b6-cls
sh tools/benchmark.sh hgnetv2-b6-cls --chip a1000
```
