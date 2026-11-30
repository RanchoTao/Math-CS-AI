# 异构计算（heterogeneous-computing）

- 阶段与范围。L5，体系结构与硬件软件协同。围绕已有处理器上的 CPU/GPU 任务和数据调度，保持图谱所有关系。
- 三套独立实现。NVIDIA CUDA 指南用显式流、页锁定和多方向复制解释调度；Cornell 开放教程用 OpenMP 的目标区域与数据映射讲同一类卸载；Khronos 的 SYCL 参考用命令组内的数据访问接口组织设备工作。共同核心是确定执行位置、声明数据读写和检查数据可用时刻。OpenMP 规范补足 target 任务依赖，Roofline 原始报告提供独立的设备资源上界。
- 取舍。CUDA 的流和显式复制、OpenMP 的编译指令、SYCL 的任务提交接口放在同一数据通路下对照。练习中的分段宽度、带宽及延迟均为明示模型，不能用于识别具体设备或推出未经测量的加速。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [HC-N · NVIDIA CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/) | 2026-11-30 | §9.1 Timing、§9.2.2 有效带宽、§9.2.3 吞吐、§10.1.1–10.1.2 锁页内存与重叠、§10.2.1 合并访存 |
| [HC-C · Cornell Quickstart GPU Offload with OpenMP](https://cvw.cac.cornell.edu/openmp-offload/extras/quickstart-gpu-offload-with-openmp?back=%2Fopenmp-offload%2F) | 2026-11-30 | CPU 与 GPU 循环，并核对 target teams distribute parallel for 及 map(to:…) 的主机到设备示例 |
| [HC-O · OpenMP API 5.2 target Construct](https://www.openmp.org/spec-html/5.2/openmpse85.html) | 2026-11-30 | §13.8 的 target 任务、device、map、depend 和 nowait 语义 |
| [HC-S · Khronos SYCL 2020 API Reference Guide](https://www.khronos.org/files/sycl/sycl-2020-reference-guide.pdf) | 2026-11-30 | Buffers and images 与 [4.7.6.9] 类 accessor 的访问模式与命令作用域 |
| [HC-R · Williams、Waterman、Patterson, Roofline](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/Archive/EECS-2008-134.pdf) | 2026-11-30 | §3 的 Figure 1a、运算强度定义和 Attainable GFlops/sec 公式 |

## 待核验

- Khronos 的完整 SYCL 2020 HTML 规范访问超时，未将其写作已核验引用。页面使用本轮实开的 Khronos API Reference Guide。 [候选 HTML 规范](https://registry.khronos.org/SYCL/specs/sycl-2020/html/sycl-2020.html)

## 复核

在仓库根目录运行 `python docs/content-research/checks/heterogeneous-computing.py`。使用 Python 标准库，有理数验证时间、带宽和比值，实际执行浮点测试与调度枚举。所有性能数据为教学给定模型，未测量真实 GPU。

| 项目 | 结果 |
| --- | --- |
| 主例 | 四块串行 16/3 ms，流水 10/3 ms，速度比 8/5 |
| HC-E01–E03 | 临界 17 500、严格加速最小 17 501；600 MB 请求、150 GB/s、400 MB H2D；事务 1、2、4 段 |
| HC-E04–E07 | 两种顺序总时间 7、8 ms；六块流水 21 ms、加速 12/7；共享引擎的 720 种排列用事件模拟选出最短 12 ms；数据驻留 28→13 ms |
| HC-E08–E11 | Roofline 转折 20，吞吐上界 2.4、12 TFLOP/s；浮点归约 1、0、2，精确参考 2；计时比分别 4、100/17；块长 32 的最差比 3/2 |
| HC-E12 | 验证一条有效和两条无效顺序，唯一有效输出 [5,13,−3] |

## 图谱关系

本轮未发现须报告的疑似关系错误。图谱无直接后续，完成标准以同群后续探究方向为例。
