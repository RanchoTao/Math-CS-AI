# 核方法审核记录

## 来源

- [KMS] Stanford CS229：Kernels 与 Support Vector Machines。2026-11-30（JST）打开。Kernels 中的 Gaussian kernel、Necessary conditions for valid kernels、Sufficient conditions for valid kernels；Margins: Intuition、Optimal margin classifiers 与 Regularization and the non-separable case 及其式 (28)–(30)。 [原文](https://cs229.stanford.edu/notes2020spring/cs229-notes3.pdf)
- [KMC] Cornell CS 4/5780 第 14 讲：Kernels continued。2026-11-30（JST）打开。第 14 讲 Well-defined kernels，Ridge Regression、Testing，以及 Kernel SVM 的二次规划和预测式。 [原文](https://www.cs.cornell.edu/courses/cs4780/2023fa/lectures/lecturenote14.html)
- [KMH1] Harvey Mudd：Kernel Methods。2026-11-30（JST）打开。Kernel Methods 的 Definition 段、隐式映射说明与列举的线性、多项式和径向基核。 [原文](https://pages.hmc.edu/ruye/MachineLearning/lectures/ch8/node10.html)
- [KMH2] Harvey Mudd：Kernel PCA。2026-11-30（JST）打开。Kernel PCA 的式 (113)、(119)，特征向量的归一化、实现摘要与稠密矩阵复杂度讨论。 [原文](https://pages.hmc.edu/ruye/MachineLearning/lectures/ch8/node11.html)
- [KMP] Nonlinear Component Analysis as a Kernel Eigenvalue Problem（1998）。2026-11-30（JST）打开。第 2 节的特征空间 PCA、第 4 节的核主坐标、附录 B Centering in High-Dimensional Space 的式 (B.1)–(B.4) 及其后测试核矩阵。 [原文](https://alex.smola.org/papers/1998/SchSmoMul98.pdf)

### 三套教学实现的比较

- Stanford CS229 讲义先用显式特征的内积引入核，给出对任意有限样本的对称半正定条件，再从硬间隔、对偶和非可分情况展开 SVM，补充 SMO。已核阅当年的讲义文件，未把当前课程主页的学期信息归到旧讲义。 [CS229 核与 SVM 讲义](https://cs229.stanford.edu/notes2020spring/cs229-notes3.pdf) · [课程主页](https://cs229.stanford.edu/)
- Cornell CS 4/5780（2023 秋季）的第二讲核课件将合法核的操作规则、核岭回归求解和核 SVM 并列，强调先把预测写成内积，再替换为核。课程说明把完整的凸对偶推导放在选读，适合对照本页给出对偶式再手算二点问题的安排。 [课程主页](https://www.cs.cornell.edu/courses/cs4780/2023fa/) · [Kernels continued](https://www.cs.cornell.edu/courses/cs4780/2023fa/lectures/lecturenote14.html)
- Harvey Mudd 的机器学习讲义把 Kernels 和 Kernel PCA 放在特征处理章节，另讲最大间隔与核分类，从线性投影的特征值问题过渡到中心化 Gram 矩阵。补充核 PCA 原论文的训练中心化与测试投影，供核对使用训练均值的细节。 [教学讲义目录](https://pages.hmc.edu/ruye/e161/lectures/) · [Kernel Methods](https://pages.hmc.edu/ruye/MachineLearning/lectures/ch8/node10.html) · [Kernel PCA](https://pages.hmc.edu/ruye/MachineLearning/lectures/ch8/node11.html) · [核分类讲义](https://pages.hmc.edu/ruye/MachineLearning/lectures/ch9/node7.html)

这些目录和讲义均在 2026-11-30（JST）打开。三个实现共同支持显式或隐式特征、用核替代内积、常用核和核化分类。Cornell 的核岭回归提供简洁的可实现正规方程，Stanford 支持软间隔的参数边界，Harvey Mudd 与原论文支持中心化和特征值归一化。页面将这些内容编排成共享 Gram 计算、回归、分类和投影三个用途。

## 出处核对

- 「核函数与特征映射」依据 [KMH1] 的定义与隐式映射段。先将内积表达为核，再把特征显式计算从算法调用中移除。
- 「Gram 矩阵与合法核」与 [KMS] 的必要、充分条件一致。半正定允许零特征值，需要对任意有限样本检查。
- 「软间隔与铰链损失」依据 [KMS] Regularization and the non-separable case 开头的惩罚目标和松弛约束。固定 w、b 时，最小可行松弛量是 max(0,1−yᵢf(xᵢ))，代入即为正文目标。
- 「特征空间中心化」与 [KMP] 附录 B 的训练均值、式 (B.3) 和测试投影一致，用 J 把训练核矩阵展开成双向减均值。
- 主推导与 [KMC] Ridge Regression、Testing 的方程相符。Cornell 的 τ² 对应正文 λ。正文另逐步验证两套正规方程及唯一性，使用平方损失求和，也明确只有特征中的常数项会参与正则。
- 主例的正则、核向量及预测与 [KMC] 同段一致，二次核映射、样本、标签和测试位置为原创。
- 正元素并不能推得半正定，与 [KMS] 的二次型条件一致，反例另由脚本精确复算。
- 完整核矩阵的 n² 格与 [KMH2] 的 N×N 规模分析一致。
- 软间隔截距的回代只在 0<αᵢ<C 时按 [KMS] 式 (28)–(30) 保证单位间隔。[KMC] 的对偶与预测式可对照，其 Support Vectors 段对等号作了概括，页面使用 Stanford 的边界条件区分。
- 训练输入中心化与特征中心化的差异同 [KMP] 附录 B。KM-E10 使用原空间均值已为 0 但非线性特征均值不全为 0 的数据。

## 复核

运行 `python docs/content-research/checks/kernel-methods.py`。脚本用标准库 `Fraction` 解正规方程、比较支持向量机分数与核主成分特征值。涉及 √2 的映射与投影另以浮点误差小于 10⁻¹² 核对。主推导用矩阵结合律及正定性逐步手检。

| 项目 | 方法与结果 |
| --- | --- |
| 主例 | 核线性方程得 α=(2/5,4/5)，预测 6/5、38/5。另解显式正规方程得到等价的多项式系数 (6/5,4/5,6/5)，两种预测相等，训练残差等于 λα。 |
| KM-E01 | 直接的二次核与显式三维映射逐项内积一致，Gram 对角 25、交叉 16。 |
| KM-E02 | c=(1,−1) 的二次型 −8，两特征值 6、−4，候选函数无效。 |
| KM-E03 | 用三个独立的已知方向相乘核对谱 (6,0,0)，平移后谱 (13/2,1/2,1/2)。 |
| KM-E04 | 枚举幂次乘积与两个因子的乘积，二点 Gram 为 [[85,−5],[−5,4]]，行列式 315。 |
| KM-E05 | λ=1 的 α=(23/51,5/51)、f(1)=4/3、训练残差 (23/51,5/51)。λ=2 时 α=(3/10,1/10)、残差 (3/5,1/5)、f(1)=6/5。 |
| KM-E06 | 训练平方误差和、验证预测、验证平方误差依次为 (4/5,6/5,81/400) 和 (5,3/4,0)。 |
| KM-E07 | 用间隔等式解 w=2/3、b=−1/3，校验分数 (−7/3,−1,1,3)、边界 1/2、单侧间隔 3/2 和支持样本 −1、2。 |
| KM-E08 | 从 yᵀKy 核对 27 的二次系数，α₁=α₂=2/27，两个自由支持样本回代的 b 均为 −7/9，f(0)=−7/9。 |
| KM-E09 | 铰链损失为 (0,3/4,2) 与 (1,1,1)，两档 C 的两目标分别为 (13/4,3)、(35/4,9)。 |
| KM-E10 | 行均值 (5/3,1,5/3)、总均值 13/9。逐项复算 Kc 与其行和，乘三个特征方向验证 4、2/3、0。训练坐标 (−√2,0,√2)。 |
| KM-E11 | 测试核向量 (−26,−20,46)/9，实际计算显式特征中心、单位方向及投影，核对 z=2 得 2√2、训练点 1 得 √2。 |
| KM-E12 | 直接用精确分数构造两个 RBF 矩阵并求解。预测 (255/992,65535/523264)，绝对误差 (7/992,65281/523264)。按给定验证点选 β=1。 |

## 待解决

- 页面引用的五个原始链接本机 HTTPS 都返回 200。核 PCA 原论文另有 [MPI-IS 条目](https://is.mpg.de/en/publications/730)，本轮网页预览返回 403，正文使用可直接打开的作者托管原始全文。
- 未发现图谱关系疑点。正文使用机器学习的监督任务和独立验证、线性代数的内积和特征值、最优化的一阶条件。SVM 的对偶方程随正文交代，核 PCA 正文从特征方差与矩阵计算起步，未把一般降维与流形学习当成先修。
