# 博弈智能审核记录

## 来源

- [GP1] Berkeley CS 188 §3.2 Minimax。2026-11-30（JST）实开，核对 MAX 与 MIN 的递推、终局效用、§3.2.1 Alpha-Beta Pruning 的停止规则，以及 §3.2.2 Evaluation Functions 的截深估计。[极小极大与剪枝](https://inst.eecs.berkeley.edu/~cs188/textbook/games/minimax.html)
- [GP2] Poole、Mackworth《Artificial Intelligence: Foundations of Computational Agents》3e §14.3。2026-11-30（JST）实开，核对 Figure 14.5 前后的博弈树与零和约定、Example 14.7 的逐步剪枝、Figure 14.7 与 Example 14.8 的阈值及返回行为。[完美信息博弈](https://artint.info/3e/html/ArtInt3e.Ch14.S3.html)
- [GP3] Berkeley CS 188 §3.3 Expectimax。2026-11-30（JST）实开，核对机会节点、按分布加权的递推及混合节点说明。[期望极大](https://inst.eecs.berkeley.edu/~cs188/textbook/games/expectimax.html)
- [GP4] Berkeley CS 188 §3.5 Monte Carlo Tree Search。2026-11-30（JST）实开，核对 UCB1 评分、UCT 的选择、扩展加模拟及回传步骤，和按子节点访问数选择根动作的结束条件。[蒙特卡洛树搜索](https://inst.eecs.berkeley.edu/~cs188/textbook/games/monte-carlo.html)
- [GP5] Stanford CS221 2019 春季 Games I。2026-11-30（JST）实开，核对 Game tree、Pruning game trees、Alpha-beta pruning、Move ordering 幻灯片，核对课件页脚的日期和课程标识。[Stanford Games I 课件](https://web.stanford.edu/class/archive/cs/cs221/cs221.1196/lectures/games1.pdf)
- [GP6] Kocsis、Szepesvári《Bandit based Monte-Carlo Planning》。2026-11-30（JST）实开作者提供的论文 PDF，核对 §2.2 Stochastic bandit problems and UCB1 与 §2.3 The proposed algorithm 的置信上界和树内选动作。[UCT 原论文](https://sites.ualberta.ca/~szepesva/papers/ecml06.pdf)

Berkeley、Stanford 和 Poole、Mackworth 教材三套独立教学实现共同使用博弈树、最坏回复和 α–β 界来得到最优根动作。Berkeley 还把截深、机会节点及 MCTS 放在同一章，Stanford 用区间和走法排序解释剪枝，教材区分一般收益与两人零和，并明确递归阈值的传递。UCT 原论文补充探索项与经验回报的依据。本页实例统一用有限纸卡类博弈，以便手算和独立复算。

## 出处核对

- 博弈树节点、终局与效用方向分别对应 [GP5] Game tree、[GP2] Figure 14.5 前后、[GP1] §3.2。全页效用以 MAX 为统一视角。
- α–β 阈值对应 [GP2] Figure 14.7 与 [GP1] §3.2.1。正文重新证明 MAX 直接候选中的 MIN 截断，使用已知精确的父动作值说明保持根值，对等号截断只保留一个经证实的最优动作。正文纸卡数值和三支访问轨迹为项目编写。
- 走法顺序核对 [GP5] Move ordering，截深用评估函数对应 [GP1] §3.2.2。GP-E06 明确先判真实终局，GP-E08 固定树和各 MIN 的叶顺序，只改根访问序。
- 按概率加权的机会节点核对 [GP3] §3.3。GP-E07 在同一组数值上对照已知概率机制与最坏回复，这两种决策的假设各自给出。
- MCTS 的节点统计和访问次数决策核对 [GP4] §3.5，原始单动作探索评分核对 [GP6] §2.2–2.3。Berkeley 课件的均值取行动方视角，本页统一保存 MAX 视角累计回报，在 MIN 选择时给均值取负。正文 c=1、未展开孩子按给定顺序以及固定模拟首动作是可复现的练习约定。

## 复核

运行 `python -X utf8 docs/content-research/checks/game-playing.py`。标准库独立运行普通递归、α–β、深度上限和 MCTS，小整数概率用 `Fraction` 核对。

- 推导和正文例题。遍历三层树的 6561 种三值叶分配置，完整窗口下两种搜索的根值与先遇动作全一致。纸卡例的三支实值 7、4、6，选 A。叶访问从 9 降到 6，读序为 7、9、8、4、8、6。入门期望为 1。
- GP-E01。节点总数 8，叶数 5，选 Q，根值 1。
- GP-E02。四底层 MAX 值 3、7、4、5。两 MIN 值 3、4，根选 B、价值 4，读 8 片叶。
- GP-E03。程序复现三个 (值,下标) `(4,1)`、`(−4,0)`、`(2,0)`，首棵树总调用 15 次。
- GP-E04。PQR 配升序读 5、6、7、2、4。QRP 配降序读 9、8、2、11、10、4、7、6、5。都选 P，值 5。
- GP-E05。读叶 8、9、8，B 截断报上界 8，完整重算才得 2。根值保持 8 且首步为 A。
- GP-E06。深度 1 输出 R、估计 6，深度 2 得 S、值 3。另检查到深度上限的真叶使用终局 5 而非其附加评估 10。
- GP-E07。期望 A=3、B=2，选 A。按最坏回复时选 B、根值 2。
- GP-E08。根顺序 PQR、PRQ、QPR、QRP、RPQ、RQP 分别读 5、5、7、9、7、7 片叶，精确均值 20/3。
- GP-E09。根、A、B、b₁ 的 (访问数,累计回报) 依次为 `(5,2)`、`(3,2)`、`(2,0)`、`(1,1)`。
- GP-E10。正访问的两个分数四舍五入为 1.172、1.517，按均值则 A 较大。零访问代码走优先尝试分支。
- GP-E11。4 轮 A、B 统计为 `(3,1)`、`(1,0)`，选 A。11 轮为 `(5,−1)`、`(6,0)`，选 B。逐轮验证回报轨迹，精确值也选 B、回报 0。
- GP-E12。精确策略选安全动作。对风险回复均匀模拟的期望是 3/5。枚举 125 个独立三样本序列，有 64 个漏掉坏结果，概率 64/125=0.512。

## 待解决

- 页面来源均已核验，等维护者抽查。
- 图谱未见需报告的关系疑点。使用的必要前置为搜索与启发式、概率论。多智能体强化学习、生成对抗网络和多智能体系统的关联在页面中只用于交代后续，不引入其方法作为前置。
