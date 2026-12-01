# 表示学习 审核记录

本页为 L4 标准 v2 草稿。课文的有限分类表、坐标变换、任务转换和控制数据均由本项目编写。实验明确冻结编码器，比较预先确定的读出条件。

## 来源

以下一手原文均于 2026-11-30（东京）打开核对。九个入页 URL 的直接 HTTPS 请求同日返回 200。独立教学实现包括 Torralba、Isola、Freeman 的《Foundations of Computer Vision》，Goodfellow、Bengio、Courville 的《Deep Learning》，以及 Pradeep Ravikumar 的 Carnegie Mellon 10-741。MIT Learn 的 6.7960.4x 提供另一个课程评价实例。其余四篇论文用于核对线性探针、等变性、因素可识别性和控制任务。

- [RL1] 《Foundations of Computer Vision》第 30 章。核对 §30.2 的编码—嵌入接口与 Figure 30.1，§§30.3.1–30.3.2 的压缩与预测，§30.4 式 (30.1)，以及 §30.4.1 Figure 30.5 的重构后任务评价。[作者教材第 30 章](https://visionbook.mit.edu/representation_learning.html)
- [RL2] Carnegie Mellon 10-741，Fall 2024，Pradeep Ravikumar。核对课程首页课程号、Course Description 的有用特征与表示目标，以及 Course Goals 的课程取向。补查的 PDF 首页印有 10714，站点标题、网站条目和课程公告链接均为 10741，正文采用官网标识。内嵌课表的抓取只返回标题，未用于章节主张。[课程首页](https://www.cs.cmu.edu/~pradeepr/741/) · [课程纲要 PDF](https://www.cs.cmu.edu/~pradeepr/741/files/Syllabus.pdf) · [公开课表嵌入入口](https://docs.google.com/spreadsheets/d/1zvqRbzmVs3ePVybSNECkrGDcjUcJDhZv_8jkXxPjquE/pubhtml?gid=0&headers=false&single=true&widget=true)
- [RL3] 《Deep Learning》第 15 章。核对 §15.2 Transfer Learning and Domain Adaptation 对共享因素和任务条件的讨论，以及 §15.3 对特征方向和因素解耦的描述。补查同教材第 14 章开头的编码器与解码器。[第 15 章](https://www.deeplearningbook.org/contents/representation.html) · [第 14 章](https://www.deeplearningbook.org/contents/autoencoders.html)
- [RL4] Alain 与 Bengio 原始探针论文。核对 §3.1 区分信息量和线性可分性，§3.2 的 `softmax(W h+b)` 及冻结条件，§3.3 对验证损失的讨论。教材项目采用自己的质心头，未复现论文训练器。[探针论文 PDF](https://arxiv.org/pdf/1610.01644)
- [RL5] Cohen 与 Welling，ICML 2016。核对 §2 Structured & Equivariant Representations 式 (1) 以及输出恒等变换时的不变性，§3 开头的变换平均。[论文 PDF](https://proceedings.mlr.press/v48/cohenc16.pdf) · [PMLR 元数据](https://proceedings.mlr.press/v48/cohenc16.html)
- [RL6] Locatello 等，ICML 2019。核对 §3 Impossibility result 的 Theorem 1、因子化先验条件和无额外假设的不可识别性结论。[论文 PDF](https://proceedings.mlr.press/v97/locatello19a/locatello19a.pdf) · [PMLR 元数据](https://proceedings.mlr.press/v97/locatello19a.html)
- [RL7] Hewitt 与 Liang，EMNLP-IJCNLP 2019。核对 §2 Control Tasks、§2.3 和 Figure 1 中按类型指定随机控制标签的协议。分组泄漏题据同一控制思想另构，样本及结果为本项目自建。[论文 PDF](https://aclanthology.org/D19-1275.pdf) · [ACL 元数据](https://aclanthology.org/D19-1275/)
- [RL8] 《Deep Learning》第 5 章。核对 §5.2 Capacity, Overfitting and Underfitting 中真正分布、可见变量与 Bayes error 的段落，位置在 §5.2.1 之前。[第 5 章](https://www.deeplearningbook.org/contents/ml.html)
- [RL9] MIT Learn 在线课程说明。核对 About this Course 的固定数据划分和冻结编码器评价，以及 What you'll learn 的控制探针目标。[官方课程页](https://learn.mit.edu/courses/course-v1:MITxT%2B6.7960.4x) · [原目录入口](https://learn.mit.edu/courses/course-v1%3AMITxT%2B6.7960.4x)

三套独立材料都把特征视作输入与后续任务之间可评价的对象。同一特征可以为不同任务提供不同信息。《Foundations of Computer Vision》围绕压缩与预测组织重构和实证比较。《Deep Learning》重在跨任务迁移和数据因素。Carnegie Mellon 把有用特征的理论和实际分析结合，安排讲授和论文讨论。MIT Learn 的课程说明给出固定读出和数据划分的对照方法。页面采用这些共同概念，把自监督目标和可学习距离的算法留给相应节点。

同日补查了直接讲解网络视觉表示的作者文章，用于对照应用范围。该文的具体方法与结果未进入正文。[Understanding RL Vision](https://distill.pub/2020/understanding-rl-vision/)

## 出处核对

- 「编码器与嵌入」对应 [RL1] §30.2 Figure 30.1。「重构误差」对应该章 §30.4 的式 (30.1)，已限定向量输入和平方损失。
- 「不变性与等变性」对应 [RL5] §2 式 (1)。课文只用预先指定的输入与输出变换，通过交换和翻转例展示不变性的任务边界。
- 「冻结线性探针」对应 [RL4] §§3.2–3.3。页面只对仿射读取能力与数据口径作判断。固定划分的比较另参照 [RL9] About this Course。
- 「因素解耦」借用 [RL3] §15.3 开头的可分离方向设想，再用有标签的合成因素和干预定义本页判据。可识别性边界经 [RL6] §3 Theorem 1 核对。
- 最小错误推导、数值例均以 [RL8] §5.2 Bayes error 的可见变量设定为依据。有限表逐组最大化、随机化下界和三组计数是本项目展开，适用于只读同一表示且使用零一损失的头。
- 四项误区按次核对 [RL4] §3.1、[RL1] §§30.3.1–30.3.2 与 §30.4.1、[RL5] §2 式 (1) 后以及 [RL6] §3。探针控制题采用 [RL7] §2 按对象分配控制标签的思想，分别验证对象重叠和全留出。

## 复核

执行 `python -X utf8 docs/content-research/checks/representation-learning.py`。用 `Fraction` 比较分类错误、仿射探针、向量变换和重构误差。对条件熵按有限分组使用 `log2`，用独立分解复算。末行输出 `PASS: representation-learning`。

| 项目 | 已复核结果 |
| --- | --- |
| 课文 | 穷举 `8` 种头，最优 `A→1,B→0,C→1`，错误 `1/4`，任一常量头错误 `1/2`。 |
| RL-E01 | 四个嵌入为 `(3,1),(1,3),(1,−3),(−3,1)`。对指定翻转交换坐标，和 `4,4,−2,−2` 保持。 |
| RL-E02 | 平均 `(4,4)`、残差 `(3,−3)`，内积 `0`，再次平均不改变结果。 |
| RL-E03 | 表示分别为 `2,2,3,3`，两项任务最小错误 `1/2`、`0`。 |
| RL-E04 | 最小错误由 `2/8` 到 `3/8`，所有合并后头在原表示上可复现。 |
| RL-E05 | 四点逆变换准确，编码后用仿射符号零错。原坐标严格阈值分类矛盾由解析证明，代码复算两类分数和及小范围参数。两种表示的标签互信息均为 `1` 比特。 |
| RL-E06 | 仅 n 的重构误差与最小分类错误是 `(1,1/2)`，仅 s 为 `(9,0)`。 |
| RL-E07 | 预期质心 `−3,2`、阈值 `−1/2`、输出 `0,1,1,0`，准确率 `3/4`。再以直接平方距离比较，结果相同。 |
| RL-E08 | 干扰读出由 `3/4` 到 `1/4`，稳定读出两边均为 `1`，两边类别比例相同。 |
| RL-E09 | 重叠对象准确率 `1`，全留出对象 D 准确率 `0`，两种分割的 ID 交集按定义复现。 |
| RL-E10 | 四组因素可恢复。混合表示单因素变化 `(2,2)`、`(2,−2)`，对应的分离表示是 `(2,0)`、`(0,2)`。 |
| RL-E11 | 普通准确率均为 `4/5`，平衡准确率为 `11/16`、`1/2`。 |
| RL-E12 | 两表最小错误均为 `1/4`，互信息分别为 `0.188722`、`1/2` 比特。 |
| 项目 | 两任务的实际准确率为 `(1,1)`、`(1,1/2)`、`(1/2,1)`。错误下界依次 `(0,0)`、`(0,1/2)`、`(1/2,0)`，与实测匹配。标签冲突样本比例为 `(0,0)`、`(0,1)`、`(1,0)`，且仅第二种编码在翻转 n 时保持不变。 |

## 待解决

- 入页来源都已打开核对，无待核验条目。CMU PDF 的课程号差异及课表外壳访问情况已在来源处记录。
- 图谱只列深度学习和信息论为必要前置，直接后续是自监督学习、度量学习、多模态学习、世界模型、持续学习。正文的有限概率与小网络例仅用现有前置。自监督目标与可学习的距离函数归后续节点。未发现图谱关系疑点。
