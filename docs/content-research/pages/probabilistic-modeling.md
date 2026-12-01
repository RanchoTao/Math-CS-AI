# 概率建模审核记录

图谱节点 `probabilistic-modeling`，L3，类型 `course`。页面是 v2 草稿。

## 来源

以下八个正式页面地址均于 2026-11-30（JST）打开或跨日重开，并核对所列正文。直接 HTTPS GET 均返回 200。

- [PM1] UC Berkeley Prob 140 `Maximum Likelihood`。核对 `The Likelihood Function`、`The Log Likelihood Function` 及 `MLE of p Based on a Bernoulli (p) Sample` 的有序伯努利数据、概率质量与去掉组合因子的理由。<https://data140.org/fa18/textbook/chapters/Chapter_20/01_Maximum_Likelihood>
- [PM2] Tommi Jaakkola，MIT OCW 6.867 `Machine Learning`，Fall 2006 第 15 讲。核对第 1 页 `Basic mixture model` 的式 (1)–(2)，以及 `Collaborative filtering` 第 3–4 页的式 (7)–(8) 与每位用户共享一个评分状态的说明。<https://ocw.mit.edu/courses/6-867-machine-learning-fall-2006/a5a5b7b5a8c2eb7d7d23eac5c7f3a9af_lec15.pdf>
- [PM3] Stanford CS229 讲义 Part II `Generative Learning Algorithms`。核对 §2 `Naive Bayes` 中先写类别条件独立再用乘积化条件分布的段落。<https://cs229.stanford.edu/notes2021fall/cs229-notes2.pdf>
- [PM4] UC Berkeley Data 140 §22.3 `Variance by Conditioning`。核对 §22.3.1 `Decomposition of Variance` 的交叉项消去和两个方差项。<https://data140.org/textbook/content/chapter-22/variance-by-conditioning/>
- [PM5] scikit-learn User Guide `Metrics and scoring`。核对 §3.4.4.12 `Log loss` 的二分类公式与 §3.4.4.18 `Brier score loss` 对二分类的均方差约定。<https://scikit-learn.org/stable/modules/model_evaluation.html>
- [PM6] scikit-learn User Guide `Probability calibration`。核对 §1.16.1 `Calibration curves` 中按预测值分箱、画平均概率与正例频率的定义，也核对前面关于布里尔分数与校准不可直接等同的说明。<https://scikit-learn.org/stable/modules/calibration.html>
- [PM7] Stanford CS229 讲义 Part IX `The EM algorithm`。核对 §2 开头关于潜变量参数估计的说明及式 (5) 的观测对数似然求和。正文只使用该求和。<https://cs229.stanford.edu/notes2021fall/cs229-notes8.pdf>
- [PM8] UC Berkeley Data 140 §22.4 `Examples`。核对 §22.4.1 `Mixture of Two Distributions` 的指示变量选择、混合均值和方差。<https://data140.org/textbook/content/chapter-22/examples/>

## 成熟实现比较

- Berkeley Prob/Data 140 从统计样本的质量或密度引出似然，并用指示变量选择混合分布、条件化方差来分析预测量。这里采用它对观测协议和实际记录的区分。
- MIT 6.867 从多个潜在类型产生相同观测出发，展示如何在数据单位内共享一个潜状态。第 15 讲的按用户共享和按记录独立的对照启发了本页的成组试验。
- Stanford CS229 把条件独立作为减少联合分布参数的显式假设，在潜变量部分说明边缘化后所得的观测似然。这里取概率因子分解和边缘求和，优化算法留给后续学习。
- 重叠核心是指定观测与潜状态、写出条件分布、沿独立性分解并消去不可见状态。MIT 强调混合的分组层级，Stanford 强调模型表达与估计，Berkeley 侧重统计量和方差。留出评分与校准用于复核建模结果，指标定义另以官方文档佐证。

## 出处核对

