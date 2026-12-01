# 测度与积分审核记录

L4 标准 v2 草稿。主例和练习使用本项目自行指定的集合、函数列、截断方式和积分区域。

## 来源

以下原文于 2026-11-30（东京）打开核对。三套独立教学实现为 Tao 的 UCLA 245A、Axler 的作者教材和 MIT 18.125。共同核心是 σ-代数与可数可加、非负简单函数逼近，以及极限与积分交换条件。Tao 先给抽象定义再用单调收敛推出 Fatou 和控制收敛；Axler 从长度和外测度建立 Lebesgue 测度，随后介绍积测度；MIT 从简单函数到单调收敛，并在控制收敛的证明中直接给出 L¹ 收敛。页面相应把抽象术语、归一的反例和双重积分逐步接起来。

- [MI-T] Tao 的 Notes 3。核对 §2 Definition 3，§3 Definition 7，§4 的简单积分及 Definition 11 式 (1)、Exercise 34、Definition 13，§5 的三种质量逃逸、Theorem 14、Corollary 16 与 Theorem 17 的两次 Fatou 证明。[UCLA 245A 教师原文](https://terrytao.wordpress.com/2010/09/25/245a-notes-3-integration-on-abstract-measure-spaces-and-the-convergence-theorems/)
- [MI-A] Axler 作者 PDF。核对 §2A 的 2.2、2.4、2.14、2.18，§2B 的 2.35、2.39，§2D 的 2.69 与 Lebesgue Measurable Sets，§3A 的 3.11、§3B 的 3.31，及 §5B 的 5.28、5.32。[作者书稿](https://measure.axler.net/MIRA.pdf)
- [MI-M4] MIT 18.125 第 4 讲。核对 Proposition 0.1、Theorem 0.2、非负函数的 Theorem 0.3 与 Fatou’s Lemma 0.5 的尾部下确界。[PDF 正文](https://ocw.mit.edu/courses/18-125-measure-and-integration-fall-2003/af37db10b124af92deea8ec0dbc5dfda_18125_lec4.pdf) · [下载条目](https://ocw.mit.edu/courses/18-125-measure-and-integration-fall-2003/resources/18125_lec4/)
- [MI-M5] MIT 18.125 第 5 讲。核对 Theorem 0.3、Sets of measure zero 及 Proposition 0.4，通过同一控制函数证明绝对差的积分趋零。[PDF 正文](https://ocw.mit.edu/courses/18-125-measure-and-integration-fall-2003/1473498db368e7a3194855b6935cc616_18125_lec5.pdf)
- 同日打开 MIT 课程目录，明确第 4、5 讲的定位与讲义由 Ethan Brown 依据 Jeff Viaclovsky 手稿整理。Tao 作者书站确认其教材基于 UCLA 245A 讲义，并按实际讲义引用。[MIT 讲义目录](https://ocw.mit.edu/courses/18-125-measure-and-integration-fall-2003/pages/lecture-notes/) · [Tao 作者书站](https://teorth.github.io/tao-web/an-introduction-to-measure-theory.html)

## 出处核对

- 定义中的 σ-代数、测度、非负与绝对积分依据 [MI-T] 指定定义。可测函数取上水平集的版本在 [MI-A] 2.39，与 2.35 的 Borel 原像定义等价。
- 推导用 [MI-T] Theorem 17 对 g+fₙ、g−fₙ 的证明。为避免扩展实数差，将零例外一并改值，并说明只消去有限的 ∫g。例子为新构造的交替二次扰动，只借用 [MI-M5] 的定理。
- 外测度的两类可加性、积分可能逃逸、Fatou 的不等式和切片换序分别核回 [MI-A] §2A/2D、[MI-T] §5、[MI-M4] Lemma 0.5、[MI-A] §5B。两种换序定理均在正文指定 σ-有限空间。
- 本页数字计算用来核对例题，趋于无穷的断言、零集及积分定理的假设由所写证明给出。

## 复核

直接运行 `python -X utf8 docs/content-research/checks/measure-theory.py`。用 Python 标准库 Fraction 精算加权和、区间长度及多项式积分，并以闭包枚举、分区积分或两积分次序作对照。

| 项目 | 已复核结果 |
| --- | --- |
| 主例 | 控制函数积分为 1。n=1、2、3、7、20 的函数积分依次为 1/6、7/12、25/54、145/294、601/1200，并逐点检查给定网格的控制不等式。 |
| MI-E01 | 原子 a、bc、d、e，闭包枚举与原子并都得到 16 个可测集，ac 不在其中。 |
| MI-E02 | 总量 1，偶数 1/3，奇数 2/3，起点 5 的尾部 1/16。 |
| MI-E03 | 两段区间总长均为 2/3。有限截断的 33 个 dyadic 点分成 22 个删除位置和 11 个加回位置，验证 1/2 的归属。单点零测度与可数可加给指示差积分 0。 |
| MI-E04 | 水平集长 3/4，正负部积分 2、1/4，有符号积分 7/4，绝对积分 9/4。 |
| MI-E05 | 1/4 处上确界 3/4，阈值测试在有理数网格上识别区间 (0,1/3]。 |
| MI-E06 | 分区积分验证 (1−6⁻ⁿ)/5，n=1、2 为 1/6、7/36，极限 1/5。 |
| MI-E07 | 29 个 n 的单项积分均为 2；固定网格在 n=121 时测不到任何支撑点。 |
| MI-E08 | 用二项展开逐项积分确认交替 (−1)ⁿ/(n+1)。 |
| MI-E09 | 精确积分验证 12 个不交三角峰的质量均为 1，前 12 段给下界 12。 |
| MI-E10 | 中点与原函数积分同得 uₙ 的 1/(2n²) 与 vₙ 的 1/2。 |
| MI-E11 | 两种矩形取法总和依次 2、0，多组 N 验证绝对和下界 N。 |
| MI-E12 | 两阶原函数积分均 1/2，80×80 网格近似 0.491666992。 |
| 项目试验 | 四种窄峰的解析质量同为 3/5，20 个中点估算依次为 3/5、3/4、27/20、0，说明固定网格会漏峰。 |

## 待解决

- 采用的材料均已打开核验，无待核验项。必要前置为实分析 I 与集合与映射。后续用同一套积分处理函数空间、方程或期望，未发现需报告的图谱关系疑点。
