# 模型压缩（model-compression）

- 阶段与范围。L5，AI 系统与大规模工程。按图谱使用深度学习与推理系统，覆盖量化、剪枝和蒸馏以及实际执行的测量范围。
- 成熟实现与共同核心。Jacob 等给出仿射量化及整数内核，并在训练中加入模拟量化；Han、Mao、Dally 将单连接剪枝、权值编码和压缩存储串接；Li 等直接删过滤器和相邻层通道；Hinton、Vinyals、Dean 用教师软预测训练学生。ONNX Runtime 补足生产工具里激活参数计算与性能调试。共同核心是改变可部署表示或结构，同时在给定任务上检查误差和性能。
- 主要差异。本文统一量化表示和步长口径，区分张量元素变少、文件变小、推理变快三项结果。剪枝和蒸馏采用各自的小例，模型参数和计时不跨论文横比。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MC-Q · Jacob 等，Integer-Arithmetic-Only Inference](https://arxiv.org/pdf/1712.05877) | 2026-11-30 | Figure 1.1、§2.1 式 (1)、§2.2 式 (3)–(5)、§2.3 式 (7)、§3 模拟量化 |
| [MC-H · Han、Mao、Dally, Deep Compression](https://arxiv.org/pdf/1510.00149) | 2026-11-30 | Figure 1、§2 Network Pruning、稀疏结构的 CSR/CSC 段落 |
| [MC-L · Li 等，Pruning Filters for Efficient ConvNets](https://arxiv.org/pdf/1608.08710) | 2026-11-30 | §3、Figure 1 及 §3.1 的相邻层通道删除 |
| [MC-D · Hinton、Vinyals、Dean, Distilling the Knowledge in a Neural Network](https://arxiv.org/pdf/1503.02531) | 2026-11-30 | §2 Distillation 及 §2.1 的温度、软硬目标与梯度缩放 |
| [MC-O · ONNX Runtime Quantize ONNX Models](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html) | 2026-11-30 | 静态及动态量化、Method selection、Quantization Debugging、按通道和性能 FAQ |

## 待核验

- Jacob 等的 CVF 会议候选 PDF 地址返回 403，正文用实际打开的作者 arXiv 版本并核对式号。 [CVF 候选 PDF](https://openaccess.thecvf.com/content_cvpr_2018/papers/Jacob_Quantization_and_Training_CVPR_2018_paper.pdf)

## 复核

在仓库根目录运行 `python docs/content-research/checks/model-compression.py`。比例、编码、存储与准确率用标准库有理数复算。温度公式用给定 softmax 和有限差分核对梯度。所有硬件数据是自拟实验输入，无实机计时声明。

| 项目 | 结果 |
| --- | --- |
| 主例 | 两种积和均得累加 12，反量化值 3/2、输出码 8 |
| MC-E01–E03 | 裁剪码 (0,2,4,5,7)；校准比例 8/15、零点 6；低幅度通道改为逐通道后误差 (1/70,0) |
| MC-E04–E05 | 输出饱和为 7、−8，误差 9/40、21/40；4096 项绝对上界 66 064 384，最大安全长度 133 144 |
| MC-E06–E08 | 非零数 6→4、输出差平方和 29/100；CSR 44 B、密集 32 B；通道删除时总参数及同口径每位置乘加 344→258 |
| MC-E09–E10 | 混合目标 (1/8,7/8)；温度 1、2 时梯度分别 (−2/5,2/5)、(−1/2,1/2)，有限差分符合 |
| MC-E11–E12 | 给定满足全部阈值的方案为 A；配对准确率 90%→88%，不一致 10% |

## 图谱关系

本轮未发现须报告的疑似错误。下一节点按简报为边缘智能。
