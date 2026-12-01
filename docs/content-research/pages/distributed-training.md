# 分布式训练审核记录

## 来源

- [DT-P] 2026-11-30（JST）实开 PyTorch 2.12 Distributed Data Parallel，核对内部流程的 Construction、Backward Pass、Optimizer Step，以及桶按索引顺序通信。另开 API 文档的求和损失说明，核对归约语义。[DDP 设计文档](https://docs.pytorch.org/docs/2.12/notes/ddp.html) [DDP API](https://docs.pytorch.org/docs/main/generated/torch.nn.parallel.DistributedDataParallel.html)
- [DT-N] 同日实开 NVIDIA 集体通信文档，核对 AllReduce、AllGather、ReduceScatter 和最后两者的组合。[NCCL 集体通信](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html)
- [DT-S] 同日实开 Stanford CS336 第 7 讲的官方教学代码，阅读分秩数据、张量矩阵的输出维度切分和按层切分的流水线实现。[Stanford 讲义与代码](https://github.com/stanford-cs336/lectures/blob/main/lecture_07.py)
- [DT-G] 同日实开 GPipe 原文，核对第 2 节 Figure 2(c) 的微批调度、空转及分区不平衡讨论。[GPipe 论文](https://arxiv.org/pdf/1811.06965)
- [DT-Z] 同日实开 ZeRO 原文 HTML，核对 Figure 1 及 §5.1–5.3 优化器状态、梯度和参数分片的内存假设。[ZeRO 论文](https://arxiv.org/html/1910.02054)

PyTorch 从真实反向过程说明副本同步，NCCL 定义具体集体操作，Stanford 用教学矩阵实现三种基本切法，GPipe 分析层级调度，ZeRO 统计状态冗余。本页把它们共同出现的数据布局、集体通信和设备时间用于小模型实验。多节点性能留待实际测量。

## 出处核对

- PyTorch 文档明确给进程均值。本页在它之上独立推导不等样本数的比例校正，要求固定更新前参数与可加样本损失。
- 环形通信和流水线练习是明确的理想模型。同一设备的发送接收重叠按题面设置计算，流水线按依赖表执行两次单向遍历。
- ZeRO 的数字来自持久模型状态的分项预算。激活、通信缓存和临时参数在页面的峰值判断中单独列出。

## 复核

运行 `python docs/content-research/checks/distributed-training.py`。脚本只依赖 Python 标准库，在 CPU 用精确分数、矩阵乘法和调度事件递推逐题复算。

- 主例按样本权重得到梯度 14/5 和更新值 43/25。直接平均进程得到 5/2 和 7/4。
- DT-E01–E04 核对等批次均值 7/3、不齐微批均值 32/9、全局批次 120、三个集体操作的输出。
- DT-E05–E06 核对每秩收发各 36 MiB、理想通信 6.30 ms，梯度就绪即通信把未掩盖等待从 6 ms 降到 2 ms。
- DT-E07–E08 用完整矩阵乘法核对列拼接 (2,9,3,5) 与行部分积归约 (18,3)。
- DT-E09–E10 核对 12、20 个时隙与空转 1/3、1/5，四档持久状态依次 16、7、5.5、4 MiB。
- DT-E11–E12 核对每秒 400、1200 样本及 75% 扩展效率，一次分组和单批更新都得到权重 2。计时题是合成输入，未测 GPU 集群吞吐或峰值。

## 待解决

- PyTorch stable 路径只返回跳转提示，标为待核验。实际核对固定 2.12 路径及可读的 API 文档。[stable 候选](https://docs.pytorch.org/docs/stable/notes/ddp.html)
- 未发现需要报告的图谱关系疑点。
