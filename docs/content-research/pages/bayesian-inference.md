# Bayesian 推断审核记录

## 来源

- [BI1] MIT 18.05 Spring 2022 的 All Statistics Reading。2026-11-30（JST）实开合并讲义和课程阅读清单。核对 Class 11 的表格归一化，Class 13 的密度、似然和连续更新，Class 16b §2 的概率区间、分位点与等尾做法，Class 20 的频率学派区间对照。[完整阅读](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_statistics.pdf) [课程阅读清单](https://live.ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/classes-reading-and-in-class-materials/)
- [BI2] Johnson、Ott、Dogucu《Bayes Rules!》第 3 章。2026-11-30（JST）实开，核对 §3.1.1 Beta foundations 的形状和矩，§3.3 后验核、§3.4 The Beta-Binomial model 的参数更新及共轭定义。[Beta-Binomial](https://www.bayesrulesbook.com/chapter-3)
- [BI3] 同书第 8 章。2026-11-30（JST）实开，核对 §8.1 后验区间和 §8.3 Posterior prediction 的条件预测及式 (8.4) 的边缘化公式。[后验推断和预测](https://www.bayesrulesbook.com/chapter-8)
- [BI4] CMU 36-705，Sivaraman Balakrishnan 的 Lecture 16。2026-11-30（JST）实开讲义及课程目录。核对 Theorem 16.4 前后的后验风险与动作最优化，Theorem 16.5 的平方损失、紧接其后的绝对损失说明。[决策理论讲义](https://stat.cmu.edu/~siva/teaching/705/lec16.pdf) [课程目录](https://www.stat.cmu.edu/~siva/teaching/705/)
- [BI5] 《Bayes Rules!》第 4 章。2026-11-30（JST）实开，核对 §4.1 Different priors, different posteriors 和 §4.4 Sequential analysis: Evolving with data。[先验影响和顺序更新](https://www.bayesrulesbook.com/chapter-4.html)
- [BI6] Gelman 等《Bayesian Data Analysis》第 3 版。2026-11-30（JST）实开作者发布页和 PDF。核对 §6.3 Posterior predictive checking 中，用同一模型生成复制数据并与观察统计量对照的做法。[作者发布页](https://sites.stat.columbia.edu/gelman/book/?target=_blank) [教材 PDF](https://sites.stat.columbia.edu/gelman/book/BDA3.pdf)
- [BI7] Stan User’s Guide。2026-11-30（JST）实开 Finite Mixtures 的 Log sum of exponentials 小节，核对减最大对数权重以防下溢的代数恒等式。[Stan 文档](https://mc-stan.org/docs/stan-users-guide/finite-mixtures.html)

MIT、Bayes Rules! 与 CMU 三套独立教学实现都从先验和数据形成后验，再用后验处理实际问题。MIT 用离散表和连续密度解释归一化与区间，Bayes Rules! 用共轭更新、先验敏感性和预测解释后验，CMU 形式化给定数据后的损失最小化。BDA3 补充模型核查，Stan 只为对数权重的数值方法提供依据。

## 出处核对

- 密度或概率质量更新核对 [BI1] Classes 11、13。正文区分观察到一条有序序列与只观察成功总数。相同比例的似然给相同后验，但证据取决于所观察的事件。
- 共轭核及预测积分分别对应 [BI2] §3.4 和 [BI3] 式 (8.4)。主推导把 Beta 积分做递推，再自行比较两个共享同一未知参数的联合预测与均值插入的差值。纸卡例、所有参数和决策刻度均为项目原创。
- 可信区间核对 [BI1] Classes 16b、20 与 [BI3] §8.1。等尾要求端点以外各有一半的剩余质量，正文没有把给定模型下的后验质量当成抽样覆盖。
- 后验风险对应 [BI4] Theorems 16.4–16.5。正文给出平方损失展开、受限动作比较、二元不对称代价阈值和绝对损失的分段斜率。
- [BI5] §4.1、§4.4 支持先验敏感性和顺序更新设计。[BI6] §6.3 提供预测核查框架，BI-E10 只比较预先定义的全同事件与对应的复制数据分布。[BI7] 的平移公式用于 BI-E11 的有限归一化。

## 复核

运行 `python -X utf8 docs/content-research/checks/bayesian-inference.py`。使用标准库 `Fraction` 精确计算概率与风险。整数形状 Beta 积分用阶乘与展开多项式积分相互验证。对数归一化用 `math.fsum`，再与 60 位 `Decimal` 运算对照。

- 推导与例题。用 900 组正形状参数和非负观测数独立复算 Beta 归一化、一阶矩、二阶矩和差值。例题更新为 (5,4)，单次预测 5/9，两次都成功 1/3，固定均值相乘 25/81，差 2/81。
- BI-E01。似然为 3/16、1/4、3/16，未归一化权重为 3/32、1/12、1/32。证据 5/24，归一化后 9/20、2/5、3/20。
- BI-E02。证据 3/10，后验密度系数 20，左右两半的概率分别为 3/16 和 13/16。
- BI-E03。顺序更新 (4,5) 后得 (6,6)，和一次合并一致。
- BI-E04。四项质量 4/35、9/35、12/35、2/7，总和 1，期望 9/5。对每一项用独立积分重算。
- BI-E05。模型证据 9/64、3/10，权重 15/47、32/47。改成同一指定顺序后权重相同。
- BI-E06。给定区间 3/4 的质量，等尾两端的分布函数值 1/8、7/8。以端点的精确平方核对两个尾概率。
- BI-E07。均值 15/4，二阶矩 69/4，最优实数动作风险 51/16。受限动作风险依序 43/4、13/4、33/4。
- BI-E08。阈值 2/9。给定后验下，复查风险 10/7，通过风险 2。
- BI-E09。两组实验均值差分别 3/40、15/308。核对两先验、两样本量对应的四个后验均值。
- BI-E10。两端各 1/7，总质量 2/7，固定均值模型两端质量 1/8。
- BI-E11。直接指数化三个权重均为 0。稳定归一化到六位为 0.705385、0.259496、0.035119，统一加 1200 后输出不变，与高精度结果逐项差小于 10⁻¹⁵。
- BI-E12。绝对损失分段斜率 −1、−1/5、3/5、1，动作 2 的风险为 2。平方损失取均值 12/5。

## 待解决

- 本页所列出处均已核验，待维护者抽查。
- 图谱未见须报告的关系疑点。本页使用概率建模的同参条件模型与测度与积分的期望和密度，不引入变分近似、采样算法或不确定性量化的额外前置。
