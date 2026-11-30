# Monte Carlo 与 MCMC（monte-carlo-methods）

- 阶段与范围。L5，AI 理论。用严格概率论、贝叶斯推断和数值分析作为入门条件，范围从独立积分估计到有限链和序贯粒子更新。
- 共同核心。Owen 用样本均值与随机误差解释积分估计。Levin 与 Peres 用转移核和稳定流量分析马尔可夫采样。Doucet 与 Johansen 将重要性权重推广到依次到来的观测。三者都从目标量出发，说明抽样规则保留何种信息及如何评估数值误差。
- 主要差异。重要性方法主要比较支撑集及权重方差，有限链通过平稳性和可达性构造迭代，粒子算法同时更新样本群与权重。Stan 的手册提供多链比较和误差估计的实用诊断。页面中的基础 R̂ 只用于手算。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MC-O · Owen 第 1–2 章](https://artowen.su.domains/mc/Ch-intro.pdf) | 2026-11-30 | §2.1、§2.2，包含独立均值、方差式 (2.5) 和误差估计 |
| [MC-I · Owen 第 9 章](https://artowen.su.domains/mc/Ch-var-is.pdf) | 2026-11-30 | §9.1、§9.3、§9.5，基本重要性加权、诊断及拒绝采样 |
| [MC-L · Levin 与 Peres 教材](https://pages.uoregon.edu/dlevin/MARKOV/markovmixing.pdf) | 2026-11-30 | §1.3、§1.5–1.6、§3.2.2 式 (3.4)–(3.5)、§3.3 与 §4.3 |
| [MC-S · Stan Reference Manual 2.36](https://mc-stan.org/docs/2_36/reference-manual/analysis.html) | 2026-11-30 | Potential Scale Reduction、拆链与秩化、Effective Sample Size 的定义与标准误 |
| [MC-D · Doucet 与 Johansen 作者稿](https://www.stats.ox.ac.uk/~doucet/doucet_johansen_tutorialPF.pdf) | 2026-11-30 | §3.3–3.5，含系统重采样；§3.5 后的有效样本量准则 |
| [Stan 2.31 旧版 ESS](https://mc-stan.org/docs/2_31/reference-manual/effective-sample-size.html) | 2026-11-30 | 旧版定义对照，正文统一采用已核对的 2.36 位置 |
| [Hastings 原论文](https://www.probability.ca/hastings/hastings.pdf) | 2026-11-30 | 候选原论文 PDF 已打开；页面式号来自已定位的 MC-L |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/monte-carlo-methods.py`。用有理数复算质量、期望、方差、矩阵转移、分链方差和粒子权重；用向量乘矩阵核对链的有限步结果，用二分搜索复算系统重采样。浮点数仅用在平方根和输出小数。

| 项目 | 结果 |
| --- | --- |
| 主例 | P 的三行通过核对，π 为 (1/6,1/3,1/2)，三对流量 1/8、1/24、1/6，目标期望 4/3 |
| MC-E01–E04 | 独立标准误 1/25，减半需 400 样本；积分 1/3、估计 7/24；重要性与直接采样方差 9/4、3/4；提议不覆盖时输出 0 |
| MC-E05–E09 | 拒绝采样接受率 5/8；C→B 接受率 4/9，给定随机数输出 B、C；两步 B 概率 3/4；可约链及周期链前三步通过；吉布斯联合量 1/3，边际 7/12 |
| MC-E10–E12 | 链 ESS 100、标准误约 0.1；基础 R̂²=57/4；粒子概率 3/4、权重 ESS 16/5、系统重采样祖先 (1,3,3,4) |

## 图谱关系

核对必要前置和直接后续。本节点无直接后续；高维采样和粒子平滑作为知识范围边界。本轮未发现须报告的疑似关系错误。
