# 强化学习（reinforcement-learning）v2 审核

2026-11-30（日本时间）打开一手课程、讲义和教材入口。L4 页练习轨迹回报、表格价值更新、探索、策略梯度和对照评价。正文的两动作环境及练习记录为原创。

## 三套独立教学实现

| 实现 | 核验内容与取舍 |
| --- | --- |
| Stanford CS234，2026 年冬 | 日程实见 Policy Evaluation、Q-learning and function approximation、Policy Search，以及 Exploration 和 Offline RL。课程从表格例子进到函数近似与现代专题，本页保留前半的共同更新规律，离线或专用方法由其他节点展开。[课程安排](https://web.stanford.edu/class/cs234/) |
| UC Berkeley CS188 在线教材 | 第 5 章先定义强化学习任务，分别介绍 Model-Based、Model-Free 与 Exploration and Exploitation。§5.3 给直接估计、TD、Q-learning 与近似方法，本页用相同的样本输入核对目标差异。[目录](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/) [§5.1](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/rl.html) [§5.3](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/mfl.html) [§5.4](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/eae.html) |
| David Silver 强化学习公开课 | 作者教学页分别列 Introduction to Reinforcement Learning、Model-Free Control、Policy Gradient Methods 和 Exploration and Exploitation。本页取策略、梯度与基线的原推导思路，用固定长度轨迹重新整理，并用原创单步例子跑通。[教师主页](https://davidstarsilver.wordpress.com/teaching/) [第 5 讲](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-5-model-free-control-.pdf) [第 7 讲](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-7-policy-gradient-methods.pdf) [第 9 讲](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-9-exploration-and-exploitation.pdf) |

三套课程共同从轨迹反馈、价值估计和探索扩展到控制。Berkeley 着重表格方法，Silver 明确把价值和策略梯度的计算并列，Stanford 整合函数近似与离线探索课程。Sutton、Barto 第 2 版的出版社详情也列出表格在线学习、函数近似和策略梯度的层次，供了解全书结构。[官方出版详情](https://mitpress.mit.edu/9780262039246/reinforcement-learning/)

## 本轮打开的网址及逐条定位

所有已核验条目于 2026-11-30 打开。课程与教材入口在上一节列出。

| 标签 | 核对位置 |
| --- | --- |
| RL-V | §5.3.1 Direct Evaluation 用沿轨迹从某状态累积回报的平均估计价值。§5.3.2 给出从当前奖励与下一状态估计构成的一步目标。§5.3.3、§5.3.4 分别讨论表格和近似动作价值。定义、第一条误区和价值练习采用这些位置。[原文](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/mfl.html) |
| RL-F | Lecture 5 的 On and Off-Policy Learning 对照用于采样和学习的策略。同讲 Updating Action-Value Functions with Sarsa 使用实际下一动作，Q-Learning 使用下一状态价值的最大项。定义和第二条误区按这里核对。[原 PDF](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-5-model-free-control-.pdf) |
| RL-P | Lecture 7 的 Likelihood Ratios 给出对数概率梯度恒等式，Monte-Carlo Policy Gradient (REINFORCE) 用实际回报构造样本。本页有限轨迹推导逐项写出环境因子何时可移除。Reducing Variance Using a Baseline 说明动作无关基线项的期望为零，例题数字自编。[原 PDF](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-7-policy-gradient-methods.pdf) |
| RL-X | §5.4.1 ε-Greedy Policies 实见 ε 随机探索和剩余概率下选择当前策略，页内再明确并列规则。[原文](https://inst.eecs.berkeley.edu/~cs188/textbook/rl/eae.html) |

## 复核

从仓库根目录运行 python docs/content-research/checks/reinforcement-learning.py。精确值通过标准库 Fraction 复算，策略梯度还使用中心差分独立验证。项目是小的确定性环境，训练动作由固定种子产生。

| 对象 | 复核方法与结果 |
| --- | --- |
| 正文例题 | 对 J(θ) 中心差分，核对精确梯度 3/4。原始样本 −1、5/2，加基线后均为 3/4。两个分布方差分别 49/16、0，得分均值 0。 |
| RL-E01 | 倒序累积得 3/2、5、2。 |
| RL-E02 | 按两种访问规则取均值，得 4、3。 |
| RL-E03 | 非终止目标、误差、新值为 5、4、2。终止分支为 2、1、5/4。 |
| RL-E04 | Sarsa 目标 1/2、新值 5/4，Q-learning 目标 5/2、新值 9/4。 |
| RL-E05 | 两部分相加为 1/10、9/20、9/20，和为 1。 |
| RL-E06 | 逐次表格写入 1、2、2，最后两条已更新的值均为 2。 |
| RL-E07 | 两样本得分 −3/4、1/4，期望 0，乘回报后期望梯度 −3/4。 |
| RL-E08 | 两个梯度上升样本推进到 1/2、−1/5。 |
| RL-E09 | 初值预测 2，梯度 (−2,1)，新参数 (6/5,−1/10)，新预测 5/2。 |
| RL-E10 | A、B 均值 5、6，配对差 4、−4、3，均差 1。 |
| RL-E11 | 实际回报 4、5，任务完成分别为真、假。 |
| RL-E12 | L 的日志均为 2，R 两个未见奖励设定分别使 L、R 胜出。 |
| 项目 | 三个固定配对训练种子统一跑 300 回合。ε=0 的贪心评估均得折扣回报 1、未完成且只访问一种状态动作。ε=0.25 均得 18/5、完成并访问四种状态动作。此结果限于该可穷举的两状态环境。 |

## 待核验与图谱

- Sutton、Barto 的作者教材入口从 HTTP 跳转到 HTTPS 后仍返回 502，收为待核验项。已核对出版社页面的版本、作者和全书分部概述，未给不可读入口编造章号。[待核验入口](https://incompleteideas.net/book/the-book-2nd.html)
- 必要前置为 Markov 决策过程、机器学习与最优化。页内直接使用折扣回报、表格值和梯度一步更新，未发现具体关系疑点。
