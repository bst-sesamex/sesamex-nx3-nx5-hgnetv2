# HGNetV2 · `hgnetv2-b0-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b0-cls`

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
| Latency (median) | **1.593 ms** (rounds: 1.592, 1.593, 1.600 ms, 50 inferences per round) |
| Equivalent rate | **627.68 FPS** |
| Probe latency | 1.584 ms |
| NPU memory | 11.1 MiB (weights 8.1 MiB, internal 2.8 MiB, I/O 0.1 MiB) |
| Stability | 3107 inferences in 5.00 s, 0 failures |
| Model UID | `0x579cf1ff` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b0-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b0-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b0-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b0-cls.ModelGraph.bin` | 184 | `1a16d7b857afc9352c71a3c9c32fd202cd08c18d471e3bc15e2c6189db5a34fa` |
| `hgnetv2-b0-cls.ModelGraph.bin.txt` | 3,032 | `8024328baec275b4ecc220c0e4ef7f5714e72d62927ac555dd08c77957bb0116` |
| `hgnetv2-b0-cls.meta` | 1,562 | `22fce9df47193938ce8371036bce08b0cdb2926f1c98f433f15ed905e719c5f6` |
| `hgnetv2-b0-cls.sdag.bin` | 17,920 | `b6e980c6eaab6785e6ef442431799457d53e492c1d2d75754539fcd4081974e3` |
| `weights.bin` | 8,536,448 | `3065dec6294df16ab7afed5225201dd5d98be587939779a0d6e26637ec87d6c2` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b0-cls
sh tools/benchmark.sh hgnetv2-b0-cls --chip c1200
```
