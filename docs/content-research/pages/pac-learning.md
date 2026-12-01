# PAC 学习（pac-learning）

- 阶段与范围。L5，学习理论与概率推断。使用统计学习理论和计算复杂性，聚焦二分类分布无关保证、VC 维与计算可行性。主推导把单调合取的线性扫描与样本预算结合起来。
- 共同核心。Shalev-Shwartz 与 Ben-David 的教材用统一量词定义保证，Cornell 从一致算法和有限样本连接到布尔规则，Princeton 用 VC 维连接可学习性与增长函数。Valiant 原文提供历史协议，其中正例与查询的形式有自己的设定。
- 主要差异。统计可学习性可以脱离求解时间来刻画；Cornell 和教材的计算部分要求检查数据及输出表示。有限类可直接按候选数取联合界，VC 方法控制样本上的增长而需要额外证明。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PA-S · Understanding Machine Learning](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/understanding-machine-learning-theory-algorithms.pdf) | 2026-11-30 | §3.1 Definition 3.1、§3.2.1 Definition 3.3、Remark 3.2、§4.2 Corollary 4.6、§5.1、§6.4、§8.1–8.2 |
| [PA-C · Cornell CS 6781 Lecture 2](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/02-consistency.pdf) | 2026-11-30 | §2.2 Examples from Boolean Logic 的 Monotone Conjunctions 算法 |
| [PA-F · Cornell CS 6781 Lecture 3](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf) | 2026-11-30 | §1 Definition 1.1、§2 Theorem 2.1、§3 单调合取例 |
| [PA-G · Cornell CS 6781 Lecture 4](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/04-pac2.pdf) | 2026-11-30 | §2 Definitions 2.4–2.5、§3 阈值和区间增长函数 |
| [PA-P · Princeton COS 511 Lecture 16](https://www.cs.princeton.edu/courses/archive/spring16/cos511/lec16.pdf) | 2026-11-30 | Theorem 2.1 的可学习性定理、Lemma 2.2 的增长上界 |
| [PA-V · A Theory of the Learnable](https://axon.cs.byu.edu/~martinez/classes/678/Papers/Valiant_Learnable.pdf) | 2026-11-30 | §2 A Learning Protocol for Boolean Functions，EXAMPLES 和 ORACLE |
| [Cornell CS 6781 课程索引](https://www.cs.cornell.edu/courses/cs6781/2020sp/) | 2026-11-30 | 讲义与课程时间表的 1/23、1/28、后续维数讲次 |
| [Utah VC Dimension and Learning](https://users.cs.utah.edu/~bhaskara/courses/theoryml/scribes/lecture5.pdf) | 2026-11-30 | 已打开讲义做备选，页面采用 Princeton 的引理定位 |
| [CMU 课程习题表](https://www.cs.cmu.edu/~venkatg/teaching/CStheory-infoage/ps6.pdf) | 2026-11-30 | 已打开以检查候选教学主题，未采用其中题目 |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/pac-learning.py`。用整数和有理数复算覆盖、打散和小总体风险；直接检查样本阈值前后，并对所有有放回训练序列作枚举。浮点用于对数和指数计算。

| 项目 | 结果 |
| --- | --- |
| 主例 | 5 位类有 32 个候选，放缩预算 148，幂式预算 144，143 与 144 的界分别约 0.020875、0.019831 |
| PAC-E01–E04 | 成功 7/8；独立全正确 729/4096，对照复制 3/4；三个预算 93、100、185；不可知 ERM 充分预算 289 |
| PAC-E05–E09 | 阈值五点标记 6 种，区间 16 种；合取三点打散；回收变量 2、4，测试预测 1、0；类内风险 1/2、类外示例为 0 |
| PAC-E10–E12 | 标记上界 56；有限域期望错误下界 729/2000；阈值回放的失效率 81/256、6561/65536 |

## 图谱关系

已核对统计学习理论、计算复杂性前置。图谱无直接后续，深度学习泛化仅作学习范围的衔接。本轮未发现须报告的疑似错误。
