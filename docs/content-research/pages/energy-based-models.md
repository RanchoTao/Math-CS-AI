# 能量模型审核记录

## 来源

- [EB-B] 2026-11-30（JST）实开 Goodfellow、Bengio、Courville 的教材官网，核对第 18 章式 (18.1)–(18.15)、Figure 18.1、Algorithm 18.2 和 Figure 18.2。另核对 §18.4 的分数匹配边界。[配分函数章节](https://www.deeplearningbook.org/contents/partition.html)
- [EB-G] 同日实开同一教材第 17 章，核对 §17.4 的 Gibbs 条件更新和块更新。[Monte Carlo 章节](https://www.deeplearningbook.org/contents/monte_carlo.html)
- [EB-H] 同日实开 Hinton 的多伦多大学作者页和技术报告 PDF，核对式 (4)–(6) 周围从数据启动的一步链及近似更新。[作者页](https://www.cs.toronto.edu/~hinton/absps/tr00-004.html) [报告原文](https://www.cs.toronto.edu/~hinton/absps/tr00-004.pdf)
- [EB-M] 同日实开 Hastings 原文，核对 §2.2 的可逆条件、式 (5)、对角留存和 test ratio 段。[Hastings 原文](https://probability.ca/hastings/hastings.pdf)
- [EB-S] 同日实开 Hyvärinen 的 JMLR 论文，核对 §2 式 (1)–(2)、Theorem 1 与归一化消去的范围。[期刊页](https://www.jmlr.org/papers/v6/hyvarinen05a.html) [论文原文](https://www.jmlr.org/papers/volume6/hyvarinen05a/hyvarinen05a.pdf)
- [EB-L] 同日实开作者在 Oxford 保存的含 Langevin Dynamics 的幻灯片，核对梯度与高斯扰动的更新以及接受步骤。正文用自拟固定步长示例，仅验算一次提议。[作者讲义](https://www.stats.ox.ac.uk/~teh/research/compstats/sgld.pdf)

教材从归一化导出正负两相，Hinton 从短链近似推进训练，Hastings 建立可用权重比构造的可逆转移，Hyvärinen 在连续输入上改用分数，作者讲义给梯度导向采样。本页以能量差、模型期望和采样诊断为主线，先用有限状态建立可精确复算的基线。

## 出处核对

- 负对数似然与最大化对数似然的梯度方向相反，页面固定使用最小化形式。能量加共同参数函数时，数据项和模型项的增加相消。
- Gibbs 题在二元条件截面归一化。Metropolis–Hastings 的提议、接受与实际转移分别列出。
- CD-k 的短链结果用转移矩阵计算，与平稳分布和精确似然分开。连续分数示例只演示给定步长的一步，没有论证长期采样准确性。

## 复核

运行 `python docs/content-research/checks/energy-based-models.py`。用精确分数、稳定指数计算、转移矩阵和中心差分复算主例及 12 题。

- 主例 Z=4，平均损失约 0.6538861687，梯度 1/12，且参数减 1/20。
- EB-E01–E05 核对三状态概率、平移不变性、极端能量的稳定归一化、二态梯度和二阶导数及两个条件概率。
- EB-E06–E08 用转移矩阵核对详细平衡流 1/4 与 1/16，并得到精确与一、两步 CD 梯度 1/4、1/6、2/9。
- EB-E09–E11 核对一步样本 43/8、条件方差 1/4、共同能量项抵消及两条等平稳分布链在第四步的差别。
- EB-E12 枚举梯度 16/21，中心差分 0.7619047619034091，误差约 1.35×10⁻¹²。

## 待解决

- Stanford 讲义 PDF 网页抽取超过大小限制，直接获取也超时。LeCun 的教程 PDF 返回 502，ICML 的一份 Langevin 正文入口超时，作者旧地址返回 404。以上标为待核验。正文采用可读的教材、论文和作者课件。[Stanford 候选](https://deepgenerativemodels.github.io/assets/slides/cs236_lecture11.pdf) [LeCun 候选](https://yann.lecun.org/exdb/publis/pdf/lecun-06.pdf) [ICML 候选](https://icml.cc/2011/papers/398_icmlpaper.pdf) [旧作者地址](https://www.ics.uci.edu/~welling/publications/papers/stoclangevin_v6.pdf)
- 未发现需要报告的图谱关系疑点。
