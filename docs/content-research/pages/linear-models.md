# 线性模型｜linear-models

## 来源

以下一手内容均于 2026-11-30（JST）在本轮实际打开。Stanford CS229、ISLP 教材实验和《Dive into Deep Learning》是三套独立教学实现。另核对 scikit-learn 用户指南中的模型定义和实现约定。

| 来源 | 核对位置与侧重 |
| --- | --- |
| [LMS] Stanford CS229 [Lecture Notes](https://cs229.stanford.edu/main_notes.pdf) | 第 1 章与 §1.2 用设计矩阵和平方目标推到正规方程，§2.1 从 Bernoulli 似然推导逻辑回归，§3.2 给出构造 GLM 的框架。讲义将最小二乘与逻辑回归放在统一概率视角中。 |
| [LMI] 《An Introduction to Statistical Learning with Applications in Python》[教材实验目录](https://islp.readthedocs.io/en/latest/) | [Linear Regression](https://islp.readthedocs.io/en/latest/labs/Ch03-linreg-lab.html) 以模型矩阵添加原变量的平方变换，[Logistic Regression, LDA, QDA, and KNN](https://islp.readthedocs.io/en/latest/labs/Ch04-classification-lab.html) 中的 Logistic Regression 小节对比训练与留出的预测，[Linear Models and Regularization Methods](https://islp.readthedocs.io/en/latest/labs/Ch06-varselect-lab.html) 用 Ridge Regression、标准化和交叉验证操练选择惩罚。 |
| [LMD] 《Dive into Deep Learning》[§2.7 Weight Decay](https://d2l.ai/chapter_linear-regression/weight-decay.html) | 另开 [§2.1 Linear Regression](https://d2l.ai/chapter_linear-regression/linear-regression.html)、[§3.1 Softmax Regression](https://d2l.ai/chapter_linear-classification/softmax-regression.html)。由最小二乘、权重惩罚进入分类损失，§2.7.3.1 用中心化求岭解，§3.1.3 对比判错率与置信程度。 |
| [LMC] scikit-learn [用户指南 Linear Models](https://scikit-learn.org/stable/modules/linear_model.html) | §§1.1.1、1.1.2、1.1.11、1.1.12 分别核对最小二乘、岭、二元概率与 GLM 逆链接。指南强调响应可取值的范围，并以计数选择泊松分布和对数链接。 |

共同核心是先构造线性预测量，再按响应选择损失、预测变换和检验方法。Stanford 把推导作为主线，ISLP 以预处理与留出对照组织实验，D2L 把基础模型接到训练实现。本文采用平方和与不惩罚截距的明确约定，并补入小型泊松实例。一般指数族推导、迭代重加权最小二乘、统计推断和专门求解器超出本页范围。

## 出处核对

- “设计矩阵与线性预测量”核对 [LMS] 第 1 章的假设形式及 §1.2 各行样本、矩阵正规方程。非线性特征的误区另核对 [LMI] 的 Non-linear Transformations of the Predictors，该段在回归矩阵中直接使用平方变换。
- “最小二乘与岭回归”核对 [LMC] §1.1.1 与 §1.1.2.1 中的平方误差和系数范数惩罚。§1.1.2.4 对照选择超参数的环节，本页用固定验证集，未使用该节默认的留一交叉验证。
- “二元逻辑回归与对数胜算”核对 [LMS] §2.1 的 sigmoid、Bernoulli 似然及逐样本更新。分数、概率与阈值的误区对照 [LMC] §1.1.11 中的 GLM 特例及 §1.1.11.1 的二元公式。
- “广义线性模型与链接函数”核对 [LMC] §1.1.12 的逆链接和响应范围。§1.1.12.1 的 Practical considerations 明确给出泊松对数链接的逆函数。另对照 [LMS] §3.2 用高斯和 Bernoulli 构造 GLM 的部分。计数取整的误区据此区分单次响应与条件均值。
- 岭回归推导、三点例题和特征重复的误区核对 [LMD] §2.7.1.1、§2.7.3.1。原文使用平均平方损失的约定，解的矩阵含 nλI。本文采用平方和的约定，线性系统中使用 λI，截距消元证明与数字均为本页独立编写。

## 复核

运行 `python -X utf8 docs/content-research/checks/linear-models.py`。方程、分数、概率乘积和均方误差用有理数核对。指数和对数用 Python 标准库计算，逻辑导数再用中心差分对照。

| 项目 | 复核结果 |
| --- | --- |
| 主讲 | 均值 7/3 与 10/3，两个中心化内积为 14/3 与 26/3。原尺度 b=3/10、w=13/10，x=3 预测 21/5。残差和为 0，特征与残差内积为 13/5。误差 301/50 与惩罚 169/50 相加为 47/5。λ=0 时 b=−1、w=13/7。 |
| LM-E01 | 两行三列的矩阵乘参数，得 6、12。 |
| LM-E02 | 截距 4、斜率 3/4。残差为 3/2、−3、3/2，两项正交检查均为 0，平方和 27/2。 |
| LM-E03 | 未惩罚解满足系数和为 2。正惩罚矩阵为两行 (4,2)、(2,4)，右端 (4,4)。解各为 2/3，误差 8/9、惩罚 16/9、目标 8/3。 |
| LM-E04 | 胜算 1/4、1/2、1、2、4，概率 1/5、1/3、1/2、2/3、4/5。两个阈值分别判 1、2、3 和 3 为正类。 |
| LM-E05 | p=3/4。标签 1 和 0 的损失为 ln(4/3)、ln 4，导数 −1/4、3/4。中心差分一致，绝对分数 1000 的两条错分样本均给损失 1000。 |
| LM-E06 | 梯度为 (−1/6,−1/2)，更新为 (1/12,1/4)，新得分 −1/6、1/12、7/12。损失约由 0.693147 降到 0.569685。 |
| LM-E07 | 计数均值 2、6、18，二元正类概率 6/7。负分数用对数逆链接仍给正均值。 |
| LM-E08 | 计数总和为 8，最优均值为 2，得分 ln 2。负对数似然比均值 1 时减少约 1.5452。 |
| LM-E09 | 两个平均损失为 ln(15/8)/2 和 ln(85/64)/2。沿分离方向增大权重使它下降。加入冲突观测后，对多组正权重验证平均损失至少为 w/5，正文另证该下界。 |
| LM-E10 | 两个预测仍为 −2、7，惩罚从 18 变成 9/50。 |
| LM-E11 | 三个训练误差 0、2/3、3/2，验证误差 4、0、1。验证选 λ=2，同次拟合对测试点给误差 0。 |
| LM-E12 | 准确率都为 4/4，分配给真实标签的概率乘积是 189/625、14641/160000，A 的平均对数损失更小。 |
| 项目 | 固定 λ=2 后预测 −3、4，两个新点的均方误差 0。 |

## 待解决

- 正文无待核验来源。候选旧 [Stanford 单卷地址](https://cs229.stanford.edu/notes2022fall/cs229-notes1.pdf)返回 404，同一课程以已打开的总讲义替换。Penn State 的 [STAT 462 GLM](https://online.stat.psu.edu/stat462/node/211/)、[STAT 504 Lesson06](https://online.stat.psu.edu/stat504/Lesson06)、[STAT 504 Lesson09](https://online.stat.psu.edu/stat504/Lesson09) 及 [lesson/6](https://online.stat.psu.edu/stat504/lesson/6)、[lesson/9](https://online.stat.psu.edu/stat504/lesson/9) 返回 502 或超时，未引用。
- 比较时还打开了 [ISL 作者网站](https://www.statlearning.com/)、[R 第二版资源页](https://www.statlearning.com/resources-second-edition)、[Springer 第二版目录](https://link.springer.com/book/10.1007/978-1-0716-1418-1) 及 [Linear Regression](https://link.springer.com/chapter/10.1007/978-1-0716-1418-1_3)、[Classification](https://link.springer.com/chapter/10.1007/978-1-0716-1418-1_4)、[Linear Model Selection and Regularization](https://link.springer.com/chapter/10.1007/978-1-0716-1418-1_6) 的章节预览。作者的 [R 版下载入口](https://hastie.su.domains/ISLR2/ISLRv2_corrected_June_2023.pdf.download.html)出现安全检查，尝试 [直达 PDF](https://hastie.su.domains/ISLR2/ISLRv2_corrected_June_2023.pdf)亦无法读取。正文因此选用可直接核对的 Python 版实验。
- 未发现图谱疑点。机器学习与线性代数支持入口技能，模型推导仅用代数、线性系统和逐步给出的一元求导。此节点无直接后续，正文提到神经网络和统计学习作为应用场景。
