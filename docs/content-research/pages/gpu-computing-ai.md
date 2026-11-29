# GPU 计算审核记录

## 来源

四套独立教学实现共享先算正确结果、再分析数据移动的顺序。Illinois 的 ECE408 分阶段画出矩阵块如何装入和复用。NVIDIA 的两份指南给出 CUDA 索引、块同步和事件计时。Triton 官方教程把掩码、归约、融合和基线对照放在同一个软最大归一化示例中。Cornell 的数值计算讲义解释计算强度与性能上界。正文用可独立复算的矩形分块和小型合成算子连接这些方法。

| 来源 | 本轮打开日期（JST） | 查读位置 |
| --- | --- | --- |
| [GC1] [Illinois ECE408/CS483/CSE408 Spring 2020，Lecture 5](https://lumetta.ece.illinois.edu/408-S20/slide-copies/ece408-lecture5-S20.pdf) | 2026-11-30 | 幻灯片 13–14 的输入复用，17–20 的块工作顺序，21–24 的加载、索引与局部访问。 |
| [GC2] [NVIDIA CUDA Programming Guide §2.3](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html) | 2026-11-30 | §§2.3.2–2.3.2.1 的网格、线程及块同步，§§2.3.3.1–2.3.3.2 的向量加法和共享存储，§§2.3.4.1.1、2.3.4.2.1 的矩阵转置访问。 |
| [GC3] [Triton Fused Softmax](https://triton-lang.org/main/getting-started/tutorials/02-fused-softmax.html) | 2026-11-30 | Motivations 的稳定变换与逻辑流量，Compute Kernel 的掩码和行归约，Unit Test 与 Benchmark 的参考和比较流程。 |
| [GC4] [NVIDIA CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) | 2026-11-30 | §§9.1.1–9.1.2 计时与停止事件同步，§§9.2.1–9.2.2 峰值及有效带宽的单位和分母。 |
| [GC5] [Cornell David Bindel，Numerical Methods for Data Science，第 3 章](https://www.cs.cornell.edu/~bindel/nmds/00-Background/02-Performance.html) | 2026-11-30 | §3.4.3 的矩阵内核与分块，§3.4.4 的 Roofline 两个上界。 |

同日另打开了 [Illinois ECE408 课程网页](https://lumetta.web.engr.illinois.edu/408-Sum24/)、[Cornell 文本首页](https://www.cs.cornell.edu/~bindel/nmds/) 与 [Williams、Waterman 和 Patterson 的 Roofline 原文](https://people.eecs.berkeley.edu/~kubitron/courses/cs252-S09/handouts/papers/RooflineVyNoYellow.pdf)，核对课程内容、作者及原文第 2 节公式。

## 出处核对

- 逐线程索引、步幅与屏障从 [GC2] 的直接向量和转置示例提炼。[GC1] 的共享分块用方阵演示。正文自行推导矩形输出、边缘不满块时的输入读取数，另写测试数据及两次屏障的顺序。
- [GC3] 的算子融合思想和掩码用法支持 GC-E06–GC-E08。项目内的模型用元素数乘元素字节数，并区分每轮逻辑请求与实际 DRAM 计数，未采用文档的性能倍数。
- 参考输出和实验变量沿用 [GC3] 的 Unit Test、Benchmark 结构及 [GC4] 的设备事件协议。GC-E09 的逐元素容差和 GC-E11 的模拟计时样本是本项目自拟。
- [GC5] 的 Roofline 界需要选择同一数据边界、精度和计数定义。正文例子中的字节与浮点数用于说明强度，实机吞吐仍需带宽边界证据。GC-E12 的填充工作是显式软件模型。

## 复核

执行 `python -X utf8 docs/content-research/checks/gpu-computing-ai.py`。正文例子和全部练习断言通过。用 Python 标准库的循环、集合、精确分数与中位数做模拟和算术。另用 `nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv` 识别到 NVIDIA GeForce RTX 5060 Laptop GPU、驱动 610.74、8151 MiB 显存。本机 PyTorch 2.9.1+cpu 报告无 CUDA 构建，当前 PATH 未发现 `nvcc`，因此没有运行设备内核或 GPU 计时。性能练习里的时间与带宽采用假想样本。

| 项目 | 复算方法与结果 |
| --- | --- |
| 正文推导与算例 | 分块与直接乘法输出同一矩阵。边缘项末行末列分阶段得 2、1。读 A/B 为 24/40，写 15，分块 316 B，直接 540 B，120 FLOP，强度分别 30/79、2/9。另用 192 组小尺寸与分块参数逐项核对公式和输出。 |
| GC-E01 | 枚举两块八个索引，输出 [5,2,1,7,0,5,2]，索引 7 跳过，每个有效索引只写一次。 |
| GC-E02 | 步幅模型输出第 1 行偏移 7–11，转置形状 (5,3)、步幅 (1,7)，前后选定元素偏移都为 11。 |
| GC-E03 | 枚举带尾部的块访问并比对公式。分块读 A/B 30/24，写 20，分块 296 B，直接 560 B，120 FLOP，强度分别 15/37、3/14。 |
| GC-E04 | 逐段贡献 [[2,8],[5,−7]]、[[0,5],[0,10]]，最终 [[2,13],[5,3]]，与独立参考相同。 |
| GC-E05 | 模拟旧值和提前覆写的指定交错，得到 6 与 15。 |
| GC-E06 | 逐轮归约为 [1,9,4,0]、[10,4]、[14]。负值行无补零、补零分别得到 −1、0。 |
| GC-E07 | 用幂比精确计算减最大值后的权 (1/2,1,1/2)，正确归一化 (1/4,1/2,1/4)，误填后 (1/6,1/3,1/6)。 |
| GC-E08 | 精确计算融合前后 10 个结果相同。按临时量读写登记，240 B 降为 160 B，少 80 B，即 1/3。 |
| GC-E09 | 用精确十进制分数计算误差与阈值，逐项结果为通过、失败、通过。 |
| GC-E10 | 用十进制单位得转折 40 FLOP/字节，两条假想内核上界 4.8、16 TFLOP/s。 |
| GC-E11 | 模拟序列的中位数 2.1、3.2 微秒，速度比 32/21。 |
| GC-E12 | CPU 分块模型按边缘地址护栏运行。有效乘加 21、全填充乘加 64，有效输入 A/B 读取 6/21，写 7，每个合法输出写一次。 |

## 待核验与图谱

五条页面来源全部已查读。GPU 硬件可枚举，设备内核测量未运行，正文只给合成模型和可用条件下的设备测量协议。

必要前置是 GPU 体系结构和并行计算。正文借用其访存、同步和任务划分，重点放在内核实现、正确性及设备测量。直接后续是分布式训练和推理系统。跨设备通信与服务端排队留给这两个节点。未发现需要上报的图谱关系疑点。
