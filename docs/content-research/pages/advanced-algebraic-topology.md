# 高级代数拓扑（advanced-algebraic-topology）

- 阶段与范围。L6，几何与拓扑。高阶同伦、纤维化、谱序列与稳定及广义理论的计算入口。
- 共同核心。Hatcher、May 和 MIT 讲义都由纤维化、高阶同伦及正合性组织计算，并用 Hurewicz 或其他自然比较联系同调。
- 主要差异。Hatcher 的教材强调 CW 和 Postnikov，谱序列单行本展开收敛与 Serre 格表，May 还以约化公理、K 理论说明广义系数，Miller 用 Serre 正合序列比较转移和同伦边界。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AT-H · Hatcher, Algebraic Topology 第 4 章](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf) | 2026-11-30 | Theorem 4.5，Corollary 4.24，Theorems 4.32、4.41，Example 4.51，Theorem 4.57 和 Postnikov Towers |
| [AT-S · Hatcher, Spectral Sequences in Algebraic Topology 第 1 章](https://pi.math.cornell.edu/~hatcher/SSAT/SSch1.pdf) | 2026-11-30 | §1 的滤过、底基本群作用、Theorem 1.3 和相关分次 |
| [AT-M · May, A Concise Course in Algebraic Topology](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf) | 2026-11-30 | 第 19 章起始及约化公理、第 24 章 §2 的 Bott 周期定理 |
| [AT-I · Haynes Miller，MIT 18.906 讲义正文](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/e8a061a73ca1a451df8809c7a7fbc846_MIT18_906S20_notes.pdf) | 2026-11-30 | §12 Postnikov，§26 Gysin sequence，§27 Proposition 27.1 |
| [Hatcher 谱序列章节目录](https://pi.math.cornell.edu/~hatcher/SSAT/SSATpage.html) | 2026-11-30 | 第 1 章讲义下载入口及主题 |
| [MIT 18.906 讲义列表](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/pages/lecture-notes/) | 2026-11-30 | 主讲者、学期、研究生课程及讲义入口 |
| [MIT 18.906 完整讲义资源页](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/resources/mit18_906s20_notes/) | 2026-11-30 | 完整 PDF 下载 |

## 待核验

无。已打开采用的原文并核对所列位置。

## 复核

运行 `python docs/content-research/checks/advanced-algebraic-topology.py`。用整数、双次数和有限循环群元素阶验证核、余核、消失格、扩张和稳定范围。脚本打印主例和 12 题的计算结果，几何前提与证明在页面逐步给出。

| 项目 | 结果 |
| --- | --- |
| 主例 | 边界乘 5 时，H₀ 至 H₃ 为 ℤ、ℤ/5、0、ℤ，π₁ 为 ℤ/5 |
| AT-E01–E04 | 乘积 π₂ 为 ℤ；Hopf 边界同构且 π₃(S²)=ℤ；次数 3 胞腔得 π₂=ℤ/3；次数 −1 诱导同构，次数 2 不诱导 |
| AT-E05–E08 | 模 4 相加得 1；截断保留次数 1、2；逐项复算四个微分格；滤过差 2 的乘 4 给 H₁=ℤ/4 |
| AT-E09–E12 | 相同两个分层商可有最大元素阶 4 或 2；d=0 和 d=−3 的正同调有别；普通及复 K 系数分别移位；S³ 同构上界 4，满射边界 5 |

## 图谱关系

必要前置为代数拓扑与同调代数，直接后续为高阶范畴。本轮未发现须报告的疑似错误。
