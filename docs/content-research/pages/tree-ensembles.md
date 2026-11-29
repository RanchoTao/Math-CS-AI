# 树模型与集成学习审核记录

## 来源

2026-11-30（东京时间）打开三套独立成熟教学实施。Cornell CS4780/CS 3/5780 用阈值和纯度建立树，再用重采样和子特征解释森林。Stanford CS229 用平均的协方差项解释 Bagging，继而从前向加法模型讲提升。scikit-learn 用户指南把树分裂、随机化森林和正则化提升对应到可运行训练流程，并明确若干聚合约定。共同核心为贪心树分裂、重采样集成、随机森林与迭代拟合当前误差。另核对 Breiman 与 Cutler 的算法说明。原始硬投票与 scikit-learn 的概率平均在 TE-E08 分别计算。例题与主推导的参数由本项目编写。

- [TE-C] Cornell CS 4780 课程讲义 17，核对 Impurity Functions 的 Gini impurity 与加权分裂公式。2026-11-30。[Decision Trees](https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/lecturenote17.html)
- [TE-O] Cornell CS 3/5780 课程讲义 18，核对 Bagging 重采样、Out-of-bag error 及 Random Forest。2026-11-30。[Bagging](https://www.cs.cornell.edu/courses/cs3780/2026sp/lectures/lecturenote18.html)
- [TE-S] Stanford CS229 秋季讲义，核对 §1.2 的方差与 §2.3–2.4 的逐步提升。2026-11-30。[Ensemble Methods](https://cs229.stanford.edu/notes_archive/cs229-notes-ensemble.pdf)
- [TE-T] scikit-learn 官方用户指南，核对 §1.10.7 的分裂与停止、§1.10.7.1 的分类比例、§1.10.7.2 的回归叶均值、§1.10.9 的剪枝。2026-11-30。[Decision Trees](https://scikit-learn.org/stable/modules/tree.html)
- [TE-G] scikit-learn 官方用户指南，核对 §1.11.1.2.3 的分阶段负梯度与均值初始化、§1.11.1.2.5 的学习率、§1.11.2 自助聚合及随机森林中硬票和平均概率的区别。2026-11-30。[Ensembles](https://scikit-learn.org/stable/modules/ensemble.html)
- [TE-F] Breiman 与 Cutler 的 Random Forests，核对 Overview 的采样、随机特征和投票，The out-of-bag (oob) error estimate 的逐记录评估。2026-11-30。[算法说明](https://www.stat.berkeley.edu/~breiman/RandomForests/cc_home.htm)
- 查阅 Stanford CS229 的决策树补充讲义、Cornell 春季课程安排及 ISL 出版官网的章节总览，确认教学边界，精确定位使用正文六条来源。2026-11-30。[Stanford 树与集成讲义](https://cs229.stanford.edu/notes_archive/rf-notes.pdf) · [Cornell 课程安排](https://www.cs.cornell.edu/courses/cs3780/2026sp/) · [ISL 官网](https://www.statlearning.com/)

## 出处核对

- 树的数学定义用 [TE-T] §1.10.7，基尼定义与权重误区用 [TE-C] Gini impurity。
- 自助聚合用 [TE-O] 的 Solution: Bagging。随机森林定义、分裂时抽特征及袋外遮罩用 [TE-F] 的 Overview 与袋外误差段落。袋外预测的缺失结果由正文小例明确。
- 梯度提升定义、推导、主例和顺序误区用 [TE-G] 的回归数学表述与学习率章节。与自助聚合的训练次序比较在 §1.11.2。平方损失的叶内配方和一轮降幅为本页推导。

## 复核

运行 `python docs/content-research/checks/tree-ensembles.py`。Fraction 精确复算并打印每题和项目样例。

- 主例得到叶修正 −3、3，预测为 7/2、7/2、13/2、13/2，半平方和由 20 降至 13/2。教材一般式由正文推导，另外枚举 1,875 个两叶残差与学习率组合检查下降量。
- TE-E01 加权基尼 1/4、4/9，选 3/2，降幅 1/4。TE-E02 概率 3/5、多数类 1、候选拆分不满足叶大小。TE-E03 最优常数 11/3、平方和 56/3，中位数的平方和 20。TE-E04 固定候选下六个预测 [0,0,1,1,1,1]，错误率 1/6，边界补测 [0,0,1]。
- TE-E05 枚举 256 个抽取序列，81 个绕过指定记录，概率 81/256。TE-E06 从协方差矩阵得到 8/5，公共协方差为 1。TE-E07 袋外结果为类 1 和缺失，覆盖 1/2。TE-E08 硬投票得 0，平均概率 197/300，软投票得 1。
- TE-E09 两步长降幅 3/2、9/8。TE-E10 残差 −7、−5，损失由 10 上升至 37。TE-E11 两轮为 (7/2,13/2)、(11/4,29/4)，最终均方误差 9/16。TE-E12 错误率 3/20、0、1/5、7/20，选深度 1。
- 项目复核在整数特征上独立搜索阈值并找回主例分裂 3/2，核对叶均值与阈值等号。两个公开种子的自助样本编号同时打印。

## 待核验

- 正文六个来源均已核验。ISLP 下载最终只显示浏览器检查页面，直接 PDF 入口也未取得正文，未引用其小节位置。[出版方下载入口](https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html) · [直接 PDF 候选](https://hastie.su.domains/ISLP/ISLP_website.pdf)
- Friedman 论文的一个 Project Euclid 候选路径无法访问，未引用原论文段落。[候选路径](https://projecteuclid.org/journals/annals-of-statistics/volume-29/issue-5/Greedy-function-approximation--A-gradient-boosting-machine/10.1214/aos/1013203451.full)

## 图谱与边界

- L3，唯一必要前置是机器学习，无直接后续。正文自截取一个浅树范围，使用课内定义的小样本概率和平方损失。线性模型仅是同群的比较基线。未见图谱关系疑点。
