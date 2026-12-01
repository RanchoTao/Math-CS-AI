# 初等代数审核记录

页面 `content/pages/elementary-algebra.json`，标准 v2，状态 `draft`。核验日期为 2026-11-29（东京）。

## 来源

- [EA1] OpenStax *Elementary Algebra 2e* 前言，核对第 2 章方程与不等式、第 5 章联立方程、第 6–8 章多项式、因式分解和有理表达式、第 10 章二次方程。 [前言](https://openstax.org/books/elementary-algebra-2e/pages/preface)
- [EA1-L] 同书 §2.4 *Use a General Strategy to Solve Linear Equations*，核对一般一次方程的等价变形和变量消去。 [§2.4](https://openstax.org/books/elementary-algebra-2e/pages/2-4-use-a-general-strategy-to-solve-linear-equations)
- [EA1-P] 同书 §6.1 *Add and Subtract Polynomials*，核对多项式定义、次数、同类项和代值。 [§6.1](https://openstax.org/books/elementary-algebra-2e/pages/6-1-add-and-subtract-polynomials)
- [EA1-Q] 同书 §10.3 *Solve Quadratic Equations Using the Quadratic Formula*，实际读到从配方开始的推导、公式框、Example 10.28 与实根判别。 [§10.3](https://openstax.org/books/elementary-algebra-2e/pages/10-3-solve-quadratic-equations-using-the-quadratic-formula)
- [EA2] Illustrative Mathematics 的 *Algebra 1* 教学蓝图，核对 A1.2、A1.6、A1.7 的一次约束、二次函数与二次方程。 [课程蓝图](https://tasks.illustrativemathematics.org/blueprints/A1)
- [EA3] BCcampus *Elementary Algebra* 工作式教材，核对 *Arithmetic Review*、*Solving Linear Equations and Inequalities*、多项式以及二次方程的目录和章节组织。 [教材目录](https://opentextbc.ca/algebratest/)
- 另打开 IM 的授权学生入口核对课程身份。正文定位采用内容可读的蓝图。 [IM 入口](https://curriculum.illustrativemathematics.org/HS/students/1/index.html) · [重定向后的学生入口](https://im.kendallhunt.com/HS/students/1/index.html)

三个教学体系共同覆盖符号变形、方程与不等式、联立约束和二次函数。OpenStax 展示分阶段的代数操作和代回验证，IM 从问题约束与表示转换导向方程，BCcampus 先提供算术复习再按技能组织练习。页面采用这条共同路线，以分数等式和一次不等式引入等价性，再用多项式和配方扩展。IM 的统计部分留在代数范围以外。

## 出处核对

- 多项式 → [EA1-P] §6.1 的 *Identify Polynomials, Monomials, Binomials and Trinomials* 与 *Determine the Degree of Polynomials*。陈述限定一元实系数，次数在合并同类项后确定，零多项式的次数明确留空。
- 一元二次方程 → [EA1-Q] §10.3 的 *Quadratic Formula* 框，已核对标准式与 `a≠0`。
- 求根公式推导 → [EA1-Q] §10.3 开篇以 “We start with the standard form” 起始的配方表及随后公式框。页内先用 `4a²` 消去分母再开平方，保持 `a<0` 时的两支，不依赖对负数开根号。
- 手算例子 → [EA1-Q] §10.3 Example 10.28 与其 *How to Solve a Quadratic Equation Using the Quadratic Formula*。引用定位解法，`10x²−11x−6` 的数据和因式交叉核对为原创。
- 四条误区为本项目写的反例。脚本验证遗漏的零根、负倍数反向、两根和原分母为零。

## 复核

在仓库根目录运行 `python docs/content-research/checks/elementary-algebra.py`。脚本仅依赖 Python 标准库，使用 `Fraction` 和整数运算检查每题，并打印结果。

| 项目 | 复核方式与结果 |
| --- | --- |
| 课文推导与例子 | 用含正负二次系数的有理数样例复核平方恒等式。例子判别式 361，根 −2/5 和 3/2，原式残差为 0，独立展开两个因子得到原系数。 |
| EA-E01 | 从原式系数算得 13，代入核对 63−56=7。 |
| EA-E02 | 保留精确分数，得 5，代回两项为 1 与 3/2。 |
| EA-E03 | 逐项对比同斜率的两组系数，第一式为恒等式，第二式常数 −4、−5 相异。 |
| EA-E04 | 精确分界 −6/7，两端均为 57/7，另核对 31 个七分之一网格点。 |
| EA-E05 | 同价输入 4、费用 38，测试分界两侧的半单位网格。 |
| EA-E06 | 用多项式系数卷积复算，系数按降幂为 −2、−8、3，−1 处为 9。 |
| EA-E07 | 分别展开平方和乘积，核对实根 −7/3、1。 |
| EA-E08 | 分母的零点为 −2、3，在其余抽查整数点上与约分式相等，0 处为 3/2。 |
| EA-E09 | 计算对称中心 3、最小值 −7，抽查平方形式，2 和 4 处均为 −5。 |
| EA-E10 | 判别式依次为 −12、0、36，根集为空、{2}、{−1,5}。 |
| EA-E11 | 从分段规则算出 3、7、11，并检验两个候选各自所在的输入范围，唯一解 2。 |
| EA-E12 | 用行列式独立复算 (3,5)，再代入两式得到 19 和 1。 |

## 待解决

- 发现入口未采纳。Saylor 路径返回 404，Khan 入口未返回可读正文，Redwoods 原 PDF 端点未能读取。它们均未进入页面或支持任何出处。 [Saylor 候选](https://saylordotorg.github.io/text_elementary-algebra/) · [Khan 候选](https://www.khanacademy.org/math/algebra) · [Redwoods 候选](https://www.redwoods.edu/Portals/121/ElemAlgText/ElementaryAlgebra.pdf)
- 页面列出的来源均已核验。该节点无必要前置，课文从分数与数轴自检开始，未发现该节点图谱关系疑点。
