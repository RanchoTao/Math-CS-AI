# 概率图模型审核记录

本页为 L4 标准 v2 草稿。例子、题目和抽样试验的概率表由本项目编写，有限因子运算和排序代价分别验收。

## 来源

2026-11-30（东京）打开原文。三套独立课程实现是 Stanford CS228、MIT 6.438 与 CMU 10-708。三套均从图所表达的局部分解出发，继而用边缘化与证据回答查询。Stanford 将条件独立的读图规则与有向、无向模型并排，MIT 画出因子的作用域并按消元步骤解释表大小，CMU 从先验与诊断查询转到证据因子和图消元。正文以离散小表串起这些共同核心，暂不展开学习和近似算法家族。

- [PG-SB] Stanford CS228 作者讲义。核对 Formal definition 的每节点条件表、Independencies described by directed graphs 的三类路径、活跃路径条件、I(G) 包含于 I(p) 及多余边反例。[Bayesian networks](https://kuleshov.github.io/cs228-notes/representation/directed/)
- [PG-SM] 同课程作者讲义。核对 Formal definition 的团势乘积和 Z、Independencies in Markov Random Fields 的分隔规则。正文只使用图保证独立或有具体数值反例的结论。[Markov random fields](https://kuleshov.github.io/cs228-notes/representation/undirected/)
- [PG-C] CMU 10-708。核对 Inference Problems 的后验任务，Variable Elimination Algorithm 的求和乘积、证据指示函数和归一化，以及 Elimination Ordering 星状例子对次序的分析。原文单列图的方向与证据影响方向的区别。[Lecture 4: Exact Inference](https://www.cs.cmu.edu/~epxing/Class/10708-19/notes/lecture-04/)
- [PG-MF] MIT 6.438。核对第 4 讲开头两类分解、§4.1 Factor graphs、Figure 1 的二部图与 §4.2.1 从团势转换的说明。[Lecture 4 PDF](https://ocw.mit.edu/courses/6-438-algorithms-for-inference-fall-2014/3e3e9934d12e3537b4e9b46b53cd5bf1_MIT6_438F14_Lec4.pdf)
- [PG-ME] MIT 6.438。核对第 7 讲开头后验与最大后验的差别、§7.1 例子中的局部求和、两种消元次序、给定 x₃ 取值与末端归一化、§7.2 Algorithm 1 和复杂度、§7.3 Reconstituted Graph。[Lecture 7 PDF](https://ocw.mit.edu/courses/6-438-algorithms-for-inference-fall-2014/bdd8037261f666e8971a6af984146877_MIT6_438F14_Lec7.pdf)
- 核查定位的其余网页包括 Stanford 讲义索引、Stanford 消元讲义中的算法条目与 Introducing evidence、CMU 第 2 讲中的 Bayesian Network: Factorization Theorem、MIT 课程讲义目录和两份 PDF 的下载页。[Stanford 目录](https://kuleshov.github.io/cs228-notes/) · [Stanford 消元讲义](https://kuleshov.github.io/cs228-notes/inference/ve/) · [CMU 第 2 讲](https://www.cs.cmu.edu/~epxing/Class/10708-19/notes/lecture-02/) · [MIT 讲义目录](https://ocw.mit.edu/courses/6-438-algorithms-for-inference-fall-2014/pages/lecture-notes/) · [MIT 第 4 讲下载页](https://ocw.mit.edu/courses/6-438-algorithms-for-inference-fall-2014/resources/mit6_438f14_lec4/) · [MIT 第 7 讲下载页](https://ocw.mit.edu/courses/6-438-algorithms-for-inference-fall-2014/resources/mit6_438f14_lec7/)

## 出处核对

- 五条定义分别依 [PG-SB] 的条件表和活跃路径、[PG-SM] 的归一化势、[PG-MF] 的作用域二部图、[PG-ME] 的消元算法。例子复用 [PG-C] 的证据与归一化方法，链和表为本项目构造。
- 主推导把 [PG-ME] §7.1 的实例移项写为单步不变量，并明确正分母与未归一化因子。计算代价的题目统一计量求和前乘积的条目数。
- 四个误区分别检查碰撞点后代、图允许额外独立、势表归一化与消元成本。图上非分离只意味着图不保证对应独立，因果解释需另立假设。

## 复核

直接运行 `python -X utf8 docs/content-research/checks/graphical-models.py`。用标准库 Fraction 保持精确，逐项枚举作为因子消元的独立口径。拒绝抽样使用固定种子的有理概率抽签，给标准误注明实际保留数量。

| 项目 | 已复核结果 |
| --- | --- |
| 主例 | m_C=(7/20,13/20)，m_B=(17/40,23/40)。权重 17/60、23/120，证据质量 19/40，后验 34/57、23/57。 |
| PGM-E01 | 四因子 1/3、1/4、1/5、1/4，联合 1/240。 |
| PGM-E02 | 联合 13/40，边缘乘积 1/4，给定 B=1 的联合 3/5。 |
| PGM-E03 | 碰撞证据 11/20，X=1 后验 7/11，给定 Y 后依次 3/4、4/7；消掉证据时两组均为 1/2。 |
| PGM-E04 | 后代证据行 7/20、11/20、11/20、13/20；两个后验 11/18、13/24。 |
| PGM-E05 | Z=36，P(111)=1/3，P(A=1)=2/3。 |
| PGM-E06 | 给定 B=1 的边缘 6/7、2/3，联合 4/7，四个配置逐一验证乘积。 |
| PGM-E07 | 因子图 4 条边，Z=24，P(111)=1/4。 |
| PGM-E08 | 两顺序乘积表条目 (4,4) 与 (8,4)，均与穷举后验 23/57 相同。 |
| PGM-E09 | 星形中心先消和后消时，峰值表为 32 与 4，后验均为 1/2。 |
| PGM-E10 | 零权重触发 ValueError，正权重为 1/40、3/40 并归一化至 1/4、3/4。 |
| PGM-E11 | 联合最可能为 (1,0)，边缘质量 (17/30,13/30)，取 X=0。 |
| PGM-E12 | 稀有证据 1/10，目标后验 23/57，期望接受 100、1,000；两种子实际各接受 97、100 和 1,016、1,014。脚本打印对应频率与标准误。 |
| 项目基线 | 三组证据下的全部九种次序与全表枚举逐项相合。零证据权重的边界由 PGM-E10 单独复核。 |

## 待解决

- 本轮所引位置全部核验，无待核验项。必要前置为概率建模与图论，直接后续是因果推断。未发现需报告的图谱关系疑点。
