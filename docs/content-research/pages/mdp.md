# Markov 决策过程审核记录

图谱节点 `mdp` 为 L3 课程节点。页面是 v2 草稿。

## 来源

七条页面地址均在 2026-11-30（JST）打开并阅读所列正文，直接 HTTPS GET 均返回 200。

- [MD1] UC Berkeley CS188 §4.1 `Markov Decision Processes`。核对模型组件列表、按 (s,a,s′) 给出的转移与奖励，以及 §4.1.1 有限时域与折扣、§4.1.2 马尔可夫性。<https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/markov-decision-processes.html>
- [MD2] MIT 6.390 `Intro to Machine Learning` 第 11 章。核对 §11.1 的定义与 Markov property 等式、§11.1.1 的式 (11.2)–(11.4)、§11.1.2 的式 (11.5) 与折扣回报、§11.2.1 的有限时域 Q 递推及 §11.2.2 的已知模型价值迭代。<https://introml.mit.edu/notes/mdp.html>
- [MD3] Stanford CS221 讲义 `Markov Decision Problems`。核对 `The Basic Idea`、`Modeling` 的可用状态、动作和有限树，及 `Inference` 中状态先比较动作、动作再对后继取期望的解释。<https://web.stanford.edu/~cpiech/cs221/handouts/markovDecisions.html>
- [MD4] UC Berkeley CS188 §4.2 `Solving Markov Decision Processes`。核对 §4.2.1 `The Bellman Equation` 中的 V*、Q* 和两者的最大化关系。<https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/solve.html>
- [MD5] UC Berkeley CS188 §4.3 `Value Iteration`。核对从零初始化的时间限制值、同步更新、Bellman operator 的最大范数收缩，以及终止状态的零值和 §4.3.1 `Policy Extraction`。<https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/value-iteration.html>
- [MD6] David Silver `Lecture 2: Markov Decision Processes`，由 Stanford CME241 教学网站托管。核对 `Return`（PDF 第 12 页）、`Value Function`（第 28 页）、`Bellman Expectation Equation` 和 `Bellman Expectation Equation for V`（第 30–33 页），包括用随机策略的各动作概率加权。<https://web.stanford.edu/class/cme241/lecture_slides/david_silver_slides/MDP.pdf>
- [MD7] UC Berkeley CS188 §4.4 `Policy Iteration`。核对 `policy evaluation` 段的给定策略递推或联立方程，以及给终止状态赋继续价值 0 的约定。<https://inst.eecs.berkeley.edu/~cs188/textbook/mdp/policies-iteration.html>

## 成熟实现比较

- Berkeley CS188 从状态和动作的转移图出发，区分状态价值与动作价值，用相同模型示范价值得分、按轮迭代、终止约定及固定策略评估。
- MIT 6.390 分开有限时域和无限折扣时域，强调有限时域的动作选择可随步数变化，并给出逐步使用旧价值的算法。
- Stanford CS221 的入门讲义优先用有限的决策树解释谁先行动、谁提供随机结果，再按最大值和期望交替求解。
- 共同核心是给定状态和动作的随机转移、可累积的奖励、策略的期望价值与最优递推。Berkeley 将奖励写在转移上，MIT 讲义常将即时奖励简写为 R(s,a)，本文统一使用转移条件下的 r(s,a,s′)，相应期望可对 s′ 加权。Silver 的讲义补足随机策略的显式概率权重。各来源的案例及更高级推断内容留在原材料中。

## 出处核对

| 部件 | 原文位置与核对结果 |
| --- | --- |
| 定义「有限 MDP 与马尔可夫性」 | [MD1] §4.1 的组件、转移奖励和 §4.1.2；[MD2] §11.1 条件概率等式交叉核对。本文将每一步的下一状态与奖励一起视为模型给定，题中按转移直接取奖励。|
| 定义「策略、时域和回报」 | [MD2] §11.1 的策略定义、§11.1.1–11.1.2 和式 (11.5) 验证剩余步数及折扣和，正文用 Rₜ₊₁ 记第一笔奖励。[MD6] 第 31 页的策略加权补足随机分配。|
| 定义「状态价值与动作价值」 | [MD6] PDF 第 28 页给起点和首步动作的条件期望，第 31 页给动作权重的状态价值公式。有限时域下标与 [MD2] §11.2.1 的约定相容。|
| 定义「贝尔曼最优算子」 | [MD5] §4.3 在时间限制更新后给同一算子，再讨论收缩；正文明确对终止状态返回 0。|
| 推导 | [MD2] §11.2.1 的 Qₕ* 递推及剩余时域决定最优动作的解释。正文原创写出条件期望上界，并利用可观察的下一状态与有限动作选择构造达到该值的策略。|
| 课内例子 | [MD2] §11.2.1 说明剩余步数会改变动作，正文独立构造订单、终止与等待的概率和奖励，并用该递推找两种时域的选择。|
| 马尔可夫过程的历史误区 | [MD2] §11.1 的 Markov property 条件概率等式。保持当前状态与动作后比较不同前史，正文举信息未入状态的反例。|
| 只看即时奖励的误区 | [MD2] §11.2.1 的首段指出最优动作还取决于剩余时域。正文用自己的两步订单验证。|
| 提前按未来结果选当前动作的误区 | [MD3] `Inference` 区分状态的最大值和已经固定动作后的期望，正文保留这一时间顺序。|
| 终点奖励重复计数的误区 | [MD5] §4.3 示例后的 terminal state 说明，终止后无后续奖励，继续价值为 0；进入时的奖励由转移给定。|

