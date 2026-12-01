# 数字生命 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Chan 给出连续状态格点模拟和时空测量，Taylor 比较预设保护与自维持的作用，Keramati–Gutkin 从内部偏离定义反馈。三套实现各自覆盖形态、扰动与状态评价。本文的状态不变集、身份条件和所有练习均为合成计算模型。

- [DI-C Lenia — Biology of Artificial Life](https://arxiv.org/pdf/1812.05433)，核对 §2.1.3 式 (7)–(9)、§2.2.3 Pattern Storage、§2.4.2–2.4.3。
- [DI-T Requirements for Open-Ended Evolution in Natural and Artificial Systems](https://www.tim-taylor.com/papers/taylor2015requirements.pdf)，核对 §2.1 Robustly reproductive individuals、§2.2 A medium allowing diversity。
- [DI-K Homeostatic reinforcement learning for integrating reward collection and physiological stability](https://pmc.ncbi.nlm.nih.gov/articles/PMC4270100/)，核对 Results，Figure 1、Equations (1)–(2)。

## 待核验

[Avida 原论文作者 PDF](https://cse.msu.edu/~ofria/pubs/2004OfriaEtAl.pdf) 超时，[eLife 出版页](https://elifesciences.org/articles/04811) 返回脚本挑战，后者在 [PMC 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC4270100/) 核验。

## 复核

运行 `python docs/content-research/checks/digital-life.py`。主例轨迹 21/4、71/16、277/64，偏离 21/64。脚本复算质量、卷积、确认帧 4、净改善 1/4、驱力、半径 3、无扰动偏离 81/128、误差 2、Jaccard 和歧义。E12 检查实验控制。

## 图谱

必要前置为人工生命、世界模型、智能体记忆系统、控制理论，无直接后续。未发现需反馈的图谱疑点。
