# Galois 理论｜galois-theory

## 来源

以下四套独立教材或课程及其相应正文，均于 2026-11-30（JST）实际打开并检查。

| 实现 | 打开地址与侧重 |
| --- | --- |
| [GTM] J. S. Milne | [作者教材页](https://www.jmilne.org/math/CourseNotes/ft.html)与 [Fields and Galois Theory v5.10 正文](https://www.jmilne.org/math/CourseNotes/FT.pdf)。以 Artin 的方法组织域扩张和 Galois 对应，另完整处理有限域、根式、迹与范数。 |
| [GTL] Tom Leinster，University of Edinburgh | [作者的课程与讲义页](https://webhomes.maths.ed.ac.uk/~tl/galois/)与 [Galois Theory 正文](https://arxiv.org/pdf/2408.07499)。由方程的对称性进入理论，再以根式可解和有限域分别展示用途。 |
| [GTC]、[GTA] Keith Conrad，University of Connecticut | [The Galois Correspondence](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoiscorr.pdf)与 [Applications of Galois Theory](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoisappn.pdf)。先单独辨析自同构与域次数，再在具体分裂域中逐个跟踪变号、共轭和中间域。 |
| [GTI] MIT OCW Algebra II | [Lecture 30 课程资源条目](https://ocw.mit.edu/courses/res-18-012-algebra-ii-student-notes-spring-2022/resources/mit18_702s22_lec302/)与 [Main Theorem of Galois Theory 讲义](https://ocw.mit.edu/courses/res-18-012-algebra-ii-student-notes-spring-2022/mit18_702s22_lec30.pdf)。集中证明反序对应、次数和正规条件。 |

四套实现的共同核心是可分分裂域、基域自同构、固定域、反序对应以及正规子群与商群。Conrad 的例子使符号作用可直接检验，MIT 适合梳理主要定理的条件，Milne 与 Leinster 补出群论在有限域和根式问题中的作用。本页先用平方根的生成关系证明一个完整的对应例，再用非正规三次扩张、有限域和不可分反例检验假设。

## 出处核对

- [GTC] §1 Introduction 明写 K-automorphism 的定义，正文把基域符号统一写作 F。§4 Theorem 4.1、Corollary 4.2 和 Definition 4.4 核对正规性、可分性、次数与群阶的条件。GT-E07 的实立方根域与 GT-E11 的正特征反例都在解析中直接验证所用条件。
- [GTM] 第 3 章 Theorem 3.17、[GTC] §5 Theorem 5.6 与 [GTI] Lecture 30 Theorem 30.1 核对反序双射、指数和正规时的限制映射。GT-E05–GT-E06 把这些结论作用到本页所选生成元。
- [GTA] §1 Example 1.1、Tables 1–2 及例后一般 a、b 的段落核对变号、固定域和生成元选择。讲义以对应计数中间域。本页改用任取二次中间域、完成平方、逐项比较共同特征符号的论证，随后才用对应检查。主例选择 a=6、b=10 与加权生成元 2α+β，并明确算出两个反解。
- [GTC] §6 Theorem 6.1 及之后的最小多项式讨论核对轨道和生成子域次数。[GTM] 第 5 章 Norms and traces 的 Proposition 5.44、Corollary 5.45 与 Remark 5.47 核对乘法映射的特征多项式、相对次数的重数和 Galois 情形的迹、范数。
- [GTM] 第 4 章 Finite fields、[GTL] Proposition 10.3.6 及其同节的子域讨论核对 Frobenius 的循环群和固定域。GT-E09–GT-E10 的具体余式、轨道和被固定元素由本页脚本计算。
- [GTM] 第 5 章 Solvability by radicals 的 Theorem 5.34 与 Aside 5.35 核对特征零的等价判据。[GTL] §9.2 Theorem 9.2.13 给出由根式可解推出群可解，Digression 9.2.15 提到反向。GT-E12 直接比较两个群的导出列，并在题目中明示所用 A₅ 单性。

## 复核

运行 python -X utf8 docs/content-research/checks/galois-theory.py。脚本读取题号与三段格式，用 Fraction 检查双二次域的精确系数，用二元多项式余式穷举有限域元素，用置换的复合和交换子检查群论算例。普遍性的中间域穷尽和不可分性分别由正文的共同特征符号与 t 因子次数论证。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导与例子 | 6、10、60 均非平方。2α+β 有四个不同共轭，轨道多项式为 X⁴−68X²+196。两条恢复式逐项给回 α、β。 |
| GT-E01 | √12、√27 的系数为 2、3，两种变号均联动，12×27=18²。 |
| GT-E02 | 三个符号像的基系数为 (2,−3,−1,−2)、(2,3,1,−2)、(2,−3,1,2)。两个变号可交换。 |
| GT-E03 | 第一元素只有恒等稳定。第二元素还有双变号稳定，并由 (y−5)/14 恢复 √15。 |
| GT-E04 | 迹为 8，范数为 4，轨道多项式 X²−4X−2。 |
| GT-E05 | 两个固定基的交只有常数基。常数 1、两个生成元和它们的积组成合成域的四项基。 |
| GT-E06 | 限制映射的核和像各有 2 个元素。 |
| GT-E07 | 三次式的整数候选根均失败，代数表示中的三个根互异并满足立方关系，置换群有 6 个元素。 |
| GT-E08 | 三循环生成的群有 3 个元素，(1+2ζ)²=−3，换位稳定子非正规。 |
| GT-E09 | 三个 Frobenius 轨道点依次为 α、α²、α²+α，恰好 0、1 被固定。 |
| GT-E10 | 四次式余式测试通过，Frobenius 的阶为 4，复合两次恰好固定 0、1、β、β+1。 |
| GT-E11 | 三重根等式的系数模 3 核对通过，分子、分母的 t 指数条件余数分别为 0 与 1。 |
| GT-E12 | S₃ 和 S₅ 的连续导出群阶分别为 6、3、1 与 120、60、60。 |
| 项目 | 四种变号逐一通过 64 个基元乘法与变号一致性检查。 |

单页 JSON schema 校验无错误，拟登记摘要预检 C01–C11 全部通过。

## 待解决

- 正文没有待核验来源。Tavily 初次提取返回 432，随后直接打开上述作者、课程和正文页面完成核验。
- 未发现图谱疑点。域论提供扩张与分裂域，抽象代数 I 提供自同构群所需的群论；正文的对应及商群用于理解后续代数数论中的域对称性。无限扩张、整数环及理想分解超出本页。
