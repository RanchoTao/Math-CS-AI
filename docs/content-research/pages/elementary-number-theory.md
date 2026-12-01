# 初等数论审核记录

## 来源

- [NT1] MIT 6.042J 春季 2015 的《Mathematics for Computer Science》第 8 章。2026-11-30（JST）实开，核对 §8.1 整除定义 8.1.1 与带余除法 8.1.4、§8.2.1–8.2.2 的辗转相除与贝祖等式、§8.4 的素数整除和唯一分解、§8.6–8.7 与 §8.9 的同余与消去。[MIT 教材](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf)
- [NT2] William Stein《Elementary Number Theory: Primes, Congruences, and Secrets》。2026-11-30（JST）实开作者发布页和 PDF。核对 §1.1.1 Definitions 1.1.1、1.1.3 与 Theorem 1.1.6、§1.1.4 唯一性、§1.2.1 素数无限，§2.1 的 Propositions 2.1.13、2.1.15，§2.2 的合并，§2.3 Algorithms 2.3.8、2.3.13，以及 §4.1–4.2 的勒让德符号与欧拉判别。[作者发布页](https://www.wstein.org/ent/) [作者教材](https://www.wstein.org/ent/ent.pdf)
- [NT3] ETSU MATH 3120 §5 Linear Congruences。2026-11-30（JST）实开课程索引和讲义，核对 Lemmas 5.1–5.3、Theorem 5.1 的解个数与 Theorem 5.2 的两两互质版本。[课程索引](https://faculty.etsu.edu/gardnerr/3120/Number-Theory-notes.htm) [第 5 节讲义](https://faculty.etsu.edu/gardnerr/3120/notes-Dudley/Dudley-Section-5.pdf)
- [NT4] MIT Mathematics 的 QR 28 讲义。2026-11-30（JST）实开，核对打印第 3 页 An Algorithm 的贝祖构造及第 4–5 页 Theorems 3–4 的多模数和非互质双模数。[Chinese Remainder Theorem](https://math.mit.edu/~roed/courses/magic/CRT.pdf)
- [NT5] ETSU MATH 3120 §9 Euler’s Theorem and Function。2026-11-30（JST）实开，核对欧拉函数定义、Theorem 9.1、Note 9.A 与 Theorem 9.3。[第 9 节讲义](https://faculty.etsu.edu/gardnerr/3120/notes-Dudley/Dudley-Section-9.pdf)
- [NT6] ETSU MATH 3120 §11 Quadratic Congruences。2026-11-30（JST）实开，核对 Theorems 11.1–11.2 的模平方根计数和欧拉判别、Problem 11.2(b) 的模幂、Theorem 11.4 的换序符号。讲义的 Theorem 11.6 有模 8 余数笔误，正文没有引用这条补充律。[第 11 节讲义](https://faculty.etsu.edu/gardnerr/3120/notes-Dudley/Dudley-Section-11.pdf)
- [NT7] ETSU MATH 3120 §12 Quadratic Reciprocity。2026-11-30（JST）实开，核对 Lemma 12.1 的不同奇素数条件、Theorem 12.4 与上一节定理的两种版本。[第 12 节讲义](https://faculty.etsu.edu/gardnerr/3120/notes-Dudley/Dudley-Section-12.pdf)
- [NT8] ETSU MATH 3120 §3 Linear Diophantine Equations。2026-11-30（JST）实开，核对 Lemma 3.3 与 Theorem 3.1 的整数特解、约化步长及全部解。[第 3 节讲义](https://faculty.etsu.edu/gardnerr/3120/notes-Dudley/Dudley-Section-3.pdf)

三套独立实现都以整除、最大公因数和素因子建立模运算。MIT 的离散数学教材用运算过程追踪余数与线性组合，Stein 把可手算的模幂与较深的二次互反证明接在一起，ETSU 逐节讲不定方程、同余、欧拉函数与二次问题。MIT QR 28 补充了两模数不互质的相容判据。本页把这些整数方法串成计算、回代和反例三个阶段。

## 出处核对

- [NT1] 的带余除法固定非负余数及正除数，§8.2 说明正最大公因数和回代。[NT2] 与 [NT8] 支持用整数线性组合判解，正文严格区分整数解和非负整数解。
- [NT2] §1.1、§1.2.1 及 [NT1] §8.4 支持试除、无限素数、唯一分解。NT-E05 用贝祖等式先证一般互质消去，再推出素数版。复合模数反例由本页自拟。
- [NT2] §2.1 和 [NT3] 支持同时约去同余两项及模数，并且算原模数下的解个数。NT-E06 和 NT-E07 分别回代相容、不相容输入。
- [NT4] Theorem 4 给相容条件和最小公倍数周期。[NT2] §2.2 说明逐对合并。正文自写必要性、约化后的求解及最小公倍数唯一性的五步推导，并保留约化模数为 1 的情形；例题模数、余数和反例均为项目原题。
- [NT5] 给欧拉定理互质条件，且费马互质情形为其素数特例。[NT2] Algorithm 2.3.13 给反复平方。NT-E09 至 NT-E10 的模幂及计数为项目设定。
- [NT2] §4.1–4.2 与 [NT6] 核对勒让德符号与判别，正文只在奇素数模下讨论非零平方。[NT7] 核对交换符号，限定两个不同奇素数，然后另作平方枚举寻找根。

## 复核

运行 `python -X utf8 docs/content-research/checks/elementary-number-theory.py`。直接用整数余数枚举、扩展欧几里得算法、试除及 Python 的精确模幂对照手算。

- 推导。穷举 m、n 取 2 至 16 时的 18225 组标准余数对，以最小公倍数范围内的直接搜索复核。有解 12789 组，无解 5436 组，另检查负代表和一个周期整除另一个的情形。正文例题为模 140 的 89，在一段长度 280 的区间内穷举得到 89、229。
- NT-E01。商 −15、余数 7，改取商 −14 时余数为 −5。入门自检的 52 除以 9 为商 5、余数 7。
- NT-E02。余数依次 92、23、0，贝祖系数为 (−3,4)，最小公倍数 5083。
- NT-E03。特解 (−2,3)，参数步长 (11,−14)。整数网格检查通式；精确取整给出互斥条件 t≥1、t≤0。
- NT-E04。试除输出 `[11,11,13]`、`[13,19]`，核对每个素因子，最大公因数 13、最小公倍数 29887。
- NT-E05。反例乘积 84，gcd(6,21)=3，分别核对合数整除乘积和不整除因子。
- NT-E06。第一题六个余数 4、9、14、19、24、29，第二题为空。
- NT-E07。合并为 80 模 90，改余数后无解。
- NT-E08。先得 17 模 28，最后得 101 模 252，区间内 101、353、605、857。
- NT-E09。用模幂复算中间值 20、23、7，目标余数 20，第二个模幂为 0。
- NT-E10。计算 2、3、6 的倍数分别 36、24、12，直接数互质整数得到 24。模幂各步为 25、49、25，最后为 29。
- NT-E11。八个非零平方余数是 `[1,4,9,16,8,2,15,13]`，13 的根 8、9，3 的八次幂模 17 为 16。
- NT-E12。两次勒让德符号为 −1、1，同余根列表为空及 `[8,11]`。另抽查 40 以下不同奇素数对的乘积关系。

## 待解决

- 页面无待核验条目，等维护者审核。同日打开 Keith Conrad 讲义核对 §2 的互质构造和 §3 的两两互质要求。非互质两个模数采用 [NT4] 的直接表述。[Keith Conrad 讲义](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf)
- 图谱核对未见需改关系。只要求数学证明和初等代数，软件辅助复算属于可选方式。二次互反律用于实例，完整证明留作出处选读。密码方案和素数分布估计属于后续范围。
