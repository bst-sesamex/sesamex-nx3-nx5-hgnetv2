# HGNetV2 · `hgnetv2-b2-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b2-cls`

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
| Latency (median) | **2.440 ms** (rounds: 2.445, 2.430, 2.440 ms, 50 inferences per round) |
| Equivalent rate | **409.86 FPS** |
| Probe latency | 2.442 ms |
| NPU memory | 19.3 MiB (weights 13.9 MiB, internal 5.2 MiB, I/O 0.1 MiB) |
| Stability | 2035 inferences in 5.00 s, 0 failures |
| Model UID | `0x4a9f0de5` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b2-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b2-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b2-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b2-cls.ModelGraph.bin` | 216 | `6904a1548ac7b8a57f8e958215f8a362ba61ec85ce99e3a8e5d6e1888d1f058d` |
| `hgnetv2-b2-cls.ModelGraph.bin.txt` | 3,608 | `e90668ab97365f4c2bbdfa07f66ef597217892cbbed5a6dcfb9d254973fe6650` |
| `hgnetv2-b2-cls.meta` | 1,563 | `4a88e0f06d7ca6dce964ca36b8994c942de19696f54c4778a28977c29ec8e9c5` |
| `hgnetv2-b2-cls.sdag.bin` | 23,552 | `c7f8f4cd6dd792a3acf5a339824ca98d8289c4b334a2993972ddf4068a6bc4d8` |
| `weights.bin` | 14,578,112 | `b40612ef8f81b0a2327cee0bae07e44672e8a2935dfb5e0e67e71a12020a570e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b2-cls
sh tools/benchmark.sh hgnetv2-b2-cls --chip c1200
```
