# 无模型强化学习｜model-free-rl

## 来源

下列采用的作者教材、课程讲义和官方文档均于 2026-11-30（JST）实际打开。教学实现按 Sutton–Barto、David Silver、Stanford CS234、Berkeley CS 185/285 计数，同一讲师的多讲不重复计数。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Richard S. Sutton、Andrew G. Barto | [MFB 第二版工作稿原文](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf?TB_iframe=true&height=512.1&width=921.6)由 Stanford 课程公开托管，题名页写明 Second edition, in progress。[MIT Press 出版条目](https://mitpress.mit.edu/9780262039246/reinforcement-learning/)另核对高层出版信息。正文引用采用工作稿章、节和式号。 |
| David Silver | [课程教师目录](https://davidstarsilver.wordpress.com/teaching/)、[MFP Lecture 4](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-4-model-free-prediction-.pdf)、[MFC Lecture 5](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-5-model-free-control-.pdf)、[MFA Lecture 7](https://davidstarsilver.wordpress.com/wp-content/uploads/2025/04/lecture-7-policy-gradient-methods.pdf)。分别用完整回报与 TD 做预测，隔离行为和目标策略，再把 TD 误差带入 Actor–Critic。 |
| Stanford CS234 | [MFS Emma Brunskill Lecture 4](https://web.stanford.edu/class/archive/cs/cs234/cs234.1224/CS234Win2019/slides/lecture4_postclass.pdf)，首页明列 Winter 2019 并说明与 Silver 的讲次关系。讲义使动作覆盖、收敛条件、最大化偏差可逐项比较。另打开 [CS234 课程主页](https://web.stanford.edu/class/cs234/)核对教材入口。 |
| Berkeley CS 185/285 | [MFR Section 4: DQN and Soft Actor-Critic](https://rail.eecs.berkeley.edu/deeprlcourse/static/sections/section-4.pdf)，从表格 Q-learning 过渡到回放与目标网络。另核对 [Berkeley CS 285 课程页](https://rail.eecs.berkeley.edu/deeprlcourse-fa22/)和 [Lecture 6: Actor-Critic Algorithms](https://rail.eecs.berkeley.edu/deeprlcourse/static/slides/lec-6.pdf)的 Part 3。 |
| Farama Foundation | [MFT Gymnasium Handling Time Limits](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/)，直接核对终止、截断与是否保留后继价值。 |

稳定主干是从采样回合和单步转移构造价值目标，用持续探索覆盖状态动作，再分开比较行为策略及目标策略。Sutton–Barto 系统区分预测、同策略和异策略控制，Silver 强调值函数和策略更新的形式差异，Stanford 细讲覆盖与估计偏差，Berkeley 从控制目标延伸到函数逼近与数据复用。正文保留 Actor–Critic 与回放的必要机制，具体连续控制算法留作专题。

## 出处核对

- [MFP] Lecture 4 第 5–7 页给蒙特卡洛估计、首次访问、每次访问，第 11 页给常步长增量形式，第 13 页 MC and TD 对照目标与误差。[MFB] 工作稿 §5.1 Figure 5.1 及 §6.1 式 (6.1)–(6.4) 给对应公式与 Bellman 期望。主推导明确使用更新前的表、Markov 条件及终止标记，期望目标差的逐式推导为本页编写。
- [MFC] Lecture 5 第 20 页 Updating Action-Value Functions with Sarsa、第 36 页 Off-Policy Control with Q-Learning 与 [MFS] 印刷 35/52 式 (2)–(3) 分别核对实际选取动作与贪心取值。[MFB] §6.4–6.5 采用一致定义，Figure 6.12 把真正终止项设零。主例、MF-E04、MF-E05、MF-E11 的分拣转移与初始化数值由本页设计。
- [MFT] 的 Termination、Truncation、Importance in learning code 与 Solution 核对 MF-E03 的两类边界。脚本只使用 Python 标准库，不需要环境框架。
- [MFC] Lecture 5 第 11 页明示 ε-贪心含均匀随机分支。[MFS] 33/52 和 40/52 分列 SARSA 与 Q-learning 的表格收敛条件，42–43/52 分列最大化偏差与双估计。本页 MF-E07 使用均值不等的两个动作，独立评分所选动作可低于最优动作的值。
- [MFA] Lecture 7 第 31 页 Estimating the Advantage Function (2) 给真实价值下的条件期望，第 33 页给一步 TD 误差驱动的策略更新。MF-E08 的二元 logit 和两个步长是本页自行选定的计算。
- [MFR] Section 4 §2.1–2.2 明示先进先出回放与慢速目标网络的区别，MF-E09 用三个条目验证淘汰及覆盖。MF-E10–MF-E12 的冻结评估、固定日志和两个未覆盖环境均为本页合成。

## 复核

运行 python -X utf8 docs/content-research/checks/model-free-rl.py。折扣、权重和表格更新使用 Fraction，二元策略概率以指数函数复算，有限联合分布完整枚举。脚本同时确认十二题题号和三段格式。单页 JSON schema 无错误，拟登记摘要的 C01–C11 预检全部通过。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导与例子 | 红槽路径的四个目标为 1/2、7/2、5/4、5；新值为 3/4、9/4、9/8、3；终止目标都是 −2。 |
| MF-E01 | 首次与每次访问 X 的均值分别为 13/4、3/2。 |
| MF-E02 | 先红后蓝最终为 (17/8,3)，先蓝后红为 (29/8,1)。 |
| MF-E03 | 终止正确更新 −3/2，误读虚构终止值会得 3；非终止采集截断目标为 7/2。 |
| MF-E04 | 蓝、红概率分别为 3/4、1/4，SARSA 期望目标 65/16，新值期望 81/32，目标差 15/16。 |
| MF-E05 | 选红时 SARSA 和 Q-learning 新值是 9/8、3；选蓝均为 3；终止红均为 −3/2。 |
| MF-E06 | 纯贪心访问 (4,0)，表值 (1,0)。带探索时四次均未访问 B 的概率为 6561/10000。 |
| MF-E07 | 两动作均值 1、0，最大估计期望 7/4，独立评分期望 3/4。 |
| MF-E08 | δ=1，新 V=3/4，新 logit=1/10，概率 0.52497919。 |
| MF-E09 | 缓冲仅保留红、蓝两条终止转移，均匀目标期望 2，无法再采到 W。 |
| MF-E10 | 贪心平均 13/2，保留探索平均 5，差 3/2，Q 表未更新。 |
| MF-E11 | 四个回合的更新序列为 (5/4,5,1/2,13/2) 与 (5,5,13/2,13/2)。 |
| MF-E12 | 两份 A-only 日志字面相同，真实最优动作与回报分别为 A、2 和 B、7。 |

## 待解决

- 正文没有待核验来源。Tavily 返回 432 后改从作者与学校直接打开全文。[教材作者入口](https://incompleteideas.net/book/the-book-2nd.html)、[RLbook2020](https://incompleteideas.net/book/RLbook2020.pdf)、[带 www 的 RLbook2020](https://www.incompleteideas.net/book/RLbook2020.pdf)、[精简稿](https://incompleteideas.net/book/RLbook2020trimmed.pdf)、[2018 PDF](https://incompleteideas.net/book/RLbook2018.pdf)及 [Stanford 无查询参数 PDF](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf)的浏览提取返回 502 或超时。已从带查询参数的 Stanford 链接阅读工作稿。另尝试 [MIT Press 的辅助出版条目](https://mitpress.ublish.com/book/reinforcement-learning-an-introduction-2)超时、[理论教材候选旧 PDF 路径](https://rltheorybook.github.io/rltheorybook_AJKS.pdf)返回 404，正文未采用。
- 未发现图谱关系疑点。强化学习先修提供策略、状态价值和折扣回报。页面专注使用交互样本更新，固定离线数据的进一步学习及显式动力学规划按同群节点分工。图谱没有直接后续。
