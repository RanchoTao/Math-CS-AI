# 生成对抗网络审核记录

## 三套教学实现

- 《Dive into Deep Learning》把隐式生成器接到二样本比较，给出等权负对数损失、最优判别器和分别更新 G、D 的小批次代码。
- Stanford CS236 的第 9 讲从似然之外的样本比较出发，展示最优判别器、JS 目标、优化条件与模式坍塌之间的区别。
- Cornell 深度学习课的 GAN 讲义用训练图解释判别器的正例和负例，随后分开呈现通过判别器传梯度、更新生成器以及生成分布集中到少数区域的情况。
- 三套教学实现都覆盖生成映射、两方目标、交替更新和训练结果的分布检查。D2L 偏向可运行实现，Stanford 强调目标与理论前提，Cornell 用图解释更新方向和不同时间的模式覆盖。原论文作为公式与适用条件的一手依据另核对。

## 来源

下列四个网址于 2026-11-30 JST 打开正文并检查所列位置。直接 HTTPS 复查中，GA2–GA4 返回 200，GA1 的范围请求返回 206 及 PDF 类型。

| 标签 | 实际打开的原文 | 打开日期 JST | 核对位置 |
| --- | --- | --- | --- |
| GA1 | [Goodfellow 等：Generative Adversarial Nets（2014 原论文）](https://arxiv.org/pdf/1406.2661) | 2026-11-30 | 第 3 节 Adversarial nets 式 (1) 及非饱和损失段落、Algorithm 1。§4.1 Proposition 1、Theorem 1、式 (6)，§4.2 Proposition 2 及限制。 |
| GA2 | [《Dive into Deep Learning》§16.1 Generative Adversarial Networks](https://d2l.ai/chapter_generative-adversarial-networks/gan.html) | 2026-11-30 | §16.1.1.1 Implicit Generators、图 16.1.1，§16.1.2–16.1.2.3 的价值、最优判别器、JS 与梯度，以及 update_D、update_G 代码。 |
| GA3 | [Stanford CS236 第 9 讲：Generative Adversarial Networks](https://cs236.stanford.edu/assets/slides/cs236_lecture9.pdf) | 2026-11-30 | 第 9 讲的 Towards likelihood-free learning、Optimal discriminator、Optimal generator for the JSD/Negative Cross Entropy GAN、Optimization challenges 和第 23–24 张 Mode Collapse。 |
| GA4 | [Cornell《Deep Learning》讲义：Image-to-Image Models/GANs（2024 春季）](https://www.cs.cornell.edu/courses/cs4782/2024sp/lectures/pdfs/week_7_0.pdf) | 2026-11-30 | 正文标题页及 Discriminator Training、Adversarial Training、Generative Adversarial Networks (GANs)、Mode Collapse 幻灯片。 |

同日也打开 [Stanford CS236 课程日程](https://deepgenerativemodels.github.io/syllabus.html) 和 [Cornell 春季课程主页](https://www.cs.cornell.edu/courses/cs4782/2024sp/)，核对材料的课程背景。另读取 [NeurIPS 会议 PDF](https://papers.neurips.cc/paper/2014/file/5ca3e9b122f61f8f06494c97b1afccf3-Paper.pdf) 的正文核对式 (1)、式 (6) 与最优判别器。会议 PDF 的终端直连超时，登记使用作者 arXiv PDF。两份中所引用的主要公式和节号均已打开确认。

## 出处核对

| 页面条目 | 原文定位 | 核对结果 |
| --- | --- | --- |
| 生成器与生成分布 | GA2 §16.1.1.1、图 16.1.1 | 生成器把潜变量抽样变成模型样本。有限类别的原像求和为本文展开。 |
| 判别器与极小极大目标 | GA1 第 3 节式 (1) | 各来源有一个期望，方向分别为判别器极大和生成器极小。 |
| 交替更新、非饱和损失 | GA1 第 3 节式 (1) 之后、Algorithm 1 | 步骤分别更新两方。核对最大化 log D 与最小化 −log D 的符号。 |
| 模式坍塌 | GA3 第 23–24 张 Mode Collapse，GA4 Mode Collapse | 讲义都描述了生成分布集中到少数区域。本文用类别频率和覆盖定义测量口径。 |
| 完整推导 | GA1 §4.1 Proposition 1、Theorem 1、式 (6) | 核对最优份额、最小值及 JS 联系。重新写出了有限类别、零质量、二阶导和相对熵非负的步骤。 |
| 原创验算 | GA1 §4.1 Proposition 1、式 (6) | 使用一样的最佳响应规则。三类数据和生成质量是本页新造。 |
| 判别准确率低就意味着分布相等 | GA1 §4.1 与 §4.2 | 理想判别器与有限参数状态使用不同前提。本文配样本覆盖和频率检查。 |
| 换生成损失只差常数 | GA1 第 3 节式 (1) 后的 log D 段落 | 核对饱和处的梯度条件。GA-E05 对两个目标独立求导和差分。 |
| 合法率满分等于模式全覆盖 | GA3 第 23–24 张、GA4 Mode Collapse | 按少数区域集中与样本有效性分开核对。 |
| 理论平衡点即每轮可达 | GA1 §4.2 Proposition 2 及其后的实践限制 | 结论需要最优判别器和足以改善目标的分布更新。例题中的双线性更新只证明本题的动态现象。 |

D2L 的 D 输出为 logit，此页的 D 是同一分数经 sigmoid 后的概率。混合平均的判别 BCE 与每来源先取平均的 V 相差因子 −1/2。对抗推导只针对原始价值函数，非饱和的玩具训练按更新时冻结判别器的方式复算。例子和实验均使用抽象类别或标量。

## 复核

从仓库根目录运行 `python docs/content-research/checks/gans.py`。标准库脚本用精确分数、双精度对数、差分与确定性两轮更新逐项断言以下结果。

| 条目 | 复核方式与结果 |
| --- | --- |
| 主例 | 最优分数 (1/3,1/2,1)。逐类求和得到 V≈−1.170532806781，常数判别器 −1.386294361120，差 0.215761554339。另算两项相对熵，得到同一个 V。 |
| GA-E01 | 对八个输出计数 [4,2,2]，得质量 (1/2,1/4,1/4)，和为 1。 |
| GA-E02 | 对正确标签分数求对数并按口径聚合，BCE≈0.400367435696，分组价值≈−0.800734871392。 |
| GA-E03 | 逐点检查 (2/3,1,1/5,未约束)，且最后一项两种质量都为零。 |
| GA-E04 | 分别计算分布分离、完全匹配，最优值为 0、−ln 4，JS 为 ln 2、0。 |
| GA-E05 | 梯度 −1/5 与 −4/5，力度之比 4。以同一 logit 做中心差分，解析差在 10⁻⁸ 内。 |
| GA-E06 | D 步梯度 −0.5，a 变成 0.1，g 仍为 −1。G 步 g≈−0.979000832501，断言 a 保持。 |
| GA-E07 | 精确更新得到 (0,5/2)、(−5/4,5/2)，平方距离 [5,25/4,125/16]，比率 5/4。 |
| GA-E08 | 两个分布的合法率都为 1。覆盖分别为 1/3 和 1，TV 为 2/3 和 1/6。 |
| GA-E09 | 用 (9/10) 的整数次幂得 n=12、28、29 的结果约 0.282430、0.052335、0.047101，枚举最小 n=29。 |
| GA-E10 | q=(1/4,1/2,1/4)，损失 2ln 2，梯度约 (−0.173286795,0,0.173286795)。中心差分和解析梯度最大绝对偏差约 6.513×10⁻¹²，梯度和为零至核对精度。 |
| GA-E11 | 甲 TV 1/3、1/4，均值 7/24，覆盖 2/3、1。乙 TV 1/6、0，均值 1/12，覆盖 1、1。 |
| GA-E12 | 首轮 D 分数为 (2/5,4/7,4/7)。三个时刻的 q 依次为 (0.5,0.25,0.25)、约 (0.466611,0.266694,0.266694)、约 (0.440013,0.279994,0.279994)，TV 依次约 0.166667、0.133278、0.106680。零步长对照的 TV 保持 1/6，匹配初始对照保持 0。 |

## 待解决

- 已登记条目无待核验项。未采用的 MIT 6.S191 候选课件未取到可读文字，Purdue 候选讲义超出网页读取体积限制。正式大纲比较采用实际读到核心内容的 D2L、Stanford 和 Cornell。
- 节点简报的必要前置为生成模型、博弈智能，无直接后续。页面承接分布建模与零和目标，写固定生成分布下的最优响应、交替训练和模式覆盖。变分自编码器、流模型和扩散各自的建模目标由同群节点展开。未发现需上报的图谱关系疑点。
- 暂存工区完成 schema、拟登记摘要 11 项及逐题复核。正式登记与浏览器复查由批次集成处理。
