# 代数几何（algebraic-geometry）

- 阶段与范围。L6，代数与结构。仿射及射影、概形层与一维上同调的可计算例子。
- 共同核心。Vakil、The Stacks Project 和 MIT 18.725 都以局部环、开放覆盖和交叠兼容组织前半部分。上同调用良好覆盖对局部信息再计算。
- 主要差异。Vakil 逐层建立概形和拟凝聚层。Stacks 明确仿射反向等价及射影空间的单项式计算。MIT 讲义先从射影簇和坐标过渡进入，以射影直线说明秩一局部自由层。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AG-V · Vakil, The Rising Sea 2017 草稿](https://math.stanford.edu/~vakil/216blog/FOAGnov1817public.pdf) | 2026-12-01 | §3.2、§3.5、§4.1、§4.5，§9.3.2，§13.3，§18.1 与 Theorem 23.5.1 |
| [AG-A · The Stacks Project §26.6](https://stacks.math.columbia.edu/tag/01HX) | 2026-12-01 | Lemmas 26.6.4–26.6.6 的点、态射与 D(f) |
| [AG-C · The Stacks Project §30.8](https://stacks.math.columbia.edu/tag/01XS) | 2026-12-01 | Lemma 30.8.1 的标准图、Čech 与单项式 |
| [AG-P · MIT 18.725 Lecture 3 正文](https://ocw.mit.edu/courses/18-725-algebraic-geometry-fall-2015/72863602bf5c89a61bd3f50bd9e2a4f1_MIT18_725F15_lec03.pdf) | 2026-12-01 | 射影坐标、比例识别及仿射覆盖 |
| [AG-S · MIT 18.725 Lecture 10 正文](https://ocw.mit.edu/courses/18-725-algebraic-geometry-fall-2015/f0aa362d8811fe49a242eb6365e53a9f_MIT18_725F15_lec10.pdf) | 2026-12-01 | 层、OX 模、Definition 6 和射影直线的局部自由层 |
| [MIT 18.725 课程讲义索引](https://ocw.mit.edu/courses/18-725-algebraic-geometry-fall-2015/pages/lecture-notes/) | 2026-12-01 | 学期、教师与讲义编号 |
| [Stacks 仿射态射单条](https://stacks.math.columbia.edu/tag/01I1) | 2026-12-01 | Lemma 26.6.4 点的素理想与逆像 |

## 待核验

无。采用的 Vakil 版本在来源题名中标为 2017 草稿，页码和小节均据该 PDF。

## 复核

运行 `python docs/content-research/checks/algebraic-geometry.py`。脚本用精确分数、商代数的小模型、Laurent 支持与基数复验数值，几何等价和一般证明在页面展开。主例和 12 题逐项打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | O(−4) 的 H⁰=0，H¹ 基指数 −3、−2、−1 |
| AG-E01–E04 | 双数元平方为零；D(x) 和 D(y) 不覆盖原点；纤维有两个简单根或一个重根；无穷远点 [0:1:0] |
| AG-E05–E08 | 两图有理坐标及换元一致；剩余值 −1/2 与 0；两个局部函数不拼接；支撑点的茎、纤维维数为 2、1 |
| AG-E09–E12 | O(2) 的 H⁰ 维数 3；O(−1) 两项消失；O(−5) 的 H¹ 维数 4；点限制同构；实底闭点、一项有理点数与复底分别为 1、0、2 |

## 图谱关系

必要前置为交换代数和点集拓扑，直接后续为算术几何、Langlands 纲领。本轮未发现须报告的疑似错误。
