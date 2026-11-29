# 自监督学习审核记录

图谱节点 `self-supervised-learning`，L4，类型 `course`。页面是 v2 草稿。

## 来源

六个页面链接均在 2026-11-29（JST）打开并阅读了相应正文，另以 HTTPS GET 核得返回状态均为 200。

- [SSL1] Stanford CS231n 2025 第 12 讲《Self-Supervised Learning》。核对第 9–12 张的代理任务及下游流程、第 13–15 张的评估、第 55–56 张的 MAE 编码器和解码器、第 76–81 张的 SimCLR 视图、分数和批损失。<https://cs231n.stanford.edu/slides/2025/lecture_12.pdf>
- [SSL2] MIT Learn 6.7960.4x《Deep Learning and Generative Models: Representations and Self-Supervised Learning》。核对 `About this Course` 和 `What you'll learn` 的掩码自编码器、对比编码器、增强不变性和冻结探测。在课程介绍中读到相同划分和同一下游分类器的比较设计。<https://learn.mit.edu/courses/course-v1:MITxT%2B6.7960.4x>
- [SSL3] 《Dive into Deep Learning》§11.4 `Encoders, Decoders, and Cross-Attention`。核对 §11.4.2.2 `The Masked Language Modeling (MLM) Objective`、图 11.4.2、式 (11.4.1) 与后面的掩码实现。<https://d2l.ai/chapter_transformers/encoders-decoders.html>
- [SSL4] Chen 等《A Simple Framework for Contrastive Learning of Visual Representations》。核对 §2.1 的图 2、余弦相似度、式 (1)、Algorithm 1 中的双向平均、§2.3 的冻结线性评估、第 3 节的增强实验、§4.2 的投影头实验与 §5.1 的温度讨论。<https://proceedings.mlr.press/v119/chen20j/chen20j.pdf>
- [SSL5] He 等《Masked Autoencoders Are Scalable Vision Learners》。核对 §3 `Approach` 的可见块编码、掩码块重建及 `Reconstruction Target` 的计分规则，另核对 §4.3 `Partial Fine-tuning` 的冻结探测和微调区别。<https://arxiv.org/pdf/2111.06377>
- [SSL6] Radford 等《Improving Language Understanding by Generative Pre-Training》。核对 §3.1 式 (1) 的左侧上下文似然、§3.2 的有标签任务适配。页面教学公式使用完整的已知前缀，论文式 (1) 使用长度受限的左窗口。<https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf>

## 成熟实现比较

- Stanford CS231n 的视觉讲义从预训练代理任务和下游用途引入，依次示范图像变换、掩码重建和对比表示，并明示代理表现与表示质量使用不同的指标。
- MIT Learn 的课程目标把掩码重建与对比编码器放在同一表示学习实验中，突出增强影响、受控下游探测与可比较的基线。MIT 来源用于核对课程范围及比较方案。
- 《Dive into Deep Learning》用统一序列输入比较因果下一词元任务和双向掩码预测，突出上下文的可见范围、损失位置和直接读取目标时的泄漏。
- 三套教学实现的共同逻辑是先明确输入可见性和数据生成的目标，再用目标训练表示。Stanford 与 MIT 重合于掩码重建、对比视图与冻结评估，教材与 Stanford 重合于由上下文恢复目标，教材及 [SSL6] 支撑自回归训练。三篇原始论文分别用于定位对比损失、掩码均方误差、前缀似然。特定模型参数、基准成绩和预训练规模留在来源材料里。

## 出处核对

| 部件 | 原文位置与检查结果 |
| --- | --- |
| 定义「代理任务」 | [SSL1] 第 12 讲第 9–11 张，区分基于数据生成的代理任务目标和应用的下游目标。|
| 定义「掩码词元预测」 | [SSL3] §11.4.2.2 式 (11.4.1)，在被选择位置上取原词元负对数概率的平均。页面写明始终以掩码符遮挡的简化版本。|
| 定义「温度缩放的归一化交叉熵」 | [SSL4] §2.1 式 (1) 将正例放在候选分母中并排除锚点。Algorithm 1 对两种方向及整个批求均值。|
| 定义「线性探测」 | [SSL4] §2.3 `Dataset and Metrics` 在冻结网络上训练线性分类器并用留出的准确率衡量表示，正文补充固定运行状态以避免冻结实验中的状态漂移。|
| 推导与例子 | [SSL4] §2.1 式 (1) 提供可直接改写为负正例分数加对数归一化常数的单锚点目标。正文原创推导分别求线性项和归一化项的偏导，再按链式法则换回原分数。三候选的具体向量和温度为本页原创。|
| 误区一 | [SSL1] 第 12 讲第 9–12 张给出自动产生的代理任务目标及遮挡等例子。|
| 误区二 | [SSL4] §2.1 式 (1) 包含正例，正文用三项同分推出正例概率 1/3。|
| 误区三 | [SSL3] §11.4.2.2 图 11.4.2 描述右移目标在双向读取下会被直接读到，式 (11.4.1) 描述掩码预测的可用输入与计分位置。|
| 误区四 | [SSL1] 第 12 讲第 13–15 张将代理任务表现、表示质量及下游效果列为不同检查，并示范下游浅层网络评估。|

