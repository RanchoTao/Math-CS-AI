# 随机过程审核记录

## 来源

四套独立教学实施包括 Rick Durrett 的作者教材、Roland Bauerschmidt 的剑桥 Tripos 讲义、Robert Gallager 的 MIT 正式课程材料与 Hossein Pishro-Nik 的开放教材。Durrett、Bauerschmidt 和 Gallager 都用初值、条件转移和多步分布描述有限状态链，区分不变律与任意初值的收敛。Durrett 用短例程看状态分类，Bauerschmidt 系统导出首次到达方程和周期条件，Gallager 另把连续时间计数、指数间隔和更新反演串在一起。Pishro-Nik 明确定义严格平稳与宽平稳，补上同一边际与联合移位不变之间的区别。本页选择有限状态、计数、二阶关系与更新入门，后续的连续路径构造留给对应节点。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [SP1] [Rick Durrett，Essentials of Stochastic Processes，作者稿 3.9](https://services.math.duke.edu/~rtd/EOSP/EOSP2021.pdf) | 2026-11-30 | §§1.1–1.2 的马尔可夫性质和多步条件概率，§1.4 的行分布、平稳方程与两状态式 (1.8)，§1.6 周期与收敛。通过 Duke 作者地址的重定向打开 PDF 正文。 |
| [SP2] [Roland Bauerschmidt，Cambridge Tripos Markov Chains（Michaelmas 2020）](https://cims.nyu.edu/~bauerschmidt/teaching/mc2020/notes.pdf) | 2026-11-30 | §2 Class Structure，§3 Hitting and Absorption Probabilities 的首次到达和首步方程，§8 Convergence to Equilibrium 的周期示例、定义和收敛定理。 |
| [SP3] [Robert Gallager，MIT 6.262 Poisson Processes](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/3a19ce0e02d0008877351bfa24f3716a_MIT6_262S11_chap02.pdf) | 2026-11-30 | §2.2 的指数间隔定义和 §2.2.1 无记忆，定义 2.2.4–2.2.5 与定理 2.2.2 的增量，§2.2.3 的计数 PMF，§2.3.1 Subdividing a Poisson Process。 |
| [SP4] [Robert Gallager，MIT 6.262 Renewal Processes](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf) | 2026-11-30 | §4.1 定义与式 (4.1) 的计数反演，§4.3 定理 4.3.1 的长期速率及其后关于概率收敛的说明。 |
| [SP5] [Hossein Pishro-Nik，Stationary Processes](https://www.probabilitycourse.com/chapter10/10_1_4_stationary_processes.php) | 2026-11-30 | §10.1.4 的离散严格平稳定义、Weak-Sense Stationary Processes 的均值与相关函数及两类定义关系。 |
| [SP6] [Robert Gallager，Finite-State Markov Chains，作者第 4 章手稿](https://www.rle.mit.edu/rgallager/documents/6.262chap-vbv4.pdf) | 2026-11-30 | §4.1 Introduction 的离散时刻、连续时间的计数过程与样本函数。该手稿的章编号与 MIT 6.262 旧课程材料不同。 |

同日也打开了 [Durrett 作者目录](https://sites.math.duke.edu/~rtd/EOSP/eosp.html)、[Cambridge 2020 讲次范围](https://cims.nyu.edu/~bauerschmidt/teaching/mc2020/index.html)、[MIT 在线教材目录](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/resources/open-textbooks/) 与 [Pishro-Nik 教材入口](https://www.probabilitycourse.com/)，用于确认作者、章标题及版本。

## 出处核对

- [SP6] §4.1 提供整数时刻的随机变量族与连续时刻的计数对比，[SP5] 以多个时刻的联合律定义严格平稳。宽平稳在本页用协方差写，均值恒定时与教材写的相关函数等价。
- 时齐转移和行分布推进由 [SP1] §§1.1–1.2 支持。§1.4 给出两状态固定点式 (1.8)。本文用全概率得到标量递推、减固定点得精确衰减因子，并用任意有限时刻的乘积独立推出严格平稳。展台参数与短路径反算是本项目构造。
- [SP2] §§2–3、§8 支持互通类、首步等式、周期与收敛的区分。有限路径和首达期望题使用自编矩阵；SP-E04 的尾界先证明期望有限，再解两个未知数。
- [SP3] 的定义 2.2.4–2.2.5、定理 2.2.2、§2.2.3 支持泊松增量的定义与参数。§2.2.1、§2.3.1 分别支持等待条件化和独立分类。题中的时间、率与分类概率为原创。
- [SP4] 式 (4.1) 支持用到达时刻反演计数，§4.3 的长期速率结论在正文只用到概率收敛。有限时刻的期望由题设分布求得，SP-E12 的概率界用必要前置中的切比雪夫不等式独立推导。

## 复核

运行 `python -X utf8 docs/content-research/checks/stochastic-processes.py`。Python 3.13.9 本轮运行通过主例与全部 12 题。转移、计数、二阶矩及二项尾使用标准库整数和 `fractions.Fraction`。含指数题按精确系数及指数分开验证，并在有指数条件化时用 `math.exp` 复查。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导与主例 | 对多个初始质量比较前 12 步转移递推和闭式。平稳分布 (2/3,1/3)，前三步占用 3/5、11/25、47/125，枚举跨时刻路径得 33/125。比较同一组三时刻间隔的联合概率在平移后保持。 |
| SP-E01 | 三条两步路径概率 1/12、1/12、1/6，两步到 C 合计 1/3，正好第 2 步首达为 1/6。 |
| SP-E02 | 枚举可达得三个单点类，B、C 闭合。复算固定式 (0,w,1−w) 及从 A 三步 (0,1/4,3/4)。 |
| SP-E03 | 四个正返回时刻 3、6、9、12 与循环解析相符。固定分布均匀，前 6 步各访问 2 次。 |
| SP-E04 | 用二元首步方程解得 16/5、12/5；前 40 项精确尾和及几何余项印证，统一上界 4。 |
| SP-E05 | 枚举两个独立符号，相邻相等概率 1、1/2，协方差 1、0。 |
| SP-E06 | 两类均值 0、方差 1，跨期协方差 0，取零概率 0、3/4。 |
| SP-E07 | 转移概率和二阶矩相减得协方差 1/18、1/72，滞后 2 同为 1 的联合概率 1/8。 |
| SP-E08 | 两段计数参数 1、2，联合 2 exp(−3)，条件概率 4/9。 |
| SP-E09 | 指数差 −2，条件概率 exp(−2)，期望 2/3。 |
| SP-E10 | 两类泊松参数 1/2、3/2，分类计算和固定总数的二项计算都为 (9/16) exp(−2)。 |
| SP-E11 | 枚举离散间隔，从 1 至 4 次的概率依序 4/9、14/27、2/81、1/81，期望 130/81，长期速率 3/7。 |
| SP-E12 | 两个切比雪夫界各 1/20，区间概率下界 9/10；整数组合数计算精确二项双尾均满足界限。 |

## 待核验与图谱

正式引文均打开并核对正文。Durrett 在 Duke 的 [直接 PDF 地址](https://sites.math.duke.edu/~rtd/EOSP/EOSP2021.pdf) 单独打开时一次超时，通过页面所列的 Duke 别名成功读取重定向后的同一正文。Pishro-Nik 的两个旧目录候选 [random_processes](https://www.probabilitycourse.com/chapter10/10_1_1_random_processes.php) 和 [introduction](https://www.probabilitycourse.com/chapter10/10_1_1_introduction.php) 本轮工具均未取到正文，未列入正式来源；使用已读的 §10.1.4 与 Gallager §4.1。

必要前置是概率论、实分析 I。本页使用初等条件概率、方差、弱大数律、极限与几何级数；更新过程只要求基本计数反演，题目无需测度或鞅工具。直接后续 Brownian 运动、扩散模型仅出现在介绍、边界及完成标准。未发现有证据支持的图谱疑点。
