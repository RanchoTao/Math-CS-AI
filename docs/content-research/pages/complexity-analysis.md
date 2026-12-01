# 复杂度分析审核记录

## 来源

- [CA1] MIT 6.006 春季 2020 Recitation 1。2026-11-30（JST）实开，核对第 1 页 Algorithms 的问题和算法、第 2 页 Efficiency、第 3 页 O、Ω、Θ 和已排序数组示例、第 4 页 Model of Computation 的机器字模型。[MIT OpenCourseWare 讲义](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/c6d8f06c6f11e3342633dec85498f551_MIT6_006S20_r01.pdf)
- [CA2] UC Berkeley CS 61B 春季 2026 Discussion 07 Asymptotics II。2026-11-30（JST）实开，核对第 1 页 §1 的 Asymptotic Notation Recap、contains 的输入情形、Useful Sum Formulas 及 Analyzing Recursive Functions。另实开官方课表，确认渐近分析讲次和该讨论课。[讨论讲义](https://sp26.datastructur.es/assets/discussions/cs61b-sp26-disc07.pdf) [课程主页](https://sp26.datastructur.es/)
- [CA3] Cornell CS 3110 More Amortized Analysis。2026-11-30（JST）实开，核对开头对输入分布的区分，以及 Binary Counter、Queue、Potential Functions (Physicist’s Method) 小节。页面题头是 Recitation 17，引用采用正文题头。[Cornell 讲义](https://www.cs.cornell.edu/courses/cs3110/2008fa/recitations/rec23.html)
- [CA4] MIT 6.006 春季 2020 Problem Session 2 Solutions。2026-11-30（JST）实开，核对第 1 页 Problem 1-1(a) 对递归树按层、按节点与按叶计数的推理。[MIT OpenCourseWare 题解](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/82d7668dde8dcfe0ae2d89cfeeeb9adc_MIT6_006s20_prob2sol.pdf)
- [CA5] Cornell CS 3110 开放教材第 9.2 节 Amortized Analysis。2026-11-30（JST）实开，核对 §9.2.1 固定增长量与倍数增长、§9.2.2 队列模型以及 §9.2.3 势能。教材队列示例的操作计费口径与本页不同。[Cornell 开放教材](https://cs3110.github.io/textbook/chapters/ds/amortized.html)
- [CA6] UC Berkeley CS 61B 春季 2026 教材 §11.6 Summary。2026-11-30（JST）实开，核对指定输入规模和所计动作的分析步骤。[CS 61B 教材](https://cs61b-2.gitbook.io/cs61b-textbook-spring-2026/11.-asymptotics-i/11.6-summary)
- [CA7] Cornell CS 2110 春季 2026 第 6 讲 Recursion。2026-11-30（JST）实开，核对 Recursion on Arrays 的原数组视图与复制讨论，以及 Space Complexity 中活动调用记录和可回收空间的区分。[Cornell 第 6 讲](https://www.cs.cornell.edu/courses/cs2110/2026sp/lectures/lec06/)

MIT、Berkeley 和 Cornell 的实现都先指定被计工作的对象，再把计数变成增长界。MIT 明确机器字模型并在题解中展开递归树，Berkeley 集中练习同规模输入的情形和循环计数，Cornell 用计数器和队列说明一串操作的总成本。Cornell CS 2110 另补充了峰值空间。本页从这些做法取共通方法，用自己的输入、计费条件和操作轨迹串联。

## 出处核对

- [CA1] 与 [CA2] 分别支持渐近界的正式定义和分别分析最优、最坏输入的必要性。[CA3] 开头提供对输入分布的区分，CA-E04 的分布由本页明定。CA-E05 的逐位置模型与不可区分输入为本页论证，列明了确定性和必须总正确的条件。
- [CA1] 第 4 页与 [CA6] §11.6 支持先选输入表示、单位动作与规模。CA-E03 将数值转成位数，仅在给定的比较、乘法计费模型下讨论次数。
- [CA4] 与 [CA2] 支持逐层加工作量，两个题目的递推、起点和数值由本页编写。[CA7] 支持同时活动调用的空间口径，CA-E06 的存储单元和副本保留时间由题目规定。
- [CA3] 支持两栈行为、只数推弹、势能取第一栈长度的两倍。正文另外推导任意合法有限前缀的精确式 3E+D−2I，原创例题写出两个搬运时点和每步成本。CA-E10 自拟非零起点的翻转轨迹，并用同一讲义的总量法核对零初态的界。
- [CA5] §9.2.1 支持固定增量与倍增的数量级比较。CA-E11 自定起始容量、增量和追加数。CA-E12 自定两个成本函数，用整数根解析说明交叉区间。

## 复核

运行 `python -X utf8 docs/content-research/checks/complexity-analysis.py`。脚本用整数、`Fraction` 和逐步状态模拟复算，输出的是计费模型中的次数。

- 推导。穷举长度 1 至 12 的 1911 个合法放取序列，对照参考队列的每次取值、推弹总数与势能式。同时验证每步平均成本介于 1 和 3。正文八步取出 a、b、c、d，成本 `[1,1,5,1,1,1,5,1]` 共 16，平均 2。另验证集体搬运的一步成本与全段成本。
- CA-E01。逐项核对常数 7、19 和起点 1，构造四个给定正系数的三次下界反例。一般结论用正文不等式证明。
- CA-E02。七批成本为 3 至 9，总数 42。逐项生成检查 `n(n+5)/2`。
- CA-E03。边界 80、81 分别运行 4、5 步，核对停止幂次和二进制位数界。
- CA-E04。三次查找用 1、5、6 次比较，加权平均 33/8。推广式 `(5n+3)/8` 用精确分数复算。
- CA-E05。两个五位输入在相同四次读取中不可区分，正确答案相反。枚举尺寸 5 的所有位串检查逐读算法给出的上界。
- CA-E06。不复制峰值 18，副本额外 31，复制峰值 49。对多组二的幂核对总调用空间和副本和。
- CA-E07。n=8 时 27 个叶，累计工作 80。递归计算与等比和对照。
- CA-E08。n=16 时总工作 34，递归计算和精确式一致。
- CA-E09。取到 h、i，实际成本依次为 1、1、5、1、1，实际共 9，剩余势能 2，摊还共 11。
- CA-E10。八步翻转为 `[2,1,4,1,2,1,3,1]`，和为 15。对零起点的 1 至 199 步逐次复核按位计数界。
- CA-E11。固定增量复制 20 项，容量 10。倍增复制 14 项，容量 16。逐次模拟对照两条通式或界限。
- CA-E12。三组成本为 `(390,401)`、`(570,545)`、`(750,761)`。B 严格较省的整数为 11 至 19，10 和 20 持平。逐值枚举与因式分解一致。

## 待解决

- 页面无待核验条目。正文与可执行复核已完成，等待维护者审核。
- 图谱核对未见需改关系。入门自检只用数学证明和数列与递推。算法、队列与调用过程的规则均先在文中说明。具体算法设计、数据结构接口和复杂度类分别留给对应节点。
