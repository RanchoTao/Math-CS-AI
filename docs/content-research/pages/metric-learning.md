# 度量学习审核记录

## 来源

三套独立教学材料分别是 Purdue 的教师讲义、UC San Diego 的视觉课程和 CMU 的课程实验讲义。三套都先在表示空间定义正负关系，再用成对或三元组约束改变距离。Purdue 详细拆分两类损失和挖掘过程，UC San Diego 用嵌入几何图解释吸引、排斥与困难项，CMU 将定义接到训练样本与损失实现。本页再用 LMNN 的线性度量、三元组原论文和 ECCV 的实验协议落实参数、采样和评价。所有题目只使用人工坐标与标签。

| 来源 | 本轮打开日期（JST） | 查读位置 |
| --- | --- | --- |
| [ML1] [Purdue Avinash Kak，Metric Learning with Deep Neural Networks](https://engineering.purdue.edu/kak/pdf-kak/MetricLearning.pdf) | 2026-11-30 | §2 Formulation of Pairwise Contrastive Loss 及式 (6)，§§3–4 的三元组、距离带与采样，§10 的无监督表示任务。 |
| [ML2] [UC San Diego CSE 152B Spring 2023 Lecture 9](https://cseweb.ucsd.edu/~mkchandraker/classes/CSE152B/Spring2023/Lectures/lec09_facerecognition1.pdf) | 2026-11-30 | PDF 第 7 页 Metric Learning，Push-pull、Hard negatives、Contrastive loss 与 Triplet loss 两个式的上下文。 |
| [ML3] [CMU Spring 2025 HW2P2 Bootcamp](https://deeplearning.cs.cmu.edu/S25/document/slides/S25-HW2P2-BOOTCAMP.pdf) | 2026-11-30 | Metric learning loss types、Triplet loss equation 的公式及锚点、正例、负例和 margin 图示。 |
| [ML4] [Weinberger、Saul，JMLR 2009 LMNN](https://jmlr.org/papers/volume10/weinberger09a/weinberger09a.pdf) | 2026-11-30 | §2 式 (1)–(2) 的线性变换、半正定矩阵和非满列秩伪度量。 |
| [ML5] [Schroff、Kalenichenko、Philbin，FaceNet](https://arxiv.org/pdf/1503.03832) | 2026-11-30 | §3.1 式 (1)–(2) 的单位范数嵌入与平方欧氏损失，§3.2 的足够远、最难和半难项。 |
| [ML6] [Musgrave、Belongie、Lim，A Metric Learning Reality Check](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123700681.pdf) | 2026-11-30 | §3.2 Informative accuracy metrics 的 MAP@R、表 3 与 §3.3 的超参数验证。 |

同日用于范围核对还打开了 [Toronto 托管的 Hadsell、Chopra、LeCun 原论文](https://www.cs.toronto.edu/~hinton/csc2535/readings/hadsell-chopra-lecun-06-1.pdf)、[torchvision 的近邻参考实验](https://github.com/pytorch/vision/blob/main/references/similarity/README.md) 与 [ECCV 正式入口](https://www.ecva.net/papers/eccv_2020/papers_ECCV/html/5170_ECCV_2020_paper.php)。页面采用已经核对公式正文的材料。

## 出处核对

- 线性变换和伪度量由 [ML4] §2 客观定义。学习对角权重的练习直接限制权重非负，用简单投影更新验证原理。未引用 LMNN 的专门半定规划求解器作为本页算法。
- 成对损失采用 [ML1] §2 的欧氏距离加平方 hinge，以 1 为正对标签，与讲义标签方向相反，公式和每一题均按页面定义。UCSD 的页用于比较目标形式，式子的距离与边界写法不同。
- 三元组的平方距离公式由 [ML5] §3.1 支持，另查 [ML3] 的公式说明。主推导固定 p、n，直接展开 a 的仿射违约量，推导一次步进的精确降幅和最小步长。论文常用单位范数情形，本页单锚点证明明确不施加归一化。
- [ML5] §3.2 支持半难负例的条件。将等距离归困难、恰达外边界归已满足，以及样本缺失时跳过均为页面约定。
- [ML6] §3.2 支持逐查询 AP@R 在 R 截断再取平均。本文另显式区分 Hit@k 与相关覆盖 Recall@k。独立小组、固定标签和配对阈值比较是本页自主编写的实验。

## 复核

执行 `python -X utf8 docs/content-research/checks/metric-learning.py`。正文及 12 题断言全部通过。算术用 Python 标准库的整数和 `fractions.Fraction`，输入均为人工坐标及排名标签。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导与例子 | 梯度为 (2,−2)，初始违约 3，阈值步长 3/8。对 1/4、3/8、1/2 分别重算新坐标和两段平方距离，违约为 1、0、−1，损失为 1、0、0。 |
| ML-E01 | 初始平方距离 (1,9)，M 对角 (4,1/4)，变换后 (4,9/4)，最近邻反转。 |
| ML-E02 | 计算投影碰撞为零，平方端点与两段为 4、1、1。 |
| ML-E03 | 成对损失 9/4、9/4、0，均值 3/2。 |
| ML-E04 | 对三个角色各坐标作同一激活区间内的精确中心差分，梯度 (2,−4)、(2,4)、(−4,0)，和为零。 |
| ML-E05 | 三组参数损失 4、0、0。对最后一组额外检查第一轴上的不同点距离为零。 |
| ML-E06 | 正距离 1，负距离 1/4、2、4、3，分类依序困难、半难、满足、满足，损失 11/4、1、0、0。 |
| ML-E07 | 以 s² 比较 0、1/4、1/2、1 四项，损失是 1、1/2、0、0。单位同向、反向给平方距离 0、4。全零时梯度消失。 |
| ML-E08 | 三组为 (A0,A1,B0)、(A1,A0,B1)、(A2,A1,B0)，损失均 1。缺正例、缺半难负例两支均正确跳过。 |
| ML-E09 | 分别计算 Hit@2、Recall@2、AP@R，逐查询为 (1,1/3,7/18) 与 (0,0,0)，宏平均 1/2、1/6、7/36。 |
| ML-E10 | 对角梯度 (9,−3)，更新至 (1/4,5/4)，损失 7→0。另运行已满足的零梯度分支和负权重投影分支。 |
| ML-E11 | T1 的初始与新距离分别 (4,1)、(1,5/4)，T2 为 (2,1/4)、(3/2,5/16)，Hit@1 为 0→1/2，T2 持续失败。 |
| ML-E12 | τ=1/3 时误接 0、误拒 2/3，τ=1 时两者均 1/3。 |

## 待核验与图谱

六条正式引用均已查读。Hadsell 原作者 PDF 候选地址及 IEEE 落地页未返回可查读的正文。Stanford IIR 整书、评估章节的 PDF 与 HTML 访问超时。这些地址没有进入页面引文。Hadsell 原稿可从 Toronto 课程镜像查读，评估采用已查读的 ECCV 原文。

图谱必要前置为表示学习与最优化。对比学习在图谱中是自监督学习的主题，没有独立节点 ID。本页将侧重放在给定正负关系下的距离约束，增强视图与无标签预训练目标由自监督学习展开。本节点无直接后续，完成标准只述应用场景。未发现要报告的图谱关系疑点。
