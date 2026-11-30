# 鞅论（martingales）

- 阶段与范围。L5，概率、随机与动力系统。以测度概率论为图谱前置，限于离散时间过滤、停时和收敛。
- 四套实现及共同核心。Durrett 第 4 章系统覆盖条件期望、极大不等式、收敛和停时；Lalley 将可预测变换与有限停时用代数恒等式相连；Pitman 用首次越界讨论 Doob 极大界；Sheffield 的讲义在收敛和一般停时中强调一致可积性。共同核心是给定滤过逐步取条件期望，先证明有限对象的恒等式，再核对路径和期望的极限条件。
- 主要差异。Durrett 具体计算游走击中概率和期望时间，Lalley 进一步联系 Wald 型恒等式，Pitman 把极大界用于矩控制，Sheffield 还提到反向鞅和一般停时。本页仅使用离散的线性、二次过程，小规模计算由吸收方程和枚举独立核验。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MT-D · Rick Durrett, Probability: Theory and Examples](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf) | 2026-11-30 | §4.1 条件期望、§4.2 鞅定义与 Examples 4.2.1–4.2.2、4.2.13，Theorem 4.2.9、4.4.1、4.4.2、4.4.4；§4.6 Theorems 4.6.3、4.6.7 与 §4.8 Theorem 4.8.7 |
| [MT-L · Steven Lalley, Discrete-Time Martingales](https://galton.uchicago.edu/~lalley/Courses/383/Martingales.pdf) | 2026-11-30 | §1.1 条件定义、§2.1 Proposition 4 可预测变换、§3 的可选采样和 Wald 恒等式 |
| [MT-P · Jim Pitman, STAT 205 Lecture 19](https://www.stat.berkeley.edu/~pitman/s205f02/lecture19.pdf) | 2026-11-30 | Theorem 19.1 与无界停时反例，Theorem 19.2 与首次越界证明 |
| [MT-S · Scott Sheffield, MIT 18.175 Lecture 29](https://ocw.mit.edu/courses/18-175-theory-of-probability-spring-2014/e5f4561a755f41590d1d064faaff90ca_MIT18_175S14_Lecture29.pdf) | 2026-11-30 | Martingale convergence theorem 与 General optional stopping theorem |
| [Durrett 教师站旧入口](https://math.duke.edu/~rtd/PTE/PTE5_011119.pdf) | 2026-11-30 | 可跳转到已核对的 Duke 正文，页面使用落地地址 |

## 待核验

- Williams 的 Cambridge 课程章入口已打开，未以完整章内定理作为页内证据，章内详细位置留作待核验。 [Cambridge 章节入口](https://www.cambridge.org/highereducation/books/probability-with-martingales/B4CFCE0D08930FB46C6E93E775503926/martingales/A7D849DD4A361B50BEA34A631AD79A45)

## 复核

在仓库根目录运行 `python docs/content-research/checks/martingales.py`。脚本用标准库有理数精确求解有限吸收链，检查多个截断下的停时恒等式，穷举有限树与升高的尾阈值。无限时间结论由页内极限和尾部证明给出，有限算例与该证明相互核对。

| 项目 | 结果 |
| --- | --- |
| 主例 | 解吸收方程得概率 4/9、5/9，二次矩 36，期望 20；截断上限 0、1、5、20、80 时恒等式精确成立 |
| MT-E01–E04 | 两分组均值 3、2，整体 5/2；三步条件概率树；线性漂移 1/3 及对应路径；平方与补偿后的期望 7、4 |
| MT-E05–E08 | 可预测路径结果 −2，提前获知的规则给 3；截断期望 11/4 和位置期望 0；另一吸收链给 2/7、10；逐个验证有限区间的 k/(k+1) 和 k |
| MT-E09–E12 | 极大事件 1/4、小于 4/9；一期极大矩 17、上界 52；三期方差 21/64、绝对尾 1/8；第三期取 27 的概率 1/27，一致尾期望检验为 1 |

## 图谱关系

本轮未发现须报告的疑似错误。随机积分与 Itô 公式作为直接后续，本页用可预测变换和停时说明衔接。
