# 抽象代数 II：环与域审核记录

## 来源

2026-11-30（东京时间）直接打开三套相互独立的课程材料。UCLA Sharifi 的讲义从环、单位与整环推到理想和商；Oxford 讲义用带余除法解释主理想整环及唯一余类；Columbia GU4042 将整数和多项式分解放在进入域扩张之前。这三套都由环和理想引入商结构，然后在系数域上分析多项式，另外有深入程度差异。选取交换环、分解、理想、商域和有限余式运算为主线。本页主推导给出最大公因式证法，数值和练习均自编。

- [RF-S] UCLA Romyar Sharifi Chapter 3 Ring theory，核对 §3.1 Rings、§3.3 Units、§3.4 Integral domains、§3.5 Ring homomorphisms、§3.7–3.11。2026-11-30。[作者讲义](https://www.math.ucla.edu/~sharifi/notes/algebra-ch03.html)
- [RF-O] Oxford 的 Algebra II: Rings and Modules 讲义，核对 §5 的 Lemma 5.6–5.7、Definition 5.14、定义旁的余类代表，以及 Appendix B 的整数唯一分解。2026-11-30。[教师原文](https://people.maths.ox.ac.uk/mcgerty/Algebra%20II.pdf)
- [RF-C] Columbia Math GU4042，打开课程课表，核对前段环、理想及 Factorizations in polynomial rings 的材料入口。2026-11-30。[课程原页](https://www.math.columbia.edu/~khovanov/ma2_fall/)
- [RF-I] 从 Columbia 课程进入作者讲义 Ideals，核对 Definition 1.1。2026-11-30。[作者 PDF](https://www.math.columbia.edu/~khovanov/ma2_fall/files/04_ideals.pdf)
- [RF-P] 从 Columbia 课程进入作者讲义 Factorizations in polynomial rings，核对 Definition 2.2、Proposition 2.3(iii) 和 Remark 2.6。2026-11-30。[作者 PDF](https://www.math.columbia.edu/~khovanov/ma2_fall/files/05_polyfactor.pdf)
- 另打开 MIT Algebra II 课程首页作发现对照，正文使用上列三套实现。2026-11-30。[MIT](https://ocw.mit.edu/courses/18-702-algebra-ii-spring-2011/)

## 出处核对

- 「交换环」对应 [RF-S] §3.1 的公理与交换性，本页明确采用有幺约定；「整环与域」对应同源 §3.1、§3.4。
- 「理想与商环」及代表元误区对应 [RF-S] §3.7 Theorem 3.7.13 的乘法良定义和 Definition 3.7.14；理想吸收性质另对照 [RF-I] Definition 1.1。
- 「不可约多项式」对应 [RF-S] Definition 3.9.3；「主理想整环」对应 [RF-O] Definition 5.14。
- 多项式商域判据对应 [RF-S] Proposition 3.10.3 与 Theorem 3.10.4。正文通过 gcd 和回代直接找逆元，回代关系对照 [RF-P] Proposition 2.3(iii)。可约方向直接以两个低次余式构造零因子。
- 九元素主例的无根判据对应 [RF-S] Corollary 3.9.8；余式代表对照 [RF-O] Lemma 5.7 后的说明。两项数值计算和逆元自编。
- 非零元都有逆的误区对应 [RF-S] §3.3、§3.4；无根误区对应 Corollary 3.9.8 的次数限制；一般整环互素与线性组合误区对应 [RF-P] Remark 2.6。

## 复核

运行 `python docs/content-research/checks/abstract-algebra-2.py`。用整数模运算、Fraction 及多项式带余除法逐题运行，另外枚举三份有限商的全部乘积。

- 主例检验 p 的值 1、2、2，商有 9 个类，非零的 8 个类都有逆。[1+x] 的逆为 [2+x]。
- RF-E01 模 14 的单位为 1、3、5、9、11、13，输出对应逆；2 和 7 的积为零。
- RF-E02 两理想的正生成元为 6 与 90；RF-E03 两组代表皆得和 [4]、积 [3]。
- RF-E04 求值得 0，精确卷积验证商 x²+2x−1；RF-E05 枚举两个理想并核对约化映射的核，模 4 商有非零平方零元。
- RF-E06 模 5 的商 x+2、余式 3x+1；RF-E07 两种无根多项式在 0、1 都得 1，另核对四次式的平方分解。
- RF-E08 乘积为零的见证及 x 自逆；RF-E09 平方值集合 {0,1,4}，[2−x] 为逆。
- RF-E10 两交叉积等于 54，商为 −5/6；RF-E11 模 8 的积为 6x+1，次数 1。
- RF-E12 两商均有 4 类，分别有 3、2 个单位，列出全部逆。项目的三张乘法表分别核对 81、16、16 个积。

## 待核验

- 正文无待核验条目。Judson 作者站索引无法读取，Puget Sound 的备选入口返回 502，两项均未采用。[作者站候选](https://judsonbooks.org/aata/index-sage.html) · [Puget Sound 候选](https://abstract.ups.edu/aata/)

## 图谱与边界

- L3，直接必要前置为抽象代数 I：群论。文中引入乘法、理想与余式运算；陪集及同态沿用群论。例题只需要基本整数运算。
- 域论、模论、交换代数和专业应用仅说明节点分工。无疑似图谱关系错误。
