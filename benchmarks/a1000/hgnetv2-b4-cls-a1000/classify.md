# HGNetV2 · `hgnetv2-b4-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b4-cls`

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
| Latency (median) | **6.290 ms** (rounds: 6.286, 6.305, 6.290 ms, 50 inferences per round) |
| Equivalent rate | **158.99 FPS** |
| Probe latency | 6.286 ms |
| NPU memory | 31.9 MiB (weights 23.2 MiB, internal 8.6 MiB, I/O 0.1 MiB) |
| Stability | 790 inferences in 5.00 s, 0 failures |
| Model UID | `0x41e4b11d` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/hgnetv2-b4-cls-a1000/`, compiled from [`conversion/configs/a1000/hgnetv2-b4-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/hgnetv2-b4-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b4-cls.ModelGraph.bin` | 240 | `7fce4e2fc245618dfc9417e1ed9ebe1943f9c5bfe1d00ed6428491608d8b85a1` |
| `hgnetv2-b4-cls.ModelGraph.bin.txt` | 4,034 | `fd658e461e64d5987b4858c236ce79533fdd529ba2d7d93d7a23c46a445039d5` |
| `hgnetv2-b4-cls.meta` | 1,566 | `5204b87ddb6e8e1750216cde081224ae66be9dbee2547994a09c0060c85c523d` |
| `hgnetv2-b4-cls.sdag.bin` | 34,048 | `96401198acc6b2ec51362c707899332f8a819e77c684ccb818ec1f859088865c` |
| `weights.bin` | 24,377,152 | `bb816d4f8845f84770d8bc775be2576319adc50ff27a21dc8cd960801c0569f4` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 hgnetv2-b4-cls
sh tools/benchmark.sh hgnetv2-b4-cls --chip a1000
```
