# 几何拓扑（geometric-topology）

- 范围。L6，几何与拓扑。Morse 指标、手柄、三维分割、结补空间与 Dehn 填充。
- 共同核心。几套材料用切开、附着和粘合构造空间，辨认边界的哪部分被改动，再用拓扑数据追踪结果。
- 主要差异。Calegari 从三维构造展开 Heegaard、结和填充；Hatcher 以球面和不可约条件做素分解；Gualtieri 说明附着区、标架和边界手术，Ritter 给由 Morse 子水平集读取胞腔的方法。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [TO-C · Calegari 原稿](https://math.uchicago.edu/~dannyc/books/3manifolds/3_manifolds_chapter_0.pdf) | 2026-12-01 | §1.3 Definitions 1.9–1.10，§2 结图和 Figure 7、13，子午和经线，p/q surgery、Example 2.5、§2.5 |
| [TO-H · Hatcher 教材](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf) | 2026-12-01 | §1.1 Prime Decomposition，Proposition 1.4，Theorem 1.5，定向粘合说明 |
| [TO-G · Gualtieri 教师讲义](https://www.math.toronto.edu/mgualt/Morse%20Theory/Notes9-11.pdf) | 2026-12-01 | §1.5.2 Handle attachment，手柄核和余核、两侧边界、Definition 9、Remark 7 |
| [TO-R · Ritter 作者讲义](https://people.maths.ox.ac.uk/ritter/morse-cambridge/lecture08.pdf) | 2026-12-01 | Lecture 8 §3.7 的 Morse chart、子水平集的胞腔附着与此前手柄边界说明 |

## 待核验

- [Milnor 教材候选扫描](https://www.maths.ed.ac.uk/~v1ranick/papers/milnortheory.pdf) 本轮网页无法访问，正文改用已核验的两套原始教师讲义。

## 复核

在含 SymPy 的 Python 中运行 `python docs/content-research/checks/geometric-topology.py`。用 Hessian、置换、群生成、整数行列式和 Smith 标准形验证。无限或一般流形结论由正文论证支持。

| 项目 | 结果 |
| --- | --- |
| 主例 | 补列行列式 1，H₁ 的非平凡扭元因子 7 |
| TO-E01–E04 | 指标 2；附着区 S¹×D¹；曲面 χ=−2、属 2；手柄体边界 χ=−4 |
| TO-E05–E08 | 直和自由秩 1 与扭元 5；非分离球有限示意；链结数 1、−1；交换化为 ℤ 且有 6 元非交换商 |
| TO-E09–E12 | gcd 2、补列行列式 1；H₁ 为 ℤ 或 0；扭转到 (7,17)；两种属数一粘合同调不同 |

## 图谱关系

必要前置为代数拓扑、光滑流形。暂无直接后续。本轮未发现须报告的疑似错误。
