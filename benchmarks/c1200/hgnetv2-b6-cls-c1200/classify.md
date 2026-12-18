# HGNetV2 · `hgnetv2-b6-cls-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `hgnetv2-b6-cls`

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
| Latency (median) | **13.252 ms** (rounds: 13.256, 13.252, 13.251 ms, 50 inferences per round) |
| Equivalent rate | **75.46 FPS** |
| Probe latency | 13.227 ms |
| NPU memory | 120.6 MiB (weights 84.4 MiB, internal 36.0 MiB, I/O 0.1 MiB) |
| Stability | 377 inferences in 5.01 s, 0 failures |
| Model UID | `0xd6dc0265` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input` | 1x3x224x224 | INT8 | DEFAULT | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/hgnetv2-b6-cls-c1200/`, compiled from [`conversion/configs/c1200/hgnetv2-b6-cls-c1200/classify.yaml`](../../../conversion/configs/c1200/hgnetv2-b6-cls-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `hgnetv2-b6-cls.ModelGraph.bin` | 544 | `c633e390dc360372c411e7343a792a39ffb16d591e3da5a87495ce04b256460d` |
| `hgnetv2-b6-cls.ModelGraph.bin.txt` | 9,493 | `d485d271a0559afba74862e577a564e4bbc7d7ce7d428265b8f4c16110a99ff6` |
| `hgnetv2-b6-cls.meta` | 1,566 | `a04eba8b723d52e89ef4c4bf14c6d8ec25f0c38457ff288b5ac9a6a881bba5be` |
| `hgnetv2-b6-cls.sdag.bin` | 77,568 | `ffc2b038aaea598bed9ac78e3683565c806a94fc222895e1ba00d5753778b96c` |
| `weights.bin` | 88,479,936 | `ebe4b2f4cb3b2b97199db925af2f24b934ff37465479c1c504b276be7eabbd7e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 hgnetv2-b6-cls
sh tools/benchmark.sh hgnetv2-b6-cls --chip c1200
```
