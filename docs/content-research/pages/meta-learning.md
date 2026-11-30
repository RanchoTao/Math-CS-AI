# 元学习

核验日期为 2026-12-01（JST）。

## 成熟实现

- Finn、Abbeel、Levine 从任务分布训练共享初值，核对 §2.1、§2.2 中适应后的目标与 Hessian–向量积，以及 Algorithm 2 的支持与另采样本。[MAML 原文](https://proceedings.mlr.press/v70/finn17a/finn17a.pdf)
- Snell、Swersky、Zemel 用嵌入和任务内支持样本建立原型。核对 §2.1、§2.2 式 (1)–(2)、Algorithm 1 的互斥采样与 §2.4 式 (7)–(8)。PDF 的 Algorithm 1 原型行显示分母 N_C，正文式 (1) 明确使用每类支持集大小，页面采用正文均值。[原型网络原文](https://arxiv.org/pdf/1703.05175)
- Nichol、Achiam、Schulman 分别描述 FOMAML 的恒等 Jacobian 近似与 Reptile 的终点位移。核对 §2、§3、Algorithm 1 与式 (5)。[一阶元学习原文](https://arxiv.org/pdf/1803.02999)
- Chen 等统一评测并给出预训练加适应基线。核对 §3.1、§4.1、§4.4 和 Table 3，以及 §4.5 进一步适应的对照。[少样本分类复核原文](https://arxiv.org/pdf/1904.04232)

共同核心是把任务条件下的适应和未见任务上的泛化作为研究对象。MAML 优化适应后查询损失，Reptile 沿适应终点位移更新，原型网络在嵌入空间用支持样本直接构造分类分数。对照研究控制骨干和评测划分并测试跨域差距，支撑本页的基线设计。

## 待核验项

NeurIPS 会议 PDF 候选在浏览工具中无法访问，同行作者提交的 arXiv 原文可访问并核对了相同篇名、作者和原型章节。页面仅列实际读到的版本。[无法访问的 NeurIPS URL](https://proceedings.neurips.cc/paper_files/paper/2017/file/cb8da6767461f2812ae4290eac7cbc42d-Paper.pdf) · [已核验的原文](https://arxiv.org/pdf/1703.05175)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/meta-learning.py` 以标准库分数和中心差分打印并断言主例及 META-E01–E12。主例适应值 3/2，损失 25/8，新初值 9/4；META-E01 样本 6、12、18；E02 轨迹 3、2、3/2；E03 精确差分 −5/4；E04 梯度 0、−3；E05 初值 5/2；E06 精确向量 (3/4,−3/4)；E07 预测 A；E08 分界 2、概率 0.9820；E09 泄漏组 x、y；E10 均差 1/30；E11 两种初值 3、2/5，查询目标 41/32、9/40；E12 域差 +1/10、−1/10。
