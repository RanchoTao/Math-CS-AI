# Langlands 纲领 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Frenkel 按 GL₁ 互反、GL₂ 模性、函数域与对偶群组织对应。Milne 的类域论与椭圆曲线著作分别精化 Frobenius 约定和点数、模性关系。Scholze 从 p 进 GLₙ 的局部参数与局部整体相容切入。共同核心是可比较的局部参数及相应特征数据，归一化方向与适用范围各有说明。

- [LG-F Lectures on the Langlands Program and Conformal Field Theory](https://arxiv.org/pdf/hep-th/0512172)，核对 §1.4 式 (1.7)、§1.6 式 (1.9)、§1.7 式 (1.13)、§2 开篇、§5.2 Theorem 5、§5.3 与脚注 44。
- [LG-C Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf)，核对 第 V 章 §3 Example 3.2、Theorem 3.5 与 Theorem 3.23。
- [LG-E Elliptic Curves，第二版](https://jmilne.org/math/Books/EC2.pdf)，核对 第 IV 章 §9 Theorem 9.4 的证明、第 V 章 §7 的 Hecke 与 Frobenius 关系。
- [LG-S The Local Langlands Correspondence for GLₙ over p-adic Fields](https://arxiv.org/pdf/1010.1540)，核对 §1 Theorem 1.2，脚注 1 对 Weil–Deligne 单值算子的说明。

## 待核验

无。

## 复核

运行 `python docs/content-research/checks/langlands.py`。逐点枚举 F₃、F₅、F₇ 与显式 F₂₅，并用整数、分数、高斯整数及多项式乘积复核标准和对称幂因子。脚本逐题打印特征值、逆参数、倒数系数、点数、模拟参数、扭曲及三次迹。论证题逐步核对出处。

## 图谱

必要前置为表示论、代数数论、代数几何、调和分析，无直接后续。未发现需反馈的图谱疑点。
