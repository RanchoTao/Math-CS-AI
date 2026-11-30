# 同调代数（homological-algebra）

- 阶段与范围。L5，代数与结构。只使用模论和范畴论的先修工具，以整数及有限域例子解释复形、连接同态与导出函子。
- 三套实现。Stacks Project 在阿贝尔范畴定义复形，并在模范畴给出 Ext 与 Tor 的自由分解算法；MIT 18.905 以空间对为起点，显式用代表元构造连接同态；Baptiste Rognerud 的课程用范畴、复形、投射分解、Ext 与 Tor 串起抽象化。共同核心是由复形计算同调、通过长列追踪正合性，并利用分解计算导出函子。
- 主要差异。MIT 更多用拓扑对验证结论，Stacks 分散在复形与交换代数各节，Rognerud 继续讲 Yoneda 的 Ext 和谱序列。本页重点保留模的代表元算法与有限例子，避免提前引入导出范畴的局部化和谱序列。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [HAL-C · Stacks Project Complexes](https://stacks.math.columbia.edu/tag/010V) | 2026-11-30 | §12.13 的链与上链复形、链同伦、同调作用，Definition 12.13.2、12.13.4 与 Lemma 12.13.5、12.13.6 |
| [HAL-M · MIT 18.905 Lecture 9](https://ocw.mit.edu/courses/18-905-algebraic-topology-i-fall-2016/59a5307eef174c76ba863984d5dc452b_MIT18_905F16_lec9.pdf) | 2026-11-30 | 连接同态的提升、微分、取原像，Theorem 9.1 和证明 |
| [HAL-E · Stacks Project Ext groups](https://stacks.math.columbia.edu/tag/00LO) | 2026-11-30 | Lemma 10.71.1、Definition 10.71.2、Lemmas 10.71.4、10.71.5、10.71.7，及 Hom 上链复形与 Ext 定义 |
| [HAL-T · Stacks Project Tor groups and flatness](https://stacks.math.columbia.edu/tag/00LY) | 2026-11-30 | §10.75 开头用分解及张量积定义 Tor，Lemmas 10.75.1、10.75.2 |
| [HAL-R · Baptiste Rognerud Homological Algebra](https://webusers.imj-prg.fr/~baptiste.rognerud/homologicalalgebra2023-en.html) | 2026-11-30 | 正文 Outline 的链复形、派生函子、Yoneda Ext，Contents of the course 的投射分解 |
| [Stacks Project Homotopy and the shift functor](https://stacks.math.columbia.edu/tag/0119) | 2026-11-30 | Lemma 12.14.4–12.14.6，交叉核对逐度分裂和连接映射；正文采用 MIT 的构造 |
| [Cambridge University Press · Weibel, Chain Complexes](https://www.cambridge.org/core/books/abs/an-introduction-to-homological-algebra/chain-complexes/12B1F4A95B57070EC94326C5098D53F1) | 2026-11-30 | 出版方实际公开的章节题名和卷目录；未用目录作为公式或证明的定位 |
| [University of Rochester 托管的 Weibel 目次](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/weibel-homv2.pdf) | 2026-11-30 | 只用来核对长正合列、链同伦、投射分解和 Tor/Ext 在全书中的先后，未写入页面引用 |

## 待核验

本页没有采用待核验条目。Weibel 的出版社页面核对范围限于公开书目信息，正文中未以该页作为数学结论的一手定位。

## 复核

在仓库根目录运行 `python docs/content-research/checks/homological-algebra.py`。对整数链图使用精确运算，对有限群枚举核、像、商类和截面候选。证明题的普遍结论由页内论证给出；脚本核对其中的具体矩阵、同伦与数值。

| 项目 | 结果 |
| --- | --- |
| 主例 | δ(1)=6，度 1 同调为零，度 0 为 ℤ/6 |
| HAL-E01–E03 | 整数链相邻复合零，度 1、0 的阶为 3、2；𝔽₂ 链同调阶依次 1、2、1；张量后的最左非零项失去单射 |
| HAL-E04–E07 | 方块交换，核 {0,2,4}、像 {0,5}；同伦两度都是乘 8；恒等复形可收缩；整数矩阵 δ(2,−1)=(3,−3)，余核循环且为 6 阶 |
| HAL-E08–E10 | Tor 的核及余核阶 6、Ext 的核及余核阶 4；提升系数 (3,2)，Ext¹ 反变映射送 [1] 到 [2] |
| HAL-E11–E12 | ℤ/9 中三个截面候选均不能被 3 消去；张量后的连接同态乘 2，核及余核阶 2 |

## 图谱关系

本轮未发现须报告的疑似错误。后续范围按简报列出的导出范畴、高级代数拓扑及算术几何说明。