| 部件 | 原文位置与核对结果 |
| --- | --- |
| 定义「观测数据似然」 | [PM1] `The Likelihood Function` 明确取数据已经给定时的联合密度，Bernoulli 小节给出同一解释下的联合概率质量。|
| 定义「条件独立」 | [PM3] §2 的 `naive Bayes assumption` 段明确分别给出条件独立和边缘独立公式，并在后续链式分解中得到条件乘积。|
| 定义「有限混合模型」 | [PM2] `Basic mixture model` 式 (1)–(2) 明确分量加权与未知标签求和，式 (8) 前的用户评分状态说明了组级共享，[PM8] §22.4.1 独立佐证。|
| 定义「给定模型的预测分布」 | [PM2] `Collaborative filtering` 式 (8) 及前文固定每组的潜状态。正文用同一个有限模型按已有观测条件化，从全概率公式得预测；新组保持原权重是独立抽样的直接结论。|
| 推导 | [PM2] `Collaborative filtering` 式 (8) 对所有同组记录共享潜状态。正文原创的伯努利协方差推导先求条件乘积及边缘概率，再作展开，不使用讲义的推荐数据。|
| 课内例子 | [PM2] 式 (2)、式 (8) 的建模策略与正文一致。质检盒的观测单位、参数及所有计算均为原创。|
| 条件独立推出边缘独立的误区 | [PM3] §2 在朴素贝叶斯条件独立假设后明确对照有条件与无条件的不同命题，正文数值反例可复算。|
| 把似然当参数概率的误区 | [PM1] 在 `The Likelihood Function` 固定观测、改变参数，后续 Bernoulli 小节给出明确式子。|
| 用最可能状态代替求和的误区 | [PM2] 式 (2) 及其后说明对未知分量求加权和，[PM7] 式 (5) 也使用完整状态求和。|
| 总均值相同表示校准的误区 | [PM6] §1.16.1 的校准图要求比较各档概率均值和频率，正文分档反例可复算。|

## 复核

在仓库根目录运行 `python docs/content-research/checks/probabilistic-modeling.py`。标准库脚本独立枚举离散事件，用 `Fraction` 复核有理数并计算必要的浮点对数，打印课内例子、每道题和项目样本的结果。

- 推导：直接从四种联合事件计算协方差，与闭式 `π(1−π)(q₁−q₀)²` 在 125 组有理网格参数上相等，包含权重或成功率端点。一般结论由正文代数推导给出。
- 课内例子：单件通过 `3/8`，两件均通过 `3/16`，两个单件率相乘为 `9/64`，协方差 `3/64`。先条件化状态和直接除联合概率两种算法均给第二件 `1/2`，状态 1 的条件概率也为 `1/2`。
- PM-E01：逐项乘积得 `1/16、27/256`，似然比 `27/16`。
- PM-E02：枚举全部二元序列，恰有四条成功次数是三，汇总得 `1/4、27/64`，似然比仍为 `27/16`。
- PM-E03：按状态得到 `1/24、1/8`，联合 `1/6`，状态条件概率 `3/4`。边缘 `5/12、1/3` 相乘为 `5/36`。
- PM-E04：边缘 `1/4`；共享状态的两个成功、至少一个成功分别为 `3/16、5/16`，独立重抽分别为 `1/16、7/16`。
- PM-E05：两种补全为 `4/25、17/50`，求和还原观测似然 `1/2`。
- PM-E06：直接混合二项式与有序结果枚举一致。两种质量分别为 `(1/3,1/3,1/3)` 与 `(1/4,1/2,1/4)`，成功次数均值均为 1。
- PM-E07：直接指数在该运行环境中为零。最大值移位得 `−999.873071988957`，与 `log1p` 复算一致，交换、整体平移与各分量都无法产生该观测的边界案例通过。
- PM-E08：两模型的单条 0/1 分布完全相同，两次联合成功分别为 `1/4、5/16`。遍历四种两次结果核对分量换标不变性。
- PM-E09：用 0、1 的概率质量直接求得方差 `6/25`，分量内 `3/20`，分量间 `9/100`，相加一致。
- PM-E10：布里尔分数 A `141/1600`、B `1/4`；A 实际标签的概率乘积 `63/250`，负对数平均 `0.344581547868`，B 为 `0.693147180560`。
- PM-E11：对计数和预测联合分布逐项汇总，A `1.386294361120`、B `1.341939778124`，差 `0.044354582996`。整数乘积比较独立确认符号为正。
- PM-E12：整体预测与频率均为 `1/2`，低、高两档的预测减实际频率分别为 `−1/5、1/5`。
- 项目抽查：两种机制各 200 批，训练 150、测试 50，编号互斥。种子 29 的共享机制测试频数 `[17,5,6,22]`，独立、共享模型的成组损失约 `1.386294、1.240119`。种子 37 的独立机制测试频数 `[10,10,19,11]`，对应损失约 `1.386294、1.387343`。只取首记录后两套数据的两模型评分差的绝对值约为 `0.00641、0.00720`。这些数值属于固定样本的示范。

## 阶段、边界与待解决

- 图谱必要前置为 `probability` 和 `mathematical-statistics`。直接后续包含概率图模型、Bayesian 推断与采用概率建模的 NLP 和生成类节点。状态条件概率使用已给参数的基本条件化，组级预测方差也固定参数。未发现图谱关系疑点。
- 无待核验页面条目。2026-11-29（JST）补充打开过 MIT Press 的 Murphy 图书介绍作为候选定位，正式引用采用有实际章节定位的三个课程体系及评分文档。<https://mitpress.mit.edu/9780262046824/probabilistic-machine-learning/>
- 页面保持 `draft`，由维护者完成合并前的人工核验。
