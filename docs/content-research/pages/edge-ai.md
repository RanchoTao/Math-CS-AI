# 边缘智能审核记录

## 来源

- [EA-L] 2026-11-30（JST）实开 Google AI Edge 端侧文档，核对 Workflow、Limitations 和运行流程。[LiteRT 微控制器概览](https://developers.google.com/edge/litert/microcontrollers/overview)
- [EA-M] 同日实开项目维护的 TensorFlow Lite Micro 内存文档，核对 Tensor Arena、Head Section、Temporary Section、Tail Section 和 Recording Memory APIs。[运行时内存文档](https://github.com/tensorflow/tflite-micro/blob/main/docs/memory_management.md)
- [EA-Q] 同日实开 Google 的量化规范，核对 Specification summary 的仿射表示、Symmetric vs asymmetric 和 FULLY_CONNECTED 的偏置比例。[INT8 规范](https://developers.google.com/edge/litert/conversion/tensorflow/quantization/quantization_spec)
- [EA-T] 同日实开 MLCommons 官方结果说明和规则，核对 Benchmarks 的单流、质量指标及 Power Measurements 的 Energy Per Stream。[MLPerf Tiny](https://mlcommons.org/benchmarks/inference-tiny/) [规则](https://github.com/mlcommons/tiny/blob/master/benchmark/MLPerfTiny_Rules.adoc)
- [EA-N] 同日实开 Cambridge 课程保存的 Kang 等论文，核对 Figure 10、Algorithm 1 及 Partition Point Selection 段对设备、网络和服务器的建模。[端云切分论文](https://www.cl.cam.ac.uk/~ey204/teaching/ACS/R244_2019_2020/papers/kang_asplos_2017.pdf)
- [EA-H] 同日实开 Harvard 的 Deploying TinyML 课程，核对 Course description 的硬件、程序及部署范围。[Harvard 课程](https://pll.harvard.edu/course/deploying-tinyml)

Harvard 课程从微控制器应用出发，Google 文档解释模型兼容、内存布局与整数表示。MLCommons 指定测量工作负载及质量，Neurosurgeon 把同样的时延问题扩展到端云切分。本页用简单模型比较完整运行路径、计量和带宽变化。

## 出处核对

- 量化计算按每题给出的比例与零点。INT8 规范支撑表示及偏置比例，裁剪例的数字自行构造。
- 内存题的同时存活总量是模型中的下界。硬件实测还需计对齐、碎片和程序栈。
- 端云式使用串行三段且只上传一次，回传包含在固定开销。所有时延与功率为自拟输入，未引用论文实验数据作为本页结果。
- MLPerf 的单次推理边界和应用层端到端边界分别说明。未在真实设备上运行基准或测量功耗。

## 复核

运行 `python docs/content-research/checks/edge-ai.py`。用精确分数、离散生存期扫描、量化函数和指标计数打印主例与 12 题。

- 主例全端、全云、两个中间切分分别用 38、53、27、31 ms。
- EA-E01–E04 核对闪存余量 8 KiB、RAM 峰值估计 42 KiB、另一生存期下界 44 KiB、量化结果以及定点点积加偏置输出 1/8。
- EA-E05–E07 核对两种裁剪计数、舍入误差、30 ms 端到端与 7.60 mJ 总能量。
- EA-E08–E10 核对带宽变化下的候选名次、打平带宽 10/9、p95 20 ms、超时率 5% 与离线等待上限 7 ms。
- EA-E11 对同一标签集复算准确率和逐类召回。EA-E12 复算常温只有 C 可行，增加 3 ms 后无可行候选。

## 待解决

- MLCommons 的短路径和 Neurosurgeon 作者 PDF 入口返回 404，标为待核验。已用可读的官方结果入口和 Cambridge 论文镜像完成正文核对。[MLCommons 短路径](https://mlcommons.org/benchmarks/tiny/) [作者入口](https://ypkang.github.io/downloads/kang17neurosurgeon.pdf)
- 未发现需要报告的图谱关系疑点。