## 复核

在仓库根目录执行 `python docs/content-research/checks/self-supervised-learning.py`。复核使用 Python 标准库，以有理数检查权重、梯度、概率和计数，以浮点对数及中心差商独立检查损失和数值梯度。脚本打印例子和各题结果。

- 推导与例子：分别点积和归一化获得余弦 `(1,0,−1)`，用精确权重 `(2,1,1/2)` 得概率 `(4/7,2/7,1/7)`，损失 `0.559615787935`。步长 `10⁻⁵` 的中心差商逐项复核 `(−3/7,2/7,1/7)`，总和为零。三个候选同分时，概率归一化给出 `1/3`。
- SSL-E01：用位置选择、前缀切片和样本标识分组，得到遮挡答案「稳、停」、下一词元「升」和正例视图「稳、升、停」。
- SSL-E02：只汇总位置 1、4，所得正确词元概率乘积 `1/64`，对应平均损失 `ln 8 = 2.079441541680`。改第 3 个输出后仍一致。
- SSL-E03：概率乘积 `3/20`，逐项负对数平均 `0.632373328295`，困惑度 `1.882072057762`。另将困惑度立方核对 `20/3`。
- SSL-E04：实际运行 Python 移位批构造。输入 `[[0,8],[-1,-1],[0,-1]]`、目标 `[[8,4],[-1,-1],[7,-1]]`、有效位 `[[1,1],[0,0],[1,0]]`。全空序列和完全空批的额外案例通过。
- SSL-E05：有理数直接汇总掩码位平方误差得 `14/3`，精确中心差商得 `(−4/3,0,2/3,−2)`，第二个预测值的改动不影响标量损失。
- SSL-E06：在四个锚点上直接运行余弦和稳定归一化，平均损失 `0.693147180560`。行分数加 1000 后的绝对误差约 `2.75×10⁻¹⁴`。
- SSL-E07：有理数核得正例概率由 `2/7` 降至 `4/21`，独立用浮点候选行复算得到 `ln(7/2)` 和 `ln(21/4)`。
- SSL-E08：枚举四组颜色形状和标量表示上的全部确定性二元决策，结合在完整表示上的显式线性规则，获得最优准确率 `1` 与 `1/2`。
- SSL-E09：精确归一化从 `(4/7,2/7,1/7)` 变为 `(4/5,1/5)`，原梯度 `(−3/7,2/7,1/7)`，单行损失从 `ln(7/4)` 变为 `ln(5/4)`。
- SSL-E10：六个锚点逐行计算，常量输出和标准基表示对应 `ln 5 = 1.609437912434` 与 `ln 3 = 1.098612288668`，正例概率分别为 `1/5` 与 `1/3`。
- SSL-E11：对种子逐项相减得到 `−1、+2、+2` 个百分点，均值 `+1` 个百分点。实验解释检查了设备级互斥划分和基线。
- SSL-E12：在两份指定输入运行允许和错误函数，分别得到 `[7,7]` 和 `[18,22]`。检查测试索引对应第 3 位目标，早于该目标的可用记录一致。

## 阶段、边界与待解决

- 已核对图谱的 `representation-learning`、`deep-learning` 和通向 `foundation-models` 的关系。入门自检只要求辨认表示与任务头并复算交叉熵。自回归章节在目标层面展开，无需实现特定模型架构。未发现图谱关系疑点。
- 页面资源无待核验项。MAE 的会议站 PDF 在来源浏览器中返回 403，改用可打开且读到正文的作者公开预印本 [SSL5]。<https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf>
- 同日打开过《Dive into Deep Learning》0.17.6 的两个相关旧版位置作定位对照。正文使用已核验的现行 §11.4.2.2。<https://classic.d2l.ai/chapter_natural-language-processing-pretraining/bert-pretraining.html>，<https://classic.d2l.ai/chapter_recurrent-neural-networks/language-models-and-dataset.html>
- 维护者仍需按 v2 清单进行合并前抽查。页面状态为 `draft`。
