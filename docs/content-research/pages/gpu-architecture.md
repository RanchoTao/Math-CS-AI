# GPU 体系结构审核记录

## 来源

三套独立教学资料都把线程分组、硬件发射上下文、片上存储和请求粒度联系起来。Stanford CS149 以 CUDA 的块组织和 SM 执行剖面讲清软件分组怎样映到硬件。NVIDIA 的两份指南共同给出具体的线程束、共享存储、全局访存合并和占用率说明。AMD 的 HIP 硬件指南从 CU 内的发射、向量执行与 LDS 解释类似的限制，展示束宽或存储组织可以随架构变化。页面以三者重叠的硬件模型为主，用明示参数的合成实例演算。

| 来源 | 本轮打开日期（JST） | 查读位置 |
| --- | --- | --- |
| [GA1] [Stanford CS149 Fall 2025 Lecture 7](https://gfxcourses.stanford.edu/cs149/fall25content/media/gpuarch/07_gpuarch.pdf) | 2026-11-30 | PDF 第 47–49 页的块到束、Warp Selector、SIMT，第 72 页的映射和存储总结。 |
| [GA2] [NVIDIA CUDA Programming Guide PDF](https://docs.nvidia.com/cuda/cuda-programming-guide/pdf/cuda-programming-guide.pdf) | 2026-11-30 | 本轮所见 Release 13.2，§1.2.2 GPU Hardware Model，§§2.2.2–2.2.3，§§3.2.2.1–3.2.2.2 与图 19，§5.4.4.1 Thread Block Synchronization Functions。 |
| [GA3] [NVIDIA CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) | 2026-11-30 | §§10.2.1.1–10.2.1.4 的连续、未对齐、跨步及缓存复用，§10.2.3.1 的分体和广播，§§11.1–11.1.1 的占用率和寄存器粒度。 |
| [GA4] [AMD HIP 7.2.0 Hardware implementation](https://rocm.docs.amd.com/projects/HIP/en/docs-7.2.0/understand/hardware_implementation.html) | 2026-11-30 | Workgroup manager (SPI)、Compute unit architecture、Sequencer and scheduling、Execution pipelines 中的 VALU 与 Register pressure and occupancy、CDNA architecture、RDNA architecture。 |

同日打开了 [Stanford Fall 2025 课程讲义目录](https://gfxcourses.stanford.edu/cs149/fall25/lecture/)、[第 7 讲入口](https://gfxcourses.stanford.edu/cs149/fall25/lecture/gpuarch/) 和 [NVIDIA Best Practices 的搜索参数入口](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html?highlight=bank)，用于定位上述正文。

## 出处核对

- 线程、块、束和通道映射核自 [GA1] 讲义的 SM 示意与 [GA2] 的线程层级和硬件多线程部分。不同束宽由 [GA4] 指明具体架构，页内 GA-E02 用两套固定参数比较。
- 分支掩码、执行上下文驻留和就绪发射核自 [GA2] §§3.2.2.1–3.2.2.2 与 [GA4] Sequencer and scheduling。题内每周期最多一条、固定读取延迟的模型是本项目设定。
- [GA3] §10.2.1 对应 CUDA 设备的合并说明。正文从字对齐约束出发独立推导统一段宽、任意正整数通道数和两档步幅的段计数，再用两次读取是否共享段说明模型和下游流量口径的差异。
- [GA3] §10.2.3.1 给出分体分布和同一地址广播。GA-E07 的同余类计数、GA-E08 的广播轮数和 GA-E12 的有限调度均为本项目实例。块同步引用 [GA2] §5.4.4.1，屏障的读写顺序限于参与线程。
- [GA3] §11.1.1 与 [GA4] Register pressure and occupancy 支持把资源成本与可驻留的工作组联系起来。GA-E09、GA-E10 的参数是假想设备常量，用于展示限制项切换和粒度的作用。

## 复核

执行 `python -X utf8 docs/content-research/checks/gpu-architecture.py`。所有断言通过，只使用 Python 标准库的整数、集合、队列与 `Fraction`。设备容量、缓存口径及时间线均为题设模型。

| 项目 | 复算与结果 |
| --- | --- |
| 主推导与例子 | 枚举 1536 组字对齐起点、步幅和通道数，验证理论段数等于按字节求集合。步幅 4、12 时末地址 136、384，分别得到 5、13 段，流量 160、416 字节，有效比例 4/5、4/13。 |
| GA-E01 | 枚举二维坐标，(7,3) 得 37，整除得到束 1 和通道 5，总 2 束，尾部 18 个有效位。 |
| GA-E02 | 按束宽向上分配。32 和 64 模型输出 (3,96,0)、(2,128,32)，顺序为束、槽、空位。 |
| GA-E03 | 枚举通道条件 8 真、24 假，共 8 次束发射，144 个有效通道指令，占 9/16。 |
| GA-E04 | 逐周期模拟加载与加法。1、3、4 束分别有 3、1、0 个空周期，发射占用比例 2/5、6/7、1。加法都在各自读取的第 4 周期后发射。 |
| GA-E05 | 直接取每字节所归属段，得到段 0、1、2，计费 96 字节，互异请求 16 字节，有效率 1/6。 |
| GA-E06 | 两个未对齐束的段分别 0–4、4–8，总请求 10 段，集合 9 段。对齐后分别 0–3、4–7，总请求和集合均 8 段。 |
| GA-E07 | 查步幅 1–64 的所有分体分布。取 3、6、16 时分体数和区内不同字数为 (32,1)、(16,2)、(2,16)。 |
| GA-E08 | 预先去重同字再计算分体。分体 5 有 3 项、分体 6 有 1 项，最少 3 轮。全读同字时 1 轮。 |
| GA-E09 | 按 5 条容量约束整除，10 KiB 与 6 KiB 各得 4、8 个驻留块，16、32 束，占 1/3、2/3。 |
| GA-E10 | 每束寄存器 1056 经粒度取整到 1280。每块 2560 允许 12 块，占 1/2。忽略粒度每块 2112 允许 15 块，占 5/8。 |
| GA-E11 | 全束、前半与偶数掩码分别得到段数 (4,32)、(2,16)、(4,16)，流量比为 8、8、4。 |
| GA-E12 | 枚举两种顺序，写在先时输出 8，读在先时输出 1。模型中屏障只允许第一种顺序。 |

## 待核验与图谱

页内所有引用已打开并定位。例子使用软件合成模型，未把这些计数标为真实 GPU 运行结果。

图谱的必要前置为计算机体系结构与并行计算。正文承接缓存和流水线、并行分组与同步，展开 GPU 的硬件执行与存储路径。GPU 计算使用这些约束进入编程和 AI 内核，异构计算与 AI 加速器各有独立节点。未发现需要上报的图谱关系疑点。
