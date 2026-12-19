[English](./README.md) | 简体中文

# HGNetV2 评测说明

本文说明本仓库性能与精度数据的测试方法。

## 准备

- 板卡：NX-3000-D008-M 或 NX-5000-D016-M，已安装 libbsnnrt `0.13.0` 与 PyBSNN。
- `model/<芯片>/` 下的模型包已通过 `sh tools/verify.sh --chip <芯片>` 校验。

## NPU 推理基准

2026-12-18 · libbsnnrt 0.13.0 · 固件 master-v8.0.0 · 自动选核。

| 板卡 | 系统 | 内核 | bstnpu 驱动 |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。

先独立探测两次调用的平均时延。低于 15 ms、15 至不足 80 ms、80 至不足 300 ms、300 ms 及以上分别使用 50、20、8、3 次。单包折算速率由工具使用未舍入时延计算。多包使用各段报告中的毫秒值相加。稳定性测试另行连续运行至少 5 秒，按执行状态统计调用次数。数字链接指向逐包报告。本次测试不验证精度。

| 模型 | 包数 | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `hgnetv2-b0-cls` | 1 | 3.140 / 318.43 ([1](../benchmarks/a1000/hgnetv2-b0-cls-a1000/classify.md)) | 1.593 / 627.68 ([1](../benchmarks/c1200/hgnetv2-b0-cls-c1200/classify.md)) |
| `hgnetv2-b1-cls` | 1 | 3.184 / 314.02 ([1](../benchmarks/a1000/hgnetv2-b1-cls-a1000/classify.md)) | 1.733 / 577.15 ([1](../benchmarks/c1200/hgnetv2-b1-cls-c1200/classify.md)) |
| `hgnetv2-b2-cls` | 1 | 4.311 / 231.96 ([1](../benchmarks/a1000/hgnetv2-b2-cls-a1000/classify.md)) | 2.440 / 409.86 ([1](../benchmarks/c1200/hgnetv2-b2-cls-c1200/classify.md)) |
| `hgnetv2-b3-cls` | 1 | 5.313 / 188.23 ([1](../benchmarks/a1000/hgnetv2-b3-cls-a1000/classify.md)) | 3.024 / 330.68 ([1](../benchmarks/c1200/hgnetv2-b3-cls-c1200/classify.md)) |
| `hgnetv2-b4-cls` | 1 | 6.290 / 158.99 ([1](../benchmarks/a1000/hgnetv2-b4-cls-a1000/classify.md)) | 3.830 / 261.08 ([1](../benchmarks/c1200/hgnetv2-b4-cls-c1200/classify.md)) |
| `hgnetv2-b5-cls` | 1 | 10.966 / 91.19 ([1](../benchmarks/a1000/hgnetv2-b5-cls-a1000/classify.md)) | 6.710 / 149.04 ([1](../benchmarks/c1200/hgnetv2-b5-cls-c1200/classify.md)) |
| `hgnetv2-b6-cls` | 1 | 20.200 / 49.50 ([1](../benchmarks/a1000/hgnetv2-b6-cls-a1000/classify.md)) | 13.252 / 75.46 ([1](../benchmarks/c1200/hgnetv2-b6-cls-c1200/classify.md)) |

### 复测步骤

在目标板安装 g++（C++17）、libbsnnrt 和 libbsrpc 开发文件。从仓库根目录在 Bash 中执行，按板卡选择一个平台。

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" hgnetv2-b0-cls
sh tools/benchmark.sh hgnetv2-b0-cls --chip "$CHIP"
```

## 精度

| 模型 | 评测集 | 指标 | FP32（ONNX Runtime） | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `hgnetv2-b0-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 82.80 / 96.61 | - | 82.45 / 95.82 |
| `hgnetv2-b1-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 84.31 / 97.53 | - | 83.77 / 97.32 |
| `hgnetv2-b2-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 86.45 / 98.19 | - | 84.59 / 98.01 |
| `hgnetv2-b3-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 87.18 / 98.62 | - | 85.12 / 98.24 |
| `hgnetv2-b4-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 88.23 / 98.98 | - | 87.92 / 99.03 |
| `hgnetv2-b5-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 89.86 / 99.13 | - | 89.32 / 99.06 |
| `hgnetv2-b6-cls` | Imagenette2-320 val (3925 images) | Top-1 / Top-5 (%) | 90.88 / 99.54 | - | 90.45 / 99.52 |

本仓库未随附批量精度评测脚本。上述表格记录已有评测结果，测速工具仅测性能。
