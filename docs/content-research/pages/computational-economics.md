# 计算经济学审核记录

## 来源

- [CE-Q] 2026-11-30（JST）实开 QuantEcon 的 Introduction to Supply and Demand，核对 §16.5.4 出清和 Exercise 16.4 的超额需求求根。[市场章节](https://intro.quantecon.org/intro_supply_demand.html)
- [CE-N] 2026-11-30（JST）实开 QuantEcon 的 Using Newton’s Method to Solve Economic Models，核对 §10.3 的一维零点及 §10.4.1 的出清向量方法。本页用二分区间复核一维例。[求根章节](https://tools-techniques.quantecon.org/newton_method.html)
- [CE-G] 2026-11-30（JST）实开 MIT 6.7980 Lecture 1，核对 L1.1 标准形、L1.1.1 占优、L1.1.3 Definition L1.2 和纯偏离条件、L1.2 混合均衡。[MIT 讲义](https://www.mit.edu/~6.7980/nfgs_nash.html)
- [CE-A] 2026-11-30（JST）实开 Roughgarden 的 Stanford CS364A Lecture 2，核对单物品机制、第一价格和第二价格、Claim 4.1 及其平价脚注、Claim 4.2 后的配置剩余。另实开同课程第 3 讲和 Johns Hopkins 的 Theorem 1.3.2 作为旁证。[Stanford Lecture 2](https://theory.stanford.edu/~tim/f13/l/l2.pdf) [Stanford Lecture 3](https://theory.stanford.edu/~tim/f13/l/l3.pdf) [Johns Hopkins 讲义](https://www.cs.jhu.edu/~mdinitz/classes/AGT/Spring2022/Lectures/Lecture1/lecture1.pdf)
- [CE-D]、[CE-P] 2026-11-30（JST）实开 QuantEcon Cobweb §28.5 的稳定性示例及 Finite Markov Chains §13.6、§13.6.2 的平稳分布。仿射价格更新和两状态收益为自拟题。[动态市场章节](https://intro.quantecon.org/cobweb.html) [有限状态章节](https://tools-techniques.quantecon.org/finite_markov.html)
- 2026-11-30（JST）实开 Duke 与 Carnegie Mellon 的计算微观课程页，对照标准形、机制与市场安排。[Duke 课程](https://econ.duke.edu/courses/computational-microeconomics-1) [CMU 课程](https://www.csd.cmu.edu/course/15326/s26)

QuantEcon 把均衡写成可求解的方程，并检查迭代和随机过程。MIT 用最优回应和纯偏离验证有限博弈。Stanford 与 Johns Hopkins 用付款规则解释策略选择。Duke、CMU 的课程同时涉及市场、博弈和机制。页面用这些独立实现建立共同主线，再用自拟数据分开核对模型条件、求解残差与行为预测。

## 出处核对

- [CE-Q] 和 [CE-N] 都明确把出清转成超额需求的根。主例自拟出清残差和二分初值，用准确根和区间分别校验。
- [CE-G] 的有限纯偏离条件给可计算的最大增益。混合组合的两个纯极端都检查，未使用数值误差代替均衡判定。
- [CE-A] 的支付阈值论证限定单物品、私有估值和无保留价，页面单列平价处理。保留价实验另明确定义成交和付款，报告收入与配置价值两个量。
- 仿射更新并非 Cobweb 原模型，只采用其固定点与稳定性比较的思路。平稳行向量依 [CE-P] 的矩阵方程复核。

## 复核

运行 `python docs/content-research/checks/computational-economics.py`。用标准库分数、穷举和固定种子抽样打印主例与每题输出。

- 主例两次二分残差 1/4、−29/16，价格 3.53112887，数量 7.53112887，中点误差上界 1/8。
- CE-E01–E03 核对价格 3、数量 12，线性例三个二分中点，以及有单位楔子时的卖方价 17/5、买方价 22/5、收费 54/5。
- CE-E04–E06 核对两个纯均衡、混合概率 2/3 和 1/3、占优例唯一均衡，以及另一组合的最大偏离 1/2。
- CE-E07–E09 复核两个对手阈值的效用、固定对手下的一价最优报价 7、两组保留价的成交和收入。收入由 9 变 11，配置价值从 21 变 17。
- CE-E10–E11 核对价格误差倍数 0 与 −3/2，平稳分布 (2/3,1/3) 的每期均值 5。CE-E12 穷举得到期望收入 6/5、配置价值 14/5。种子 164 的 20,000 次抽样得 1.2059、2.80245，都与精确值相差小于 3/50。

## 待解决

- Duke 较早的 CPS 196.2 课程存档未返回正文，标为待核验，用可读的学校课程目录做横向对照。[历史课程候选](https://courses.cs.duke.edu/fall07/cps196.2/)
- 未发现需要报告的图谱关系疑点。
