# HGNetV2 · `hgnetv2-b5-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b5-cls`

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
| Latency (median) | **6.710 ms** (rounds: 6.716, 6.694, 6.710 ms, 50 inferences per round) |
| Equivalent rate | **149.04 FPS** |
| Probe latency | 6.723 ms |
| NPU memory | 61.8 MiB (weights 45.1 MiB, internal 16.5 MiB, I/O 0.1 MiB) |
| Stability | 743 inferences in 5.00 s, 0 failures |
| Model UID | `0xeb9d2768` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b5-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b5-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b5-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b5-cls.ModelGraph.bin` | 384 | `6168c7a3a26f285872027487bc7a3ba241202a83f3d098fb4bcc2f41e49a26d9` |
| `hgnetv2-b5-cls.ModelGraph.bin.txt` | 6,621 | `b918218c64075989b64f4ab52e30b9134c078e5d46365ebc9b00f03caec03fae` |
| `hgnetv2-b5-cls.meta` | 1,565 | `c56459f37450d98b81ea72b384707084e28fe9193e696129d4d33b95addc9807` |
| `hgnetv2-b5-cls.sdag.bin` | 52,480 | `69e5c4576261ead84df6b633719b301c3c20c18cb27536c2ba281c8486e19065` |
| `weights.bin` | 47,338,880 | `5da91d4a57a334b4e4262b8fbebd671925c72cf61ffd0de9d363dc25a5c58dd0` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b5-cls
sh tools/benchmark.sh hgnetv2-b5-cls --chip c1200
```
