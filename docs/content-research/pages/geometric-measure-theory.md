# 几何测度论（geometric-measure-theory）

- 范围。L6，几何与拓扑。Hausdorff 测度、可求长性、面积与切片、流、弱极限及极小比较。
- 共同核心。根据维数和正则性选择测度或带重数的表示；从局部参数化和测试来解释全局面积与极限。
- 主要差异。Lang 的讲义按覆盖、参数面积、余面积和近似切向组织，另一套作者讲义处理流和最小化；Simon 由光滑变分进入驻定与正则性；Torres 的教学次序连接可求长性、有限周长、面积泛函和极小曲面。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [GM-R · Lang，Notes on Rectifiability](https://people.math.ethz.ch/~lang/rect_notes.pdf) | 2026-12-01 | Definition 7.1、Theorem 7.4、Theorems 8.3 和 9.4、Definitions 10.1 与 10.5 |
| [GM-C · Lang，Introduction to Geometric Measure Theory](https://people.math.ethz.ch/~lang/diab05_notes_rev.pdf) | 2026-12-01 | Definition 2.2、质量与弱下半连续，Theorems 3.7–3.8 |
| [GM-S · Simon，Introduction to Geometric Measure Theory](https://math.stanford.edu/~lms/ntu-gmt-text.pdf) | 2026-12-01 | 第 2 章 §5 First Variation，Remarks 5.7 的驻定与最小区别 |
| [GM-T · Torres，Purdue 课程讲义索引](https://www.math.purdue.edu/~torresm/geometric-measure-theory.html) | 2026-12-01 | Lecture Notes 的 Lectures 9–15 及 24–25 的标题与课程顺序 |

## 待核验

- Torres 的 Lecture 12、25 候选 PDF 可打开，但网页提取没有正文。仅引用已读课程索引，定理引用使用其他已读正文。
- Lang 的 §7 在 Lipschitz 度量估计行将右端指数标成 m。本文从 Definition 7.1 直接推导，两侧均用同一指数 s。

## 复核

在含 SymPy 的 Python 中运行 `python docs/content-research/checks/geometric-measure-theory.py`。用精确求导、定积分、外积等价的矩阵及有理数复算主例和全部 12 题。无限覆盖与一般弱收敛使用正文证明。

| 项目 | 结果 |
| --- | --- |
| 主例 | 轴投影 3、4，线段和最佳投影 5 |
| GM-E01–E04 | 覆盖 10 段；二维放缩 9；覆盖 9π/N 趋 0；指数两侧收敛方向相反 |
| GM-E05–E08 | Jacobian 2√2、积 6√2；重数积分 4 与像长 2；余面积 9/2；水平切向、总长 4 |
| GM-E09–E12 | 边界测试 25、质量 5；弱极限零、质量 6；二阶变分 1/3；固定边界最小质量 10 |

## 图谱关系

必要前置是测度与积分、微分几何、泛函分析。暂无直接后续。本轮未发现须报告的疑似错误。
