# Score-based 生成

核验日期为 2026-12-01（JST）。

## 成熟实现

- Hyvärinen 将分数匹配改写成可由样本估计的散度目标。核对 §2 Theorem 1 的正则性与分部积分结果。[JMLR 原文](https://www.jmlr.org/papers/volume6/hyvarinen05a/hyvarinen05a.pdf)
- Vincent 将已知损坏核的条件分数回归与边缘密度分数匹配联系。核对 §4.2 Eqs. (4.3)–(4.5)。[Neural Computation 作者版](https://www-labs.iro.umontreal.ca/~vincentp/Publications/DenoisingScoreMatching_NeuralComp2011.pdf)
- Song 与 Ermon 把分数回归用于多噪声尺度和退火 Langevin。核对 §2.1–2.2、§4.2 的损失、§4.3 Algorithm 1。[NCSN 原文](https://arxiv.org/pdf/1907.05600)
- Song 等用连续扩散统一多尺度训练和反向采样。核对 §3.2 Eq. (6)、§3.3 Eq. (7)、§4.1、§4.3 Eq. (13)、Appendix D.1 Eq. (37)、Appendix D.3 和 Appendix G Algorithm 1。[Score SDE 原文 HTML](https://arxiv.org/html/2011.13456)

共同核心是用样本坐标的对数梯度描述密度。Hyvärinen 处理未知配分函数，Vincent 提供去噪回归，早期 NCSN 做离散噪声退火，Score SDE 给出连续的反向时钟与确定概率流。主例只用标量且空间无关的扩散系数。

待核验候选是 Score SDE 的 PDF 打开路径，工具报告文件体积超限。同一论文的完整 arXiv HTML 已打开并逐式核对，引用均指向该正文。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/score-based-models.py` 使用标准库。主例反推 3；SB-E01 为 1、−1；SB-E02 损失 −1/6；SB-E03 后验均值 2、分数 −1；SB-E04 加权平方均为 1；SB-E05 均值 3/2、方差 1/2；SB-E06 方差 8/7；SB-E07 为 13/4、3/4；SB-E08 为 4、−4；SB-E09 用高斯点检查通量等式；SB-E10 误差 0.131584；SB-E11 方差失配 5/4；SB-E12 误差和 3/25、3/100。
