# 近似算法审核记录

## 来源

- [AA-I] 2026-11-30（JST）实开 Chandra Chekuri 的 Illinois CS583 讲义。核对 §1.1.2–1.1.3、§2.2.1、§2.3 的 Claims 2.3.1–2.3.2、Remark 2.2、Definition 2.5，§2.4.2 的 Claim 2.4.3、随机覆盖及费用证明，§2.4.3 的贪心收费与 §3.1.3 的背包缩放。[2021 年讲义](https://courses.grainger.illinois.edu/CS583/fa2021/approx-algorithms-lecture-notes.pdf) [2026 课程目录](https://courses.grainger.illinois.edu/CS583/sp2026/)
- [AA-V] 2026-11-30（JST）实开 Vijay V. Vazirani 作者站教材。核对 §1.1.1 Algorithm 1.2、Theorem 1.3 的极大匹配，§2.1 Algorithm 2.2、Lemma 2.3、Theorem 2.4，§14.1–14.3 的频数、随机与半整数结论，以及 §8.1–8.2 Algorithm 8.2、Lemma 8.3、Theorem 8.4 的缩放和 FPTAS。[作者教材](https://www.ics.uci.edu/~vazirani/book.pdf)
- [AA-W] 2026-11-30（JST）实开 Williamson 与 Shmoys 的电子版。核对 §1.3 Lemma 1.5、Theorem 1.6，§1.4 的集合覆盖对偶和弱对偶，§1.6 的贪心，§1.7 的随机舍入。[作者教材](https://www.designofapproxalgs.com/book.pdf) [发布页](https://www.designofapproxalgs.com/) [下载页](https://www.designofapproxalgs.com/download.php)
- [AA-C] 2026-11-30（JST）实开 Cornell ORIE 634 Fall 2006，核对 Lectures 所列 LP rounding、scaling 等主题。另实开 Stanford MS&E319 对照课程范围。[Cornell 课程](https://people.orie.cornell.edu/dpw/or634/) [Stanford 课程](https://web.stanford.edu/class/msande319/Approximation%20Algorithm/index.html)

三套独立实现都用可行性与最优值界建立近似证明，并以集合覆盖展示松弛和舍入。Illinois 把概率分析、近似方案扩展成较完整的研究生课程。Vazirani 适合跟算顶点覆盖半整数结构和背包缩放。Williamson 与 Shmoys 逐种比较同一覆盖问题的算法。Cornell 旧课程由 Williamson 主讲，作为教材主题与教学顺序的对照。

## 出处核对

- 分数顶点覆盖的阈值推导依赖 [AA-I] §2.3，集合覆盖定理 [AA-W] §1.3 支持频数推广。弱对偶由 [AA-W] §1.4 的可行原始和可行对偶比较给出。半整数存在性来自 [AA-V] §14.3 Theorem 14.5，用来解释有限的格点枚举为什么可算 LP 最优。
- [AA-I] §2.4.2 和 [AA-W] §1.7 将漏覆盖和费用分开分析。本页 AA-E10 自行指定小实例的轮数与马尔可夫阈值。
- [AA-V] §2.1 的贪心收费支持 AA-E07。§8.1–8.2 的缩放证明与算法支持 AA-E11。主例与各练习的输入均为自拟。

## 复核

运行 `python docs/content-research/checks/approximation-algorithms.py`。标准库 Fractions、子集枚举和动态规划相互检验。AA-E10 的指数上界使用浮点比较，离 1/4 有明显余量。

- 主例原始与对偶均为 9/2，整数最优 5，取整费用 7，整数性间隙 10/9，实际近似比 7/5。
- AA-E01–E05 的重点结果为 3/2 与 3/4、路径比值 2、单边带权反例 19/2、路径最优 3、四点完全图比值 4/3 与间隙 3/2。对偶逐顶点查界。
- AA-E06–E08 的贪心和最优费用为 81/10 与 15/2，两种对偶费用为 405/58、486/125。频数例验证给定分数覆盖费用 13/3 和取整费用 10。
- AA-E09 穷举 64 种独立抽样结果，得到单点漏覆盖率 1/16、全局失败并界 3/16、精确失败 5/32、期望成本 15/2。AA-E10 的 4 轮费用阈值 16L 与概率下界 1/2 一致。
- AA-E11 动态规划得缩放值 13、真实收益 26，整数枚举最优收益 27。AA-E12 对全部 64 图验证覆盖与两倍界，63 个非空图的最大实例比值为 2。

## 待解决

- Cornell 旧课程的 PostScript 讲义链接待核验，浏览工具无法读取该格式。正文只引用已打开的课程页面和可读电子教材。[旧讲义候选](https://people.orie.cornell.edu/dpw/or634/techreport.ps)
- 未发现需要报告的图谱关系疑点。
