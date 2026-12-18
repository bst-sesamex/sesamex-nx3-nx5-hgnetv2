# HGNetV2 · `hgnetv2-b5-cls-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b5-cls`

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
| Latency (median) | **10.966 ms** (rounds: 10.966, 10.959, 10.989 ms, 50 inferences per round) |
| Equivalent rate | **91.19 FPS** |
| Probe latency | 10.976 ms |
| NPU memory | 61.6 MiB (weights 45.1 MiB, internal 16.3 MiB, I/O 0.1 MiB) |
| Stability | 455 inferences in 5.01 s, 0 failures |
| Model UID | `0xd2fd389b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/hgnetv2-b5-cls-a1000/`, compiled from [`conversion/configs/a1000/hgnetv2-b5-cls-a1000/classify.yaml`](../../../conversion/configs/a1000/hgnetv2-b5-cls-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b5-cls.ModelGraph.bin` | 384 | `6168c7a3a26f285872027487bc7a3ba241202a83f3d098fb4bcc2f41e49a26d9` |
| `hgnetv2-b5-cls.ModelGraph.bin.txt` | 6,621 | `b918218c64075989b64f4ab52e30b9134c078e5d46365ebc9b00f03caec03fae` |
| `hgnetv2-b5-cls.meta` | 1,567 | `6bc344412054e4c6eeeac76847547b7153073ec19aee176e272b9fdaf12b8112` |
| `hgnetv2-b5-cls.sdag.bin` | 55,552 | `dfaac6d0fba9aee5b33eb8b0f7f08c0b28d5190126c4c5d76ba702dc15ae0b2d` |
| `weights.bin` | 47,338,688 | `d8ba6046a425c9be51e3be69d0ed1fa8398f6b00fd7ff37429e22d5d46fb210f` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 hgnetv2-b5-cls
sh tools/benchmark.sh hgnetv2-b5-cls --chip a1000
```
