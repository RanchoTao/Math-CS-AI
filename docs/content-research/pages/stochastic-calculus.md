# 随机积分与 Itô 公式

核验日期为 2026-12-01（JST）。

## 成熟实现

- Evans 第 4 章 A 比较不同采点的和并证明 Brownian 二次变差，B 用阶梯过程建立等距及积分定义。核对 Quadratic variation、step process 与 Properties of stochastic integral for step processes。[Houston 保存的课程讲义](https://www.math.uh.edu/~sanders/Math3338/LawrenceEvans-SDE-course.pdf)
- Särkkä 与 Solin 通过平方函数和时间依赖的生成规则说明二阶修正。核对 §4.2 Eqs. (4.11)–(4.15)、Theorem 4.2 与 Example 4.3。[Aalto 作者版教材](https://users.aalto.fi/~asolin/sde-book/sde-book.pdf)
- Eberle 讲义将连续例置于半鞅框架，并给出改变 Brownian 漂移的指数换测度。核对 Theorem 2.22、§4.3 Eqs. (4.31)–(4.32)、Theorem 4.10、Theorem 4.12 与 p=1 注记。页面将原文的旧、新测度记号分别重命名为 P、Q，以 dQ/dP 写密度。[Bonn 讲义](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/StoAn1213/StochasticAnalysisNotes1213.pdf)

共同核心是把可用信息、平方增量和随机链式法则联系起来。Evans 逐步构造积分，Särkkä 与 Solin 强调显式计算，Eberle 发展协变差与真鞅换测度。本页换测度数值只用有限时域和常系数。

待核验候选是 Berkeley 上 Evans 讲义的旧网页，返回 404。授课所用的 Houston 副本已打开并核验上述位置。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/stochastic-calculus.py` 使用标准库。主例二阶矩 33/4、修正 6；SC-E01 为 5/4、5/2；SC-E02 为 −1/2、3/4 与 5/4；SC-E03 为 2、1/8、1/2；SC-E04 为 17/4；SC-E05 用中点积分复核方差 8；SC-E06 核对 exp(3)；SC-E07 协变差 −3；SC-E08 方差 2；SC-E09 验证密度期望 1；SC-E10 数值积分复核新密度的质量 1、均值 1 和方差 2；SC-E11 为 −1、18；SC-E12 的均方根误差比为 2。
