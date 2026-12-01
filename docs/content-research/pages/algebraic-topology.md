# 代数拓扑｜algebraic-topology

## 来源

以下一手材料均于 2026-11-30（JST）实际打开。章节按同一作者或课程归并为三套独立教学实现。

| 实现 | 打开的地址与侧重 |
| --- | --- |
| [ATG]、[ATB]、[ATC] Allen Hatcher《Algebraic Topology》 | [Cornell 作者章节目录](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html)、[第 1 章 The Fundamental Group](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf)、[第 2 章 Homology](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf)、[第 3 章 Cohomology](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf)。先从环路和覆盖构造不变量，接着用单纯模型、奇异链和上链求同调及上同调。 |
| [ATM] MIT 18.905 Algebraic Topology I | [OCW 讲义目录](https://ocw.mit.edu/courses/18-905-algebraic-topology-i-fall-2016/pages/lecture-notes/)与[讲义合集](https://ocw.mit.edu/courses/18-905-algebraic-topology-i-fall-2016/2dad3dd8354992d877fbeca4049817ee_MIT18_905F16_lecture_notes.pdf)。从奇异单纯形及链出发，按边界、同调群、同伦不变性组织。独立于 Hatcher 的章序和单纯计算。 |
| [ATY] J. P. May《A Concise Course in Algebraic Topology》 | [作者书目](https://www.math.uchicago.edu/~may/BOOKSMaster.html)与[开放教材](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf)。第 1 章基础群、第 3 章覆盖及唯一提升，随后用群胚和群作用组织分类。本页取第 3 章最初的定义与提升。 |

共同做法是从连续数据构造代数对象，并明确对象在同伦或映射下如何变化。Hatcher 更重视几何模型和计算，MIT 用奇异链统一同调的构造及性质，May 从提升解释覆盖的关系。本文选用有限有序单纯复形算普通同调，用圆周展示基本群与覆盖之间的联系。

## 出处核对

- 基本群定义定位在 [ATG] §1.1 Basic Constructions 的 Paths and Homotopy 与 The Fundamental Group。诱导同态在同节 Induced Homomorphisms，圆周提升在 Theorem 1.7。楔和及自由群核对 [ATG] §1.2 Van Kampen’s Theorem，查 Theorem 1.20 后书页 43 的圆周楔和计算。题内词与绕数为本页编写。
- 覆盖定义及指定起点的唯一道路提升核对 [ATY] 第 3 章 §1 The definition of covering spaces 与 §2 The unique path lifting property。环路提升与保持端点的同伦用 [ATG] §1.3 Proposition 1.30 及随后 Path Lifting 的说明。五重覆盖的片号和绕数组合是本页实例。
- 单纯边界的定义、两个删除次序的抵消和循环链取商核对 [ATB] §2.1 Simplicial and Singular Homology，书页 105 的 Lemma 2.1 与后文。Hatcher 在此用更一般的 Δ-复形。本页给有限抽象单纯复形排序，再写出两个删点次序的具体下标与符号。再对照 [ATM] 第 1 章 Definition 1.4、Theorem 1.5 与 Definitions 1.6–1.7，奇异链中也有同样的边界关系。
- 主例读法对照 [ATB] §2.1 Example 2.2 起关于表示 n 链、边界及同调类的计算。本页的 K、L、模 2 的选择、两条边环及所有数值均为原创。Euler 示性数和 Betti 数交错和相等也可按本页秩公式将相邻两项消去。
- [ATB] Theorem 2.27 对应单纯至奇异同调的比较，对有限抽象单纯复形用其几何实现。 [ATM] Theorem 6.1 给奇异同调的同伦不变性的链同伦证明。 [ATB] Theorem 2A.1 对应道路连通空间的整数 H₁ 与基本群交换化，AT-E11 在圆周上从生成环路直接计算映射。
- 上链定义、取商误区和 AT-E10 核对 [ATC] §3.1 Cohomology Groups 的书页 197–198。这里的余边界是链边界的对偶。本文取有限单纯模 2 链，配对能降到商空间用 δϕ(c)=ϕ(∂c) 当场推出。另核对 §3.2 Cup Product 作为延伸阅读。

## 复核

运行 python -X utf8 docs/content-research/checks/algebraic-topology.py。整数边界用有符号计数，模 2 链用逐位异或记录并消元；圆周覆盖端点用 Fraction。一般命题依正文的形式证明，脚本检查有限结构与数值。

| 项目 | 复核结果 |
| --- | --- |
| 推导及主例 | 对几个维数逐项检查整数二次边界为 0。主例枚举 32 条 1 链，找到 4 条循环链、2 条边界，zR 在商中非零。Betti 数 (1,1,0)，Euler 示性数 0。 |
| AT-E01 | 提升加法给 3−5=−2，再减 4 得 −6。非零绕数对应非单位类由圆周基本群定理给出。 |
| AT-E02 | 绕数 7、−3 从 2/5 带到 4/5。有限整数样本核对闭合判据，通式由片号模 5 得 k∈5ℤ。 |
| AT-E03 | 相邻逆元栈约简得 b 和非空交换子，指数和依次 (0,1)、(0,0)。 |
| AT-E04 | 定向边界为 [2,4]−[0,4]+[0,2]，再求边界为 0。把符号全改正号后残项为 2[4]−2[0]。 |
| AT-E05 | 所求有序边 [0,4] 两路线分别给 +1、−1，整数二次边界在另外四个维数的代表单纯形上同为 0。对任意余维二面按下标移动证明。 |
| AT-E06 | 加孤立边后 Betti 数 (2,1,0)，Euler 示性数 1。 |
| AT-E07 | 第二面新增边界 zR，两个列向量独立。Betti 数 (1,0,0)，Euler 示性数 1。 |
| AT-E08 | 四面体边界有两个闭合 2 链，其中非零链是全部四面之和。补体前 Betti 数 (1,0,1)，χ=2，补体后为 (1,0,0,0)，χ=1。 |
| AT-E09 | 用相同的 1 链重算在新复形中哪些成为边界，G→K 在 H₁ 上的核是 0 和 zL，像由 zR 生成，K→L 将其送到零。 |
| AT-E10 | ϕ 在 zL、zR 上取 0、1，ψ 在二者上均取 0，且等于顶点 0 上链的余边界。H¹ 的维数为 1。 |
| AT-E11 | 在整数代表及半整数位置核对 −3 与 5 的复合乘数 −15。整数 H₁ 使用与基本群交换化的自然对应。 |
| AT-E12 | 两空间 χ 均为 1，Betti 数分别 (1,0,0)、(2,1,0)。区别同伦型依同伦不变性。 |
| 项目 | 对八个有限复形逐维重算边界乘积和 Euler 恒等式，包含正文指定的四组回放。 |

## 待解决

- 正文无待核验项。Tavily 提取返回用量上限 432，本轮改用直接打开上述原始教材与课程文件完成核验。
- 未发现图谱疑点。点集拓扑提供道路、连续映射和商，群论提供群、同态与商群。模 2 系数在本页当场定义，有限消元沿用群论必要前置中的线性代数方法。高阶同伦群、谱序列和广义上同调留在高级节点。
