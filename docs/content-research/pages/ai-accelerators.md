# AI 加速器（ai-accelerators）

- 阶段与范围。L6，体系结构与硬件软件协同。以专用阵列、算子映射、存储数据流和量化为主。
- 共同核心。TPU、Gemmini 和 Eyeriss 分别实现张量专用的处理阵列与局部存储，强调让计算和重用匹配数据移动预算。Sze 等和 Roofline 报告提供可比较概念。
- 主要差异。第一代 TPU 论文以推理矩阵单元和服务时延为重，Gemmini 暴露可配置数据流和暂存区，Eyeriss 以卷积的数据复用、组播与压缩为重。Sze 等按驻留对象比较映射，Roofline 给出计算与传输的上界。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AA-T · Jouppi 等，第一代 TPU 论文](https://arxiv.org/pdf/1704.04760) | 2026-12-01 | 摘要 MAC 和 TOPS，Matrix Multiply Unit、图 4 波前和 §4 的吞吐及时延 |
| [AA-G · UC Berkeley Gemmini 官方仓库](https://github.com/ucb-bar/gemmini) | 2026-12-01 | Architecture、Generator Parameters、Systolic Array and Transposer 的输入延迟、accType 和驻留选择 |
| [AA-R · Williams 等，Berkeley Roofline 原稿](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/Archive/EECS-2008-134.pdf) | 2026-12-01 | §3 的 Operational Intensity、上界公式、图 1 和拐点 |
| [AA-S · Sze 等，教程及综述](https://arxiv.org/pdf/1703.09039) | 2026-12-01 | Weight stationary、Output stationary、Row stationary，图 25、27–28 |
| [AA-E · MIT Eyeriss 作者项目](https://eyeriss.mit.edu/) | 2026-12-01 | Abstract 和 Eyeriss Architecture 的 PE、组播、压缩及复用 |
| [Gemmini 作者稿](https://arxiv.org/pdf/1911.09925) | 2026-12-01 | 摘要、片上 scratchpad 和分块说明 |

## 待核验

- CUTLASS 的候选版本文档链接返回 404。层次分块与暂存内容采用 Berkeley 已核验的硬件实现。 [候选 CUTLASS 链接](https://docs.nvidia.com/cutlass/media/docs/cpp/efficient_gemm.html)

## 复核

运行 `python docs/content-research/checks/ai-accelerators.py`。以逐拍事件和参考矩阵乘检查对齐，整数或分数算术逐题核对容量、搬运、位宽和计时。能耗单位和设备规模均为合成条件。

| 项目 | 结果 |
| --- | --- |
| 主例 | 末拍 6，历时 7 拍，24 MAC，槽利用率 4/7 |
| AA-E01–E04 | 3840 MAC；并排填充利用 117/256；数组输出 ((1,13),(−3,8))；单缓冲 6144 B、双缓冲 8192 B |
| AA-E05–E08 | 外存 9728/3584 B；Roofline 9.6/24 TOPS；复用节省 768 B；累加上界 6193536，需 24 位 |
| AA-E09–E12 | 重编码为 2；稀疏格式打平为 10 非零；能量差 2400 pJ；理想重叠时间下界 0.3 ms |

## 图谱关系

必要前置为 GPU 体系结构、深度学习和编译原理，暂无直接后续。本轮未发现须报告的疑似错误。
