# HGNetV2 · `hgnetv2-b2-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b2-cls`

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
| Latency (median) | **4.311 ms** (rounds: 4.311, 4.311, 4.307 ms, 50 inferences per round) |
| Equivalent rate | **231.96 FPS** |
| Probe latency | 4.310 ms |
| NPU memory | 19.0 MiB (weights 13.9 MiB, internal 5.0 MiB, I/O 0.1 MiB) |
| Stability | 1149 inferences in 5.00 s, 0 failures |
| Model UID | `0x5f49923b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/hgnetv2-b2-cls-a1000/`, compiled from [`conversion/configs/a1000/hgnetv2-b2-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/hgnetv2-b2-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b2-cls.ModelGraph.bin` | 216 | `6904a1548ac7b8a57f8e958215f8a362ba61ec85ce99e3a8e5d6e1888d1f058d` |
| `hgnetv2-b2-cls.ModelGraph.bin.txt` | 3,608 | `e90668ab97365f4c2bbdfa07f66ef597217892cbbed5a6dcfb9d254973fe6650` |
| `hgnetv2-b2-cls.meta` | 1,566 | `ee4040cba0f1fa79b6105d0b6109095bd25dbe9290c5e21a6abb33a06df25f86` |
| `hgnetv2-b2-cls.sdag.bin` | 26,624 | `4af67229f4af32109389fa853df0e37962ebe1f32adef8d1aa6bc79e25df7f5d` |
| `weights.bin` | 14,577,920 | `cefa38fc958f1d851440cab7f17b279829c993565b323b1a739b397255ae416e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 hgnetv2-b2-cls
sh tools/benchmark.sh hgnetv2-b2-cls --chip a1000
```
