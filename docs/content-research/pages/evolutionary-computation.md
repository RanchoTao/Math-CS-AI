# 进化计算审核记录

## 来源

2026-11-30（东京时间）实读 Eiben–Smith、Sean Luke、KU Leuven 与 EPFL 四套教学实现。共同核心为表示、评价、变异或重组、父代选择和替换。Eiben–Smith 给算法组成的统一框架；Luke 以具体伪代码介绍位串、选择和进化策略；KU Leuven 将探索、群体管理和多目标分开并以编程检验；EPFL 将遗传算法和进化策略并列，再推进到进阶主题。本页用可整数枚举的目标和实向量样例覆盖共同范围，不依赖生物数据或具体研究系统。

- [EC-V] Eiben–Smith 作者试读章节，核对 §2.2、§2.3.1–2.3.7 的表示、适应度、选择、变异/重组、替换和初始条件。2026-11-30。[样章 PDF](https://www.cs.vu.nl/~gusz/ecbook/Eiben-Smith-Intro2EC-Ch2.pdf)
- [EC-L] Sean Luke 的 Essentials of Metaheuristics 二版，核对 §3.1 进化策略与 Figure 8、§3.1.1 实值变异、§3.2.1 Algorithm 22–23、§3.2.3 的比例及锦标赛选择、§3.3.1 精英保留以及 Multiobjective Optimization 的 Figure 47–48。PDF 标题页标记 online version 2.4，January 2026；作者官网仍用二版书名作规范引用。2026-11-30。[作者 PDF](https://people.cs.gmu.edu/~sean/book/metaheuristics/Essentials.pdf) · [作者说明](https://people.cs.gmu.edu/~sean/book/metaheuristics/)
- [EC-S] Springer 的二版目录，核对 What Is an Evolutionary Algorithm?、Representation, Mutation, and Recombination、Fitness, Selection, and Population Management 与 Popular Evolutionary Algorithm Variants。精确小节来自上列作者文档，二版目录没有沿用旧样章小节号。2026-11-30。[出版社目录](https://link.springer.com/book/10.1007/978-3-662-44874-8)
- [EC-K] KU Leuven 课程说明，核对 Lecture 2–3、Detailed contents 的选择和变异、多目标与多样性模块以及可运行编程练习。2026-11-30。[课程页](https://onderwijsaanbod.kuleuven.be/syllabi/e/H02D1A)
- [EC-E] EPFL 的 ENG-705，核对 Content 的 Principles and Operators、Genetic Algorithms and Evolution Strategies 与 Multi-objective Optimization。2026-11-30。[课程页](https://edu.epfl.ch/coursebook/en/evolutionary-computation-methods-and-algorithms-ENG-705)

## 出处核对

- 表示、适应度、变异、重组和两类选择由 [EC-V] §2.3.1–2.3.6 核对。预算误区对照 §2.2 打分与计算限制。
- 加号和逗号策略定位 [EC-L] §3.1 及 Figure 8，分数保留误区另用 §3.3.1。单点交叉误区定位 Algorithm 23。
- 改进概率推导与原创四位算例使用 [EC-L] Algorithm 22 的独立翻转。把指定掩码的概率加总并对多个后代取补是本页推导。
- Pareto 定义及同指标非严格支配规则用 [EC-L] Figure 47–48 附近的正文核对。

## 复核

运行 `python docs/content-research/checks/evolutionary-computation.py`。所有题用 Fraction、组合枚举或固定种子模拟打印复核。

- 主例的单后代严格改进为 69/256，三后代为 10238013/16777216，下界 1066851/2097152。全部六位以内的父代配合三种翻转率、三个后代数量，复核 1,134 组概率下界。
- EC-E01 解码 3、5、6，分数 −4、0、−1。EC-E02 概率 1/5、3/10、1/2，两次至少一中为 3/4。EC-E03 六配对中两个指定赢率为 1/2、1/3。EC-E04 子代 10001、01110，含 1 数 2、3。
- EC-E05 零、一位翻转概率分别 1024/3125、256/625，期望 1。EC-E06 两策略在原案例得 7、6，同分变体分别留父代和第二后代。EC-E07 步进后最优 (1,−1)，三个分数 2、4、13/2。
- EC-E08 改进概率 0、等分 81/256。EC-E09 单翻的两个候选均为 1，双翻达成概率 1/16，平均需 16 次。EC-E10 距离均值 5/3 与 0。EC-E11 非支配标签 A、B、D、E，向量三种。EC-E12 均值 2、3/2，命中率 1/4、0。
- 项目按四个种子和 48 次评估上限检查记录长度及保留不变量。计数目标上加号和随机分别命中 4/4、1/4，障碍目标分别 0/4、1/4。脚本也打印同一初始候选的两种翻转率结果。

## 待核验

- 正文来源均可阅。VU 课程示例页返回 403，改用作者样章；George Mason 的旧域路径返回院系首页，改用作者现域；NPTEL 候选只显示 Loading，未引入。 [VU 课程候选](https://www.cs.vu.nl/~gusz/ecbook/ecbook-course.html) · [GMU 旧路径](https://cs.gmu.edu/~sean/book/metaheuristics/) · [NPTEL 候选](https://onlinecourses.nptel.ac.in/e-learning/preview/noc23_me60)

## 图谱与边界

- L4，必要前置为最优化和概率论，直接后续为人工生命。正文研究固定合成目标下的有限预算搜索，开放环境与涌现机制留到后续。未发现图谱关系疑点。
