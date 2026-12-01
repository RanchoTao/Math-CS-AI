# 生物信息学审核记录

## 来源

- [BIO-M] 2026-11-30（JST）实开 MIT 6.047 第 2 讲，核对幻灯片 37–44 的前缀矩阵、三种转移、终格与回溯。[Lecture 2 PDF](https://ocw.mit.edu/courses/6-047-computational-biology-fall-2015/2eddab6441d8092607e1259aafceb280_MIT6_047F15_Lecture02.pdf)
- [BIO-L] 2026-11-30（JST）实开 MIT 6.047 第 3 讲，核对幻灯片 13–14 两类比对的初始化、零分重启与取分位置。也打开了 MIT 教学目录和原讲次资源页。[Lecture 3 PDF](https://ocw.mit.edu/courses/6-047-computational-biology-fall-2015/MIT6_047F15_Lecture03.pdf) [讲次资源页](https://ocw.mit.edu/courses/6-047-computational-biology-fall-2015/resources/mit6_047f15_lecture03/) [MIT OCW 讲义目录](https://ocw.mit.edu/courses/6-047-computational-biology-fall-2015/pages/lectures_slides/) [教师课程目录](https://compbio.mit.edu/lectures.html)
- [BIO-H] 2026-11-30（JST）实开 Harvard Chan Bioinformatics Core 的实验设计讲义，核对 Replicates、Confounding、Batch effects 的观察单位和混杂定义。[HBC 讲义](https://hbctraining.github.io/Intro-to-bulk-RNAseq/lessons/02_experimental_planning_considerations.html)
- [BIO-N] 2026-11-30（JST）实开 NCI BTEP Lesson 8，核对 §3 的组成例、§4 的计数和元数据、§5 的 CPM 及比例比较边界。[NCI 讲义](https://bioinformatics.ccr.cancer.gov/docs/bioinformatics-for-beginners-2026/Module_3_DEG_Pathway/Lesson8/)
- [BIO-P] 2026-11-30（JST）实开 PDBeFold 教程，核对 PDF 第 1 页的 RMSD 与匹配长度字段，第 4 页的逐残基对应。还打开服务说明与 EMBL-EBI RNA-seq 教学材料目录。[PDBeFold 教程](https://www.ebi.ac.uk/pdbe/sites/default/files/documents/service_tutorials/PDBeFold.pdf) [服务说明](https://www.ebi.ac.uk/pdbe/ssm/) [EMBL-EBI 教学材料目录](https://www.ebi.ac.uk/training/materials/introduction-to-rna-seq-materials/)
- [BIO-R] 2026-11-30（JST）实开 spyrmsd 原论文，核对 Implementation 中 Standard RMSD 的式 (1) 及点序相同假设。正文仅用固定对应点的一般距离公式。[论文全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC7457508/)

MIT 课程把比较目标落实为前缀动态规划与回溯。HBC 强调组学样本的设计，NCI 将计数表、文库大小、归一化与差异推断串联。EMBL-EBI 的 PDBe 专题提供坐标对应和报告口径。交汇处是先定义观察单位和比较范围，再解释分数。页面自拟抽象符号串、人工计数和人工坐标，无需下载任何真实生物数据。

## 出处核对

- 全局递推、边界和回溯依据 [BIO-M]。局部目标的零分重启及最优格由 [BIO-L] 幻灯片 13–14 复核。
- [BIO-N] 支持 CPM 和组成偏差，[BIO-H] 支持独立重复与批次混杂。练习用手工设计矩阵说明完全混杂和交叉设计的秩。
- [BIO-R] 式 (1) 给出 RMSD 的分母和求和对象，[BIO-P] 支持在解释距离时同时记录覆盖和点位对应。

## 复核

运行 `python docs/content-research/checks/bioinformatics.py`，用标准库验证主例及 BIO-E01–E12。符号串完全抽象，比例和矩阵秩用精确有理数核算。

- 主例全表 4×3，终格 2，路径为 XZY 对 X–Y。BIO-E01 人工检查三种观察单位。BIO-E02 的完整表终格 1，BIO-E03 有两个得分为 0 的最优解，空串对 XX 得 −4。
- BIO-E04 分别得全局 1、局部 4，局部对应 ZY。BIO-E05 为 −4、0，局部解为空。
- BIO-E06–E08 验证深度校正后的 CPM 比 1、样本组均值比 2，以及只有背景变化时的 1/2 或 2。
- BIO-E09–E10 得秩 2 和 3，并确认同一组完全混杂预测的不同系数拆法，以及交叉例的系数 11、3、10。
- BIO-E11 的平方距离为 0、1、4，RMSD 约 1.29099445。BIO-E12 的两份输出分别为 0 与 1/6、1 与 5/6，其中每对数依次是 RMSD 与覆盖率。

## 待解决

- MIT 课程的合编教材入口本轮未能读到正文，标为待核验。精确引用使用可读的原讲次幻灯片。[合编教材候选](https://live.ocw.mit.edu/ans7870/6/6.047/f15/MIT6_047F15_Compiled.pdf)
- 未发现需要报告的图谱关系疑点。
