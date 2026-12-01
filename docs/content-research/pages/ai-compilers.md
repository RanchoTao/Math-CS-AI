# AI 编译器（ai-compilers）

- 阶段与范围。L6，AI 系统与大规模工程。以张量 IR、融合、缓冲化、布局与自动调优为主。
- 共同核心。StableHLO/XLA、MLIR 和 TVM 在高层保留操作、形状与类型信息，并降低表示以实现设备映射。三个实现都提供针对依赖和内存的设计依据。
- 主要差异。StableHLO 规定操作语义，XLA:GPU 列出图融合及缓冲分配，Linalg 用明确的索引和迭代器表达分块等变换，MLIR 的缓冲化处理版本及别名。TVM 论文用搜索和代价模型验证目标设备的调度。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AC-S · StableHLO Specification](https://openxla.org/stablehlo/spec) | 2026-12-01 | Programs 的类型与张量，broadcast_in_dim 的映射与约束，reduce 的 Semantics 及归约树 |
| [AC-L · MLIR Linalg Dialect](https://mlir.llvm.org/docs/Dialects/Linalg/) | 2026-12-01 | Set of Key Transformations，linalg.generic 的索引与迭代器，Data Representation: Views |
| [AC-B · MLIR Bufferization](https://mlir.llvm.org/docs/Bufferization/) | 2026-12-01 | Overview、Destination-Passing Style、Memory Layouts、Debugging Buffer Copies 的 RaW 例 |
| [AC-X · XLA:GPU Architecture Overview](https://openxla.org/xla/gpu_architecture) | 2026-12-01 | XLA:GPU Pipeline，Fusion、Buffer Assignment and Scheduling |
| [AC-T · Chen 等，TVM OSDI 原稿](https://www.usenix.org/system/files/osdi18-chen.pdf) | 2026-12-01 | Operator Fusion 主题，§5.1 调度空间、§5.2 代价模型、§5.3 搜索 |

## 待核验

无。只使用表中已打开正文并核对位置的来源。

## 复核

运行 `python docs/content-research/checks/ai-compilers.py`。使用分数与整数检查广播、形状、布局、融合字节、生存期、时延和阈值。用逐加法 binary32 舍入复算归约反例。脚本逐题和主例均打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | 两条路径同为 (0,0,1,3,7)，字节 80 降到 40 |
| AC-E01–E04 | 合法广播轴区分；24 MAC；多消费者融合 204/164 B；缓冲峰值 192/128 B |
| AC-E05–E08 | 25 块、9750/12800 合法；转置步长 (1,3)；尾部两个有效元素；归约 0 与 1 |
| AC-E09–E12 | 精度过滤后选 A；编译 120 次持平；容差结果通过、失败、通过；中位数加速 21/16，最大值升高 |

## 图谱关系

必要前置为编译原理、GPU 体系结构和深度学习，暂无直接后续。本轮未发现须报告的疑似错误。
