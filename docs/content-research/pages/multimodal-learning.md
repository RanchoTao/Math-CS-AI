# 多模态学习（multimodal-learning）

- 阶段与范围。L5，感知、语言与多模态。使用计算机视觉、自然语言处理、表示学习与 Transformer 的基础。覆盖配对粒度、双向对齐、融合、检索与可对照的视觉推理。
- 共同核心。Baltrušaitis 等把表示、对齐与融合作为独立问题。CLIP 用成对数据建立可比较的嵌入，ViLBERT 用独立序列和跨流交互处理局部信息，VQA v2 用互补图像测试视觉依赖。Liang 的论文将模态间互动和缺失问题纳入同一研究框架。
- 主要差异。双塔可预先计算编码并快速排序，跨流层能让查询依当前另一模态局部信息改变。检索以候选排序为指标，配对问答在相同问法下改变视觉证据，评价目标不同。课堂算例没有复现实验论文的训练规模或公开评分。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MM-B · Baltrušaitis 等的作者稿](https://arxiv.org/pdf/1705.09406) | 2026-11-30 | §1、§3.1–3.2、§5、§6、§7，含联合与协调表示、对齐和协同学习 |
| [MM-C · CLIP 原论文](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf) | 2026-11-30 | §2.2、Figure 3 的双轴归一化、对角标签和分数倍率 |
| [MM-V · ViLBERT 原论文](https://proceedings.neurips.cc/paper_files/paper/2019/file/c74d97b01eae257e44aa9d5bade97baf-Paper.pdf) | 2026-11-30 | §2.2 Co-Attentional Transformer Layers、Figure 2b、§3.2 Image Retrieval |
| [MM-G · Making the V in VQA Matter](https://openaccess.thecvf.com/content_cvpr_2017/papers/Goyal_Making_the_v_CVPR_2017_paper.pdf) | 2026-11-30 | §3 Dataset 与 Figures 1–2 的相同问题不同答案，含多人标注的评价说明 |
| [MM-L · Foundations of Multisensory Artificial Intelligence](https://ml.cmu.edu/research/phd-dissertation-pdfs/pliang_phd_mld_20241.pdf) | 2026-11-30 | §2.7.2 Multimodal co-learning、§2.8.1 的缺失模态及 §2.8.2 的相互作用 |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/multimodal-learning.py`。对比例、权重、排名和计数使用有理数；对软最大值与对数损失采用双向稳定实现与解析公式交叉核对；用中心差分核对手推梯度。配对和缺失题使用自拟数据。

| 项目 | 结果 |
| --- | --- |
| 主例 | 图到文 4/5、1/2，文到图均 2/3，平均损失约 0.431805 |
| MM-E01–E04 | 余弦 0.8、0；时间候选 (1,1)、(2,2)、(3,2)；交互特征 (0,1,1,0)；融合 3/5、4/5、12/25 |
| MM-E05–E08 | 掩码输出 3，无遮罩为 312/7；梯度约 (3/4,−3/4)；分数全部加 1000 时损失不变；两种正例损失差 ln 2 |
| MM-E09–E12 | Recall@1、Recall@2、MRR 为 1/2、3/4、17/24；模型单项/配对为 3/4、1/2，文本基线为 1/2、0；测试重叠 1/3；缺失混合条件率 81% |

## 图谱关系

必要前置和直接后续已对照简报。具身智能和多模态基础模型作为两条直接后续。本轮未发现须报告的疑似错误。
