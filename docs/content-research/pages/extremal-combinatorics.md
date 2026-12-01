# 极值组合审核记录

## 来源

- [EC-Z] 2026-11-30（JST）实开 Yufei Zhao 的 MIT 课程和完成版讲义，核对 §2.1 Theorem 2.2、§2.2 Theorem 2.6、§2.4 Definition 2.10、Theorem 2.13、§2.5 Theorem 2.17 及 Theorem 2.25 的删改证明。[MIT 课程](https://yufeizhao.com/gtac/fa19/) [讲义](https://yufeizhao.com/gtac/fa19/gtac19.pdf)
- [EC-C]、[EC-S] 同日实开 David Conlon 的 Caltech 课程目录、第 1 讲 Mantel 和 Turán 证明、第 12 讲的奇环与稳定性方法。[Caltech 课程](https://www.its.caltech.edu/~dconlon/Extremal-course.html) [第 1 讲](https://www.its.caltech.edu/~dconlon/EGT1.pdf) [第 12 讲](https://www.its.caltech.edu/~dconlon/EGT12.pdf)
- [EC-F] 同日实开 Zoltán Füredi 的原文 HTML 和 PDF 镜像，核对边集对称差定义、Theorem 1、Corollary 2 的 3t 编辑界和证明的最大度邻域操作。[稳定性论文](https://arxiv.org/html/1501.03129) [PDF 镜像](https://real.mtak.hu/33625/1/1501.03129v1.pdf)
- [EC-L] 同日实开 Mykhaylo Tyomkyn 的 Charles University 第 2 讲，核对 Theorem 1、反链的最大链命中概率及 LYM 上界。[Charles University 讲义](https://kam.mff.cuni.cz/~tyomkyn/teaching/EC_2025/EC_Lecture2.pdf)

MIT 课程把精确团禁图、渐近染色界与二部禁图区分开。Caltech 讲义用不同证明和奇环场景展示稳定性。Füredi 的论文给具体删补界，Charles University 从最大链计数处理集合族。本页以双计数、达到上界的构造及近极值结构连接这些做法。

## 出处核对

- 主推导明确只对三角形禁图求最大度二分，保留全跨部数、同部边和跨部缺边的不同语义。
- 3t 对任意完全二部目标中的一个适当分组成立，平衡目标可能需要更多修改。主例和 EC-E07 分别演算两类目标。
- 以普通子图为禁图，允许点之间额外有边。固定非二部禁图的渐近密度和有限规模的下界分别证明。
- 反链的混层题只给 LYM 必要上界。删改题用期望给存在性，算例参数均自行构造。

## 复核

运行 `python docs/content-research/checks/extremal-combinatorics.py`。直接构造有限图、枚举标签小图，并用精确组合数复算。

- 主例五环膨胀图有 20 条边且无三角形，选定二分删 4、补 8，编辑量 12，缺口 5。
- EC-E01–E05 核对 42、40、44→47→48、7 点上界 12，及 1024 张 5 点图中的 10 张极值图。另对 5789 张 6 点无三角形图核对度数不等式和稳定性删补界。
- EC-E06–E09 核对 20 点图的局部容量 99、编辑界 6，移动一个顶点需 9 次编辑，C₅ 构造 20 条边，以及 C₄ 计数矛盾 54>36。
- EC-E10–E12 核对中间层 20、混层的 LYM 必要上界 12、随机删改的期望下界 209/16 及整数存在下界 14。

## 待解决

- Caltech 一条候选路径未返回正文，标为待核验。源目录链接的第 1 讲和第 12 讲已打开。[候选地址](https://www.its.caltech.edu/~dconlon/Extremal1.pdf)
- 未发现需要报告的图谱关系疑点。
