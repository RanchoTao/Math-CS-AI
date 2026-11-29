# 随机算法｜randomized-algorithms

## 来源

下列地址均在 2026-11-30（JST）打开并核对正文。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Stanford CS265/CME309 | [RA-S Lecture 2](https://web.stanford.edu/class/cs265/Lectures/Lecture2/l2.pdf)。先在最小割例子里看多次独立运行，再用指示变量求快排的平均比较次数。 |
| MIT 6.856 | [课程入口](https://courses.csail.mit.edu/6.856/current/)及 [RA-M Lecture 1](https://courses.csail.mit.edu/6.856/current/Notes/n01-intro.html)。围绕算法运行中加入随机性、期望线性性和两类正确性保证组织内容。 |
| UT Austin CS 388R，Fall 2019，Eric Price | [RA-U Lecture 1](https://www.cs.utexas.edu/~ecprice/courses/randomized/fa19/notes/lec1.pdf)。先说明随机性的作用和类型，再用快排的对元素分析建立期望。 |
| Jeffrey Scott Vitter | [RA-V Random Sampling with a Reservoir](https://ittc.ku.edu/~jsv/Papers/Vit85.Reservoir.pdf)。以储样和跳过更多记录的问题为切入，第 2 节给出本页采用的 Algorithm R。 |
| Pat Morin | [RA-T Open Data Structures](https://opendatastructures.org/ods-python/7_2_Treap_Randomized_Binary.html)。固定键值、随机优先级，与乱序插入的普通二叉查找树对照。 |

三门课程共同强调对固定输入指定内部随机性、区分期望与最坏情况，以及通过比较事件分析快排。Stanford 给出可重复试验的失败上界，MIT 强调分类和证明方法，UT Austin 从随机性为何有用引入成对分析。Vitter 和 Morin 给出两类短小的应用，分别用逐步不变量和随机次序解释概率。章节没有把课程各自的专题列成必学内容。

## 出处核对

- 随机输入与内部随机性阅读 [RA-M] Basic methodologies，Las Vegas 与 Monte Carlo 的区别阅读同一讲末的 Monte Carlo vs. Las Vegas，并同 [RA-U] Types of randomized algorithms 对照。
- 指示变量求和阅读 [RA-S] Linearity of Expectation。配对先后、式子与最终 O(n log n) 的推导逐项对照 [RA-S] §3 Analysis of Quicksort with a Random Pivot、Algorithm 2、Theorem 3.1 证明及 [RA-U] §2 Quick Sort。主例排列与比较次数由本页编写。
- [RA-S] §3 之前的 Karger 重复运行段明确把独立失败概率连乘。错误筛选、任意输入集的并集界和两两独立反例由本页编写。
- [RA-V] §2 Reservoir Algorithms 核对 Algorithm R 的第 t+1 条记录进入容量 n 的概率 n/(t+1)。本页用 n=1 并显式枚举各条记录事件。
- [RA-T] §7.2 Treap: A Randomized Binary Search Tree 及 Lemma 7.2 核对键在搜索路径上当且仅当它在相应区间有最早优先级。本页从普通插入树独立穷举。
- Markov、Chebyshev 使用图谱前置概率论中相应不等式。所有题设、测试夹具、种子、阈值和复算由本页编写。

## 复核

运行 `python -X utf8 docs/content-research/checks/randomized-algorithms.py`。标准库 Fraction、全排列、有限随机选择树与两种独立过程核对精确值。脚本另外运行随机试验并打印均值与尾频，区分它们和精确分布。

| 项目 | 实跑结果 |
| --- | --- |
| 主例 | 给定次序花费 7 次比较。枚举 120 个优先级次序得到均值 37/5，频次为 6→40、7→32、8→24、9→8、10→16。 |
| RA-E01 | 指定两对概率 2/5、1，和 7/5。穷举 5040 个次序并逐对核对 21 个事件。 |
| RA-E02 | 24 个次序的均值 29/6，最小 4、最大 6，两个例子的计数一致。 |
| RA-E03 | 模 7 根为 1、6，单轮误收 2/7，三轮 8/343。 |
| RA-E04 | 期望尝试数 4，六次全失败 729/4096。 |
| RA-E05 | 均值 3，真实尾概率 1/4，Markov 上界 1/2。 |
| RA-E06 | 均值 1/5、方差 4/625、Chebyshev 上界 4/25。精确二项尾概率约 0.02110976。 |
| RA-E07 | 首个充分的重复数 13，相邻两个并集上界 5/256、5/512。 |
| RA-E08 | 四个等概率三元组，各对边缘独立，全零概率 1/4，和的均值 3/2、方差 3/4。 |
| RA-E09 | 给定抽签输出 G9。120 条选择路径各样本恰命中 24 次。 |
| RA-E10 | 第四小键 6，先后用枢轴 4 和 7，共比较 7 次。 |
| RA-E11 | 穷举 720 个次序得比较次数 8 至 15 次、均值 103/10。已排序输入固定首枢轴需要 15 次，随机枢轴至少比较 13 次的精确概率为 2/15。种子 7、29 各 720 轮的均值约 10.219444、10.337500。 |
| RA-E12 | 键 3 的四个严格祖先事件的概率为 1/3、1/2、1/2、1/3，树路径平均含 8/3 个节点和 5/3 条边。 |

## 待解决

- 正文无待核验项。本轮通过大学、作者及教材原网页核对。
- 未发现图谱关系疑点。算法设计和概率论分别提供比较算法与概率估计，直接后续流式算法承接抽样与空间约束。本页未更改任何关系。
