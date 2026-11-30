# 几何分析 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Colding–Minicozzi 在同一综述串联变分、Bochner 估计和几何流，Baudoin 以 Γ₂ 讲解 Ricci 下界和 Hess 迹估计，Topping 从度量演化与 Einstein 初值推导圆球模型。共同做法是把几何量写进微分算子，再用积分或对称性提取可检验结论。

- [GA-C An excursion into geometric analysis](https://arxiv.org/pdf/math/0309021)，核对 §2 式 (2.2)–(2.6)、§3 式 (3.1) 和 Theorem 3.4、§6 Example 6.1、§7 式 (7.1)–(7.2)。
- [GA-B Lecture 13. The Bochner’s formula](https://fabricebaudoin.blog/2013/09/10/lecture-13-the-bochners-formula/)，核对 Lecture 13 的 Bochner 公式及曲率维数不等式。
- [GA-T Lectures on the Ricci Flow：Introduction](https://assets.cambridge.org/97805216/89472/excerpt/9780521689472_excerpt.pdf)，核对 §1.1 式 (1.1.1)、§1.2.1 Einstein manifolds。

## 待核验

[Warwick 课程讲义 PDF](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/topping_rf_mar06.pdf) 的正文定位查找超时，以出版社可读的 §1.1 和 §1.2.1 替用。

## 复核

运行 `python docs/content-research/checks/geometric-analysis.py`。主例球面谱为 3/4。精确复核 7/6、8、10、5√14、2、5π²/4、5 与 9/4、7 与 9/2、2/7 与 4/49。证明题另外检查边界条件和方程符号。

## 图谱

必要前置为偏微分方程、微分几何、变分法，无直接后续。未发现需反馈的图谱疑点。
