# 模论审核记录

本页为 L4 标准 v2 草稿。正文的关系矩阵、元素、映射与张量算例由本项目编写。

## 来源

2026-11-30（东京）逐一打开原文。Melbourne MAST30005、Conrad 的独立教学讲义、MIT Algebra II 公开课和 The Stacks Project 的教材式章节提供四套教学实现。其中 Melbourne 用模、自由性与挠铺垫主理想整环结构；MIT 把整数商和可逆矩阵操作连起来；Conrad 用映射相容性解释正合列分裂；Stacks 以通用性质构造张量，并定位右正合结论。共同部分是保加法及标量的同态、核/关系与商，以及用矩阵或生成元写可计算表示。

- [MO-R] Lawrence Reeves 的 Melbourne MAST30005 讲义，封面标 2025 Semester 1。核对 Lecture 12 的 Definition 12.1、12.3、12.5、12.6 和核/像，Lecture 13 Definition 13.3，Lecture 14 Definition 14.1，Lecture 15 的 Smith 标准形及 Lecture 16 Theorem 16.1 与 Proposition 16.4。[教师原文 PDF](https://lawrencereeves.github.io/pdf/Algebra_notes_2025_web.pdf)
- [MO-C] Keith Conrad 作者讲义。核对 §1 的短正合列 (1.1)、相容图 (1.2)，§2 Theorem 2.1 的 (2)⇒(3)、(3)⇒(2) 与 Example 2.2，以及 §3 Theorem 3.2 对内部直和的刻画。[分裂讲义 PDF](https://kconrad.math.uconn.edu/blurbs/linmultialg/splittingmodules.pdf)
- [MO-M] MIT RES.18-012 第 21 讲。查读 §21.1 的可逆行列等价、§21.2 的整数格关系商和 §21.3 Theorem 21.4 的欧几里得整环标准形及整除要求。页面只在整数上手算矩阵，PID 的一般结构陈述另核 [MO-R]。[Lecture 21 PDF](https://ocw.mit.edu/courses/res-18-012-algebra-ii-student-notes-spring-2022/mit18_702s22_lect21.pdf) · [MIT 讲义目录](https://ocw.mit.edu/courses/res-18-012-algebra-ii-student-notes-spring-2022/resources/lecture-notes/)
- [MO-T] The Stacks Project §10.12 Tensor products。核对 Lemmas 10.12.2、10.12.3 与 10.12.10、Example 10.12.12。页面用不同系数构造严格非零且非单射的张量化映射，并显式检查后面的像核。[Tensor products](https://stacks.math.columbia.edu/tag/00CV)
- 对照 TIFR 的课程正文中 Remark 1.8 前后的正合列与有限呈示，未用作正文引文。[TIFR 教师讲义](https://mathweb.tifr.res.in/~sandeepv/first_semester_algebra_crude_notes.pdf)

## 出处核对

- 五条定义分别对应 [MO-R] 的模、子模、商和挠，[MO-C] 的短正合列，[MO-T] 的张量构造及泛性质。正文限定含幺交换环，挠子模和一般分解均注明整环或 PID。
- 推导给出右截面构造的双向同构、逆坐标及与两箭头的相容，核回 [MO-C] Theorem 2.1。整数商的行列等价借用 [MO-M] §21.1–21.3，原矩阵和查询向量为本项目自拟。
- 末两题用 [MO-T] 的泛性质自证给定循环模结果，右正合只验原序列张量后的中间与右端。

## 复核

运行 `python -X utf8 docs/content-research/checks/module-theory.py`。脚本用整数矩阵运算、模余数和集合枚举校验主例、每题及项目。关系矩阵的满秩隶属另外用 Cramer 公式整除条件核对。无限对象的结论由题中公式和证明保证。

| 项目 | 已复核结果 |
| --- | --- |
| 主例 | 三次整数行变换给 diag(2,4)，U 的行分别 (2,−1)、(−5,3)，行列式 1。原商共 8 类，(3,1) 变换成 (5,−12)，余数 (1,0)。 |
| MO-E01 | 像 14 类，核为 14ℤ，5 的逆为 3，类 3 的原像 9 mod 14。源 mod 7 的两代表 0、7 给出的目标不同。 |
| MO-E02 | (8,10) 属于子模，(4,7) 不属于。24 个代表互不等价，并通过有界网格的覆盖归约。 |
| MO-E03 | 坐标阶 3、4，元素阶 12，整模零化子的正生成元 36。 |
| MO-E04 | 1 的可选像 0、3、6、9、12、15。取像 6 后，核 {0,3,6,9}，像 {0,6,12}。 |
| MO-E05 | (2,4) 化为 (2,0)，自由秩 1，(5,12) 化为余数坐标 (1,2)。 |
| MO-E06 | 10 个截面，选定提升 (8,4)，核分量 (5,0)。 |
| MO-E07 | 注入像和投影核均 {0,6}，商类 1 只可能提升为 1、7，乘 6 后均得 6。 |
| MO-E08 | 理想 (2) 有 0、2、4、6，零化子 0、4，有限自由模的基数形式排除此例。 |
| MO-E09 | e₁、Te₁、T²e₁、T³e₁ 依次 (1,0)、(0,1)、(2,0)、(0,2)。九个余式互异，多项式 t²+1 在基域的值为 1、2、2。 |
| MO-E10 | 行列变换矩阵的行列式 −1、1，标准形 diag(1,12)，余核 ℤ/12ℤ。 |
| MO-E11 | 双线性模 5 对所有代表及两方加法穷举通过，循环阶 5，3⊗7 对应 1。 |
| MO-E12 | 张量后的乘 4 核 {0,3}、像 {0,2,4}。右边模 2 的核 {0,2,4}，像全部两类。 |
| 项目 | 三组格在 867 个样本上的原始关系判定与简化坐标判定一致。 |

## 待解决

- 所引材料均已核验，无待核验条目。必要前置为抽象代数 II 与线性代数，直接后续为交换代数和同调代数。未发现图谱关系疑点。
