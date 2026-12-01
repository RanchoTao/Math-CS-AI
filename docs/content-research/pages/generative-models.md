# 生成模型审核记录

本页为 L4 标准 v2 草稿。主例和 12 道习题都使用本项目构造的离散数据或连续变换。

## 来源

2026-11-30（东京）逐一查读以下原文。Stanford CS236、MIT 6.S191、《Deep Learning》作者教材与《Dive into Deep Learning》是四套独立实现。共同核心是为观测数据学习分布，以及用求概率或密度和生成样本回答不同问题。Stanford 从条件表的自回归分解到潜变量边缘化，MIT 以任务和模型示例讲密度估计与采样，Goodfellow 等明确区分可求分数与可采样的模型，D2L 以无监督任务和模型家族组织相关概念。

- [GM-A] Stanford CS236 教师讲义。核对 Representation 的链式分解和 Bernoulli 条件、Learning and inference 的经验最大似然和逐项对数分数、Inference 的已知前缀评分与顺序采样。[Autoregressive Models 原文](https://deepgenerativemodels.github.io/notes/autoregressive/)
- [GM-I] Stanford CS236 教师讲义。核对 Inference 首段的标签预测与学习联合分布、随后列出的密度估计与样本生成任务、关于评估困难的末段，以及脚注 2 的条件方向说明。[Introduction 原文](https://deepgenerativemodels.github.io/notes/introduction/)
- [GM-L] Stanford CS236 课程课件。PDF 中 Lecture 6 第 4/26 页的 Latent Variable Models 回顾给出 p(x∣z) 及边缘似然的求值问题。[Lecture 6 PDF](https://cs236.stanford.edu/assets/slides/cs236_lecture6.pdf)
- [GM-B] Goodfellow、Bengio 与 Courville 教材。核对 Chapter 20 开头的 evaluate 和 draw samples，§20.10.2 的输出条件分布或直接输出样本、式 (20.75)，以及 §20.10.3 的潜变量采样。[作者教材第 20 章](https://www.deeplearningbook.org/contents/generative_models.html)
- [GM-M] MIT 6.S191 课程课件。PDF 网页提取无正文，下载同一课程 URL 后渲染图像。实际阅图核对 PDF 第 5 页 Generative modeling 的两个任务和第 8 页 Why generative models? Sample generation。课程主页的 2026 课表第 4 讲连到该文件。[Lecture 4 PDF](https://introtodeeplearning.com/slides/6S191_MIT_DeepLearning_L4.pdf) · [MIT 课程主页](https://introtodeeplearning.com/)
- [GM-D] Zhang、Lipton、Li 与 Smola 教材。在 Introduction 的 Unsupervised Learning 小节查到生成家族清单和显式/隐式对照。[D2L 作者教材](https://d2l.smola.org/chapter_introduction/)
- 查读 Stanford CS236 的讲义总目录和课程安排，两者只用来定位正文。[讲义目录](https://deepgenerativemodels.github.io/notes/) · [课程大纲](https://deepgenerativemodels.github.io/syllabus.html)

## 出处核对

- 五条定义对应 [GM-M] 第 5 页、[GM-B] Chapter 20 起首和 §20.10.2–3、[GM-I] Inference 与脚注 2、[GM-A] Representation。显式表达可需要额外求和，拥有采样过程也可用其他办法建立显式表达。页面将这两个层次放在 GM-E04–E05 检验。
- 推导与例子回到 [GM-A] Representation 和 Inference。归一化的尾项求和及小表是本项目的论证和构造。隐变量公式与分类方向的误区分别核回 [GM-B] 式 (20.75) 及 [GM-I] 推断任务。
- GM-E09–E12 的联合覆盖、分条件差异和样本规模为编辑给出的检验协议。课堂比较使用有限分布的总变差和参考支持覆盖，不以有限频数推断真实样本支持。

## 复核

直接运行 `python -X utf8 docs/content-research/checks/generative-models.py`。用标准库 Fraction 精算全部概率和总变差，累加区间上界后以二分查找验证边界，用浮点近似核对对数和局部斜率。逐个断言后输出以下数据摘要。

| 项目 | 已复核结果 |
| --- | --- |
| 推导 | 穷举 2,217 套长度 1–3 的二元前缀表，逐项概率非负且和为 1。 |
| 主例 | 夜间联合概率 3/10、1/10、1/5、2/5；批似然 2/125，平均 NLL 1.3783888522。 |
| GM-E01 | 经验概率 1/2、1/6、1/3；累计界 1/2、2/3、1；首点和两条界均按左闭分配。 |
| GM-E02 | 联合质量 3/20 和 1/5，边缘 7/20，后验 4/7，生成概率 4/5。 |
| GM-E03 | 联合质量 1/6 和 1/4，边缘 5/12，后验 3/5。 |
| GM-E04 | 端点平方 1/4、9/16，质量 1/4。内点 0.04、0.25、0.64 的中心差分与解析密度相符。 |
| GM-E05 | 100 个等距中点输出全部在对角线上。10、100、1,000 个等分方格给出的覆盖面积依次为 1/10、1/100、1/1,000。 |
| GM-E06 | 101 的似然 3/10，NLL 1.2039728043。 |
| GM-E07 | 五个边界输入输出 00、01、10、11、11。 |
| GM-E08 | A、B 批似然 9/64、1/8，平均 NLL 0.6538861687、0.6931471806。 |
| GM-E09 | 两组边缘均 1/2，各条件绝对误差及其均值均 3/10。 |
| GM-E10 | 两位边缘均为 1/2，两类有正质量，覆盖 1/2，总变差 1/2。 |
| GM-E11 | 原 NLL 无穷。平滑概率 9/10、1/10，批似然 9/100，均 NLL 1.2039728043。 |
| GM-E12 | 两组经验总变差为 1/8、1/2，实际观察覆盖 4/4、2/4。 |
| 项目 | 60 点单位网格下逐项抽样与累计抽样完全匹配各条件的联合分布。抹去条件后的混合分布均匀，但两个条件的总变差各为 1/5。两个种子的日、夜样本各模拟 300 次，脚本打印覆盖所需计数、经验总变差和评分。 |

## 待解决

- 正文登记的来源均已读到所引位置。Prince 教材主页在本轮网页提取中未返回可读正文，列为待核验候选，未引入正文。[Understanding Deep Learning 作者站](https://udlbook.github.io/udlbook/)
- 必要前置为深度学习、概率建模，直接后续为变分自编码器、生成对抗网络、Normalizing Flow、扩散模型。未发现需要修正的图谱关系。
