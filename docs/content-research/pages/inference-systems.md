# 推理系统（inference-systems）

- 阶段与范围。L5，AI 系统与大规模工程。依照图谱先修，以运行时调度、键值缓存和延迟为中心。部署流程、版本管理及压缩方法由相应节点继续。
- 三套以上实现。Triton 指南介绍无状态动态批、迭代序列、排队与分阶段计数；Orca 按生成迭代改变活动批；vLLM 把缓存分块和调度纳入在线推理。共同核心是在设备预算内按请求组织工作并验证时延。MLCommons 的流式术语补充客户端指标口径。
- 主要差异。Triton 的延迟合批面向请求，不等同于 Orca 的解码逐轮重组。vLLM 进一步处理逻辑块与物理存储的映射；本页仅复核不共享块的字节模型。MLPerf 对边界的定义可能按响应分片，习题采用一词元一事件的简化时间线。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [IS-B · NVIDIA Triton Batchers](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html) | 2026-11-30 | Delayed Batching、Queue Policy、Iterative Sequences、Continuous/Inflight Batching |
| [IS-T · NVIDIA Triton Metrics](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/metrics.html) | 2026-11-30 | Inference Request Metrics 的成功、失败和拒绝，以及 Latencies 的 Counters、Histograms、Summaries |
| [IS-V · Kwon 等，PagedAttention 原论文](https://arxiv.org/pdf/2309.06180) | 2026-11-30 | §2.2 两阶段生成；§4.1–4.2 键值块布局与 Figure 6；§4.5 调度和抢占 |
| [IS-O · Yu 等，Orca 原论文](https://www.usenix.org/system/files/osdi22-yu.pdf) | 2026-11-30 | S1: Iteration-level scheduling 和 Figure 4，批成员在每轮更新 |
| [IS-M · MLPerf Endpoints Glossary](https://docs.mlcommons.org/endpoints-submission-docs/reference/glossary/) | 2026-11-30 | Metrics 中 TTFT、TPOT、输入与输出长度及统计口径 |
| [USENIX Orca 论文入口](https://www.usenix.org/conference/osdi22/presentation/yu) | 2026-11-30 | 会议题名、作者、摘要及发表信息 |
| [MLPerf Inference Llama 2 运行说明](https://docs.mlcommons.org/inference/benchmarks/language/llama2-70b/) | 2026-11-30 | 打开并检查运行命令；正文的流式指标定义采用 Glossary |

## 待核验

- MLPerf Inference 的通用 Benchmark 目录本轮只返回跳转提示，未用于引用具体测试模式或规则。正文引用另一个实际打开的 MLCommons 术语表。 [Benchmark 目录](https://docs.mlcommons.org/inference/benchmarks/)

## 复核

在仓库根目录运行 `python docs/content-research/checks/inference-systems.py`。脚本以整数或有理数复算字节、帧和比例，执行固定与连续两套调度，并对照缓存与从头计算的因果平均。时间与吞吐均为教学模拟数据。

| 项目 | 结果 |
| --- | --- |
| 主例 | 每位置 12 288 B，分配 7 块、1344 KiB，活内容 948 KiB，空位 396 KiB |
| IS-E01–E04 | TTFT 22、间隔 8、8、16 ms；动态批 [4,10]、[14,19]；过载积压 50 条；P50、P90、P99 为 6、9、40 ms |
| IS-E05–E07 | 96 KiB/词元，2048 词元 192 MiB；两种块长空位 31、15；不预留需 7 块，预留时需 11 块 |
| IS-E08–E10 | 连续批 TTFT (1,1,1)，固定批 (1,3,2)；8 到达中拒绝 2、达标 4；4 GiB 缓存池最多容纳 21 条 |
| IS-E11–E12 | 达标吞吐 96.5、89 条/s；因果缓存与独立重算误差均小于 10⁻¹²，输出 2、10/3、6 |

## 图谱关系

本轮未发现须报告的疑似错误。按简报衔接模型服务与部署、模型压缩两个直接后续节点。
