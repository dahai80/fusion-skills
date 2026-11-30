---
name: cannbot-model-tuning
description: CANN 官方 CANNBot 的昇腾 NPU 模型调优技能合集（39 个，原样收录），按场景路由到对应子技能。推理覆盖 profiling 采集与拆解、融合算子、npugraph_ex 图模式、多流、权重预取、KVCache、TP/EP/DP 并行、量化、精度与运行时报错、AI Core Error；训练覆盖 OOM、NaN/Inf、与标杆偏差、确定性和日志曲线。用户在昇腾上做推理提速、训练调优或排查这些问题时使用。
---

# CANNBot 模型调优技能合集

本目录原样收录 CANN 社区 cannbot-skills 中与模型推理、训练调优相关的 39 个技能（37 个目录，其中 2 个各带一个嵌套子技能），保留上游目录结构（`model/`、`graph/`、`tools/`、`ops/`）。先在下表找到场景，再读对应子目录的 `SKILL.md`。它引用的 `references/`、`scripts/` 都在同一子目录。

## Inputs / Outputs

- **输入：** 调优或排障的场景描述，以及该场景已有的产物，如模型代码、profiling 目录、`kernel_details.csv`、训练日志、报错日志、memory snapshot。
- **输出：** 本文件只把任务路由到一个子技能，不直接产出结果。产出物按该子技能 `SKILL.md` 的约定，例如 parallel_config 推荐、prof 拆解单页 HTML、OOM 诊断与优化建议。

## 场景索引

| 碰到 | 读 |
|---|---|
| 新模型适配、采部署基线 | `model/model-infer-migrator` |
| 采 profiling | `model/model-infer-profiling`：torch_npu.profiler 必须开 ExperimentalConfig(Level1 + PipeUtilization)，否则 `kernel_details.csv` 只有 9 列；算子级可比较计时与 MFU/MBU 用 `ops/ops-profiling` |
| 拆 prof、找抖动层 | `model/model-infer-perf-breakdown`：按层和组件切 `kernel_details.csv`，出 wall/bubble 中位数和异常层单页 |
| 融合算子替换 | `model/model-infer-fusion`；自动融合前后对比、可融未融用 `graph/ge-inductor-autofuse-analysis` |
| 图模式、Host 调度开销 | `model/model-infer-graph-mode`、`graph/torch-npugraph-ex-knowledge`（模板见 `graph/torch-npugraph-ex-template`）；报错先走 `graph/torch-npugraph-ex-dfx-triage` 分诊；图跑通但慢用 `graph/torch-npugraph-ex-performance-diagnosis` |
| 多流 overlap、控核 | `model/model-infer-multi-stream` |
| MatMul/GMM 访存瓶颈 | `model/model-infer-prefetch`（npu_prefetch 权重预取） |
| decode 任务调度开销（A3） | `model/model-infer-superkernel` |
| KVCache、PA、MLA | `model/model-infer-kvcache` |
| TP/EP/DP 选型与实施 | `model/model-infer-parallel-analysis` → `model/model-infer-parallel-impl` |
| 量化接入 | `model/model-infer-quantization`（只接 compressed-tensors 产物） |
| 推荐模型性能 | `model/model-recommend-analysis` |
| 推理精度对不上 | `model/model-infer-precision-debug` |
| 推理报错、卡死 | `model/model-infer-runtime-debug`；AI Core Error 用 `tools/tool-exception-dump`（配合 `tools/tool-msaicerr`）；收集现场、导栈用 `tools/tool-asys`；Device 侧日志用 `tools/tool-msnpureport` |
| 训练 OOM | `model/model-train-oom-analysis`（日志分类 → 静态估算 → snapshot 分析）；GE 图内存用 `graph/ge-memory-analysis` |
| 训练 NaN/Inf | `model/model-train-precision-nonfinite` |
| 训练与标杆有偏差 | `model/model-train-precision-numerical-mismatch` |
| 重复运行不一致 | `model/model-train-precision-determinism` |
| 训练日志画曲线、对比 | `model/model-train-log-visualization` |
| 单算子 MFU、离峰值多远 | `ops/triton-mfu-analyzer`；设计期理论性能估算用 `ops/ops-theoretical-performance-estimation` |
| 芯片代际与特性 | `ops/npu-arch`；Device 指标、Roofline 用 `tools/tool-npu-compute` |

## 适用边界

- 推理子技能以 cann-recipes-infer 框架、独立部署和 Atlas A2/A3 为主，不是 vLLM-Ascend；训练子技能以 torchtitan-npu、FSDP 为主，不覆盖 MindSpeed/Megatron。用在其他框架时，借方法、排查流程和脚本，接口与开关按目标版本和实际芯片核对。
- SuperKernel 只支持 A3 的 ge_graph 模式，只在 decode 阶段生效。
- 子技能里提到的算子开发技能（`ascendc-*`、`cannbot-dsl-*` 等）不在本合集，见上游仓库。

## 来源、许可与同步

- **上游：** https://gitcode.com/cann/cannbot-skills ，提交 61f1b13（2026-11-30）。子目录内容未作修改。
- **许可：** CANN Open Software License Agreement v2.0，原文见本目录 `LICENSE`，仅限用于搭载华为昇腾 AI 处理器的系统。本目录不适用仓库根目录的 MIT 许可。
- **同步：** 取得上游最新克隆（路径记为 `$UPSTREAM`），在本目录执行 `for d in model/* graph/* tools/* ops/*; do rsync -a --delete "$UPSTREAM/$d/" "$d/"; done`，再更新上面的提交号。