## 复核

在仓库根目录运行 `python docs/content-research/checks/mdp.py`。标准库脚本使用 `Fraction`，以独立路径枚举复核小模型的一步到三步最优值，再执行固定种子的回报模拟。脚本打印课内例子、每道练习和项目样本。

- 推导与例子：同步递推和枚举所有逐阶段确定性策略一致。S 的一步、两步最优值为 `2、5/2`，最优首动作从直接成交变为尝试准备。枚举两步最优策略的路径回报为 `3、1`，权重 `3/4、1/4`，确认终止分支没有多记奖励。
- MD-E01：转移概率补到 1，缺项 `1/6`，即时奖励期望 `4/3`。
- MD-E02：同一旧状态与动作条件下，两种历史中停止概率相差 `1/2`。是否加入冷热后已经充分仍要按命题中的条件分布逐项核对。
- MD-E03：逐笔折扣得到 `5/2`，等权有限回报为 `11`。
- MD-E04：递推和阈值代数计算一致，打平折扣为 `11/18`。折扣 `1/2` 时第二动作给 `10/3`、最优 `4`；折扣 `3/4` 时最优 `29/6`。
- MD-E05：两动作先选后观测的期望各为 `1、3`，先观察后选可以向每个结果配动作，最大期望为 `4`。
- MD-E06：从随机策略和转移先构造两条联立式，用二元方程的精确解得到 `32/15、38/15`，固定首步前进值 `34/15`。
- MD-E07：前三轮 `(S,W)` 为 `(3,2)、(3,7/2)、(29/8,37/8)`，另逐时域枚举策略和路径复算，验证同步计算。
- MD-E08：L 的前三轮值依次 `3/2、7/4、15/8`，所有轮次终止状态为 0。
- MD-E09：再做一轮得到 `31/16`，残差 `1/16`，界 `1/8`；代入固定点方程确认真值 `2`，误差同为 `1/8`。
- MD-E10：五步无折扣回报 `5`，折扣 `3/4` 的无限和 `4`。有限和另用几何恒等式复核，任意 n 的无折扣前缀等于 n。
- MD-E11：设计与测试中的探查值分别 `3、1`，安全值 `2`，沿用旧策略少 `1`。种子 38、同一组 1000 个随机数下成功次数 `781、384`，探查平均 `581/200、23/25`，核对有限模拟与精确期望的区别。
- MD-E12：逐轮核对终止值为 0，S 的一步和两步都为 `3`。人为把后继继续价值设为 3 得 `21/4`，偏差 `9/4`。
- 项目抽查：`p=3/4` 时 `(I,H)` 逐轮是 `(0,5)、(7/8,5)、(63/64,5)`。I 的选项依次为等待、补货、补货。`p=1/4` 时 I 的新最优是每步等待，价值 0，旧三步策略的路径期望为 `−33/64`。对两设定都枚举三步策略，独立确认最优值与终止条件。

## 阶段、边界与待解决

- 已核对必要前置 `probability`，推荐关联 `dynamical-systems`，直接后续 `reinforcement-learning`。正文只用条件概率、期望和简单代数；数值规划读取完整表。模拟固定策略的回报用于检验结果，不从采样结果更新参数、价值或奖励。未发现图谱关系疑点。
- 正式页面来源无待核验项。首次尝试的 Berkeley 单数 `policy-iteration.html` 及 Stanford 旧名 `markovDecisionProcesses.html` 无法读取，随后打开站点中实际存在的 [MD7] 与 [MD3]。Sutton–Barto 作者站 PDF 返回 502；Silver 个人站一条猜测路径不可取，已核验 Stanford 教学镜像 [MD6]。<https://incompleteideas.net/book/RLbook2020.pdf>，<https://www.davidsilver.uk/wp-content/uploads/2020/03/mdp.pdf>
- 页面保持 `draft`，由维护者完成合并前的人工核验。
