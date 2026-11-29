# 图神经网络审核记录

## 三套教学实现

- Stanford CS224W 第 3 讲从固定节点编号的限制进入置换对称性，再组织邻域传播与整图聚合。其矩阵框架支持本页区分两种输出的证明。
- 阿姆斯特丹大学的深度学习课程 Notebook 从图表示入手，分别实现均值型图卷积、图注意力及不同预测粒度。节点分类代码显示掩码发生在计算图表示以后。
- Cornell Virtual Workshop 用节点、边与对应的局部更新组织图神经网络教学，分别写出消息生成、汇总和节点状态更新。
- 三套课程共同使用边界明确的邻域与共享参数，从本地状态得到可用于预测的节点表示。Stanford 主讲置换约束，UvA 主讲实现与任务，Cornell 按发出、汇总和更新分解操作。原论文另外核对了对称度权重、邻域注意力公式和重复混合的边界。

## 来源

下列六个网址于 2026-11-30 JST 真实打开并读取具体段落。直接 HTTPS 复查两个网页返回 200，四份 PDF 的范围请求返回 206 和 PDF 类型。

| 标签 | 实际打开的原文 | 打开日期 JST | 核对位置 |
| --- | --- | --- | --- |
| GN1 | [Stanford CS224W 第 3 讲：Graph Neural Networks](https://web.stanford.edu/class/cs224w/slides/03-GNN1.pdf) | 2026-11-30 | 第 25 张 Permutation Invariance、第 29 张 Permutation Equivariance、第 30 张的 AX 与 1ᵀX 例式、第 31 张 Graph Neural Network Overview。 |
| GN2 | [UvA DL Notebooks Tutorial 7：Graph Neural Networks](https://uvadlc-notebooks.readthedocs.io/en/latest/tutorial_notebooks/tutorial7/GNN_overview.html) | 2026-11-30 | Graph representation、Graph Convolutions、Graph Attention 和 Experiments on graph structures。节点任务代码核对 train_mask 的适用位置。 |
| GN3 | [Cornell Virtual Workshop：Graph Neural Networks (GNNs) and Message Passing](https://cvw.cac.cornell.edu/SciML/gnn/graph-neural-networks) | 2026-11-30 | Message passing 小节式 (1)–(3)，消息生成、按邻域求和和共享节点更新。 |
| GN4 | [Kipf 与 Welling：Semi-Supervised Classification with Graph Convolutional Networks](https://arxiv.org/pdf/1609.02907) | 2026-11-30 | §2 Fast Approximate Convolutions on Graphs，式 (2) 与紧接着对自环、度矩阵、特征矩阵和共享参数的说明。 |
| GN5 | [Veličković 等：Graph Attention Networks](https://arxiv.org/pdf/1710.10903) | 2026-11-30 | §2.1 Graph Attention Layer，式 (1)–(4)，掩码、邻域 softmax 和加权聚合。 |
| GN6 | [Li、Han 与 Wu：Deeper Insights into Graph Convolutional Networks](https://arxiv.org/pdf/1801.07606) | 2026-11-30 | Laplacian Smoothing 和 When GCNs Fail，重复邻域混合、图连通分量和表示差异的讨论。 |

同日打开 [Stanford CS224W 课堂安排](https://snap.stanford.edu/class/cs224w-2023/) 与 [该课程另一个讲义路径](https://snap.stanford.edu/class/cs224w-2023/slides/03-GNN1.pdf) 核对讲次，也打开 [Cambridge L45 课程目标](https://www.cl.cam.ac.uk/teaching/2122/L45/) 交叉检查空间消息传递和置换范围。第 4 讲候选网址的网页读取超时，平滑部分采用真正打开的原论文 GN6。

## 出处核对

| 页面条目 | 原文定位 | 核对结果 |
| --- | --- | --- |
| 图和特征矩阵 | GN2 Graph Neural Networks → Graph representation | 确认邻接矩阵和特征矩阵使用同一节点顺序。 |
| 消息传递 | GN3 Message passing，式 (1)–(3) | 核对三个步骤与共享参数。本文另规定空邻域的行为。 |
| 置换等变与置换不变 | GN1 第 25、29 张 | 核对 PAPᵀ、PH 以及是否对输出再乘 P 的矩阵条件。 |
| 对称归一化图卷积 | GN4 §2 式 (2) | 核对 A+I、D̃ 的逐节点度与两侧逆平方根。由矩阵乘法直接读出每条边的系数。 |
| 邻域图注意力 | GN5 §2.1 式 (1)–(4) | 邻接限制先于 softmax。对同一接收者的可用源节点归一并加权。 |
| 完整推导 | GN1 第 30 张两个矩阵例式与第 31 张图。对照 GN3 式 (1)–(3) | 用本文自己的邻域双射和逐层归纳推广到共享的消息传递规则，再用对称读出。 |
| 主例 | GN1 第 30 张 AX、1ᵀX | 来源说明传播与读出各自的置换性质。三点路径、输入项、系数和新编号为本文自编。 |
| 等变误区 | GN1 第 25、29 张 | 确认节点结果搬动行，整图结果保持。 |
| 把对称归一化当行均值的误区 | GN4 §2 式 (2) 与 GN2 Graph Convolutions | 原论文两端度数同时出现，UvA 示范用逐行度数缩放。此页分别练习两种口径。 |
| 全图一起归一注意力的误区 | GN5 §2.1 式 (2) | 固定 i 时只在 i 的邻域求归一化分母。 |
| 遮掉标签就移除节点信息的误区 | GN2 Node-level tasks: Semi-supervised node classification 与 train_mask | 先对图和特征计算表示，再按掩码筛选损失的节点标签。 |

证明适用于共享参数的确定性层，重编号同时搬动相应的节点、特征与边。读出用多重集合保留重复项。GN-E11 是固定权重的正则小图模型，源文的连通分量与谱分析只用于背景定位。本文另写注意力对局部打分的导数与训练标签掩码的导数。

## 复核

从仓库根目录运行 `python docs/content-research/checks/graph-neural-networks.py`。脚本用精确分数、整数重编号和双精度差分逐项断言以下结果。

| 条目 | 复核方式与结果 |
| --- | --- |
| 主例 | 旧输出 (5,9,7)。新特征 (3,2,1)，新输出 (9,7,5)。直接重算与置换旧输出一致。求和 21，均值 7。 |
| GN-E01 | 星形边表得到度数 (3,1,1,1)、邻居和 (18,2,2,2)、均值 (6,2,2,2)。 |
| GN-E02 | 同步更新三层得 (0,0,1,1)、(0,1,2,2)、(1,3,5,4)，节点 1 在第三层首度非零。 |
| GN-E03 | 枚举二维邻居向量得 (0,2)、(2,4)、(0,2)，矩阵变换与残差后为 (5,−2)、(10,−4)、(5,2)，ReLU 得 (5,0)、(10,0)、(5,2)。 |
| GN-E04 | 显式加自环得到度 (2,3,2)，逐边按两端度缩放后得 2、3.265986323711、3。 |
| GN-E05 | 两种空邻域和自环规则分别得 (8,8,5) 与 (4,4,5)。 |
| GN-E06 | 得 (1/3,1/2,1/6)，重新配对换位后输出依然 7/2。 |
| GN-E07 | 梯度为 (−5/6,1/4,7/12)，和为零至核对精度。最大中心差分绝对误差约 1.675×10⁻¹¹。 |
| GN-E08 | 逐项断言全部 24 种编号，原输出 (7,7,10,7)，图和 31。在新增隔离点的扩展中断言 120 种编号，隔离点输出 5，图和 36。 |
| GN-E09 | 保留重复消息，得到计数 2、4，和 6、12，均值均为 3。 |
| GN-E10 | 模拟训练掩码，损失 0.490414626506。翻转未入选标签结果相同。验证梯度 (1/4,−1/8,0) 与中心差分相符。 |
| GN-E11 | 三轮分别为 (2,1,0,1)、(3/2,1,1/2,1)、(5/4,1,3/4,1)，均值从初始到最后保持 1，极差为 4、2、1、1/2。 |
| GN-E12 | 两图的特征均值同为 0，有边读出分别为 +4 和 −4。两图重编号后读出分别同原图。 |

## 待解决

- 已登记条目无待核验项。
- 节点简报规定图论、深度学习、线性代数为必要前置，直接后续为几何深度学习。局部图注意力从打分和归一化定义出发。几何旋转和平移由后续展开。未见图谱关系疑点。
- 已在暂存工区完成 schema、拟登记摘要的 11 项及逐题复核。正式登记与浏览器复查由批次集成处理。
