# 机器翻译审核记录

## 来源

下表各地址均于 2026-11-30（JST）打开原文核对。对登记 URL 复查时，教材网页返回 HTTP 200，五份 PDF 的范围 GET 返回 HTTP 206。

| 标签 | 一手材料 | 当天打开后核对的位置 |
| --- | --- | --- |
| MT1 | [Jurafsky 与 Martin，Speech and Language Processing 第 13 章 Machine Translation](https://web.stanford.edu/~jurafsky/slp3/13.pdf) | §13.2.2 Creating the Training data 下的 Sentence alignment 与图 13.4。§13.3 图 13.5 的源端到解码端输入、式 (13.11)–(13.12) 的交叉注意力和式 (13.13) 后的教师强制段落。§13.4 式 (13.14) 的贪心、图 13.7–13.8 的搜索示意、图 13.9 的累积对数概率及之后的长度归一化段落。 |
| MT2 | [Dive into Deep Learning，§12.2 Sequence-to-Sequence Learning](https://d2l.ai/chapter_recurrent-modern/seq2seq.html) | §12.2.1 图 12.2.1，式 (12.2.1) 的条件概率分解及后文的教师强制、参考前缀与生成时 EOS。§12.2.2 标题为 Scoring Translations。 |
| MT3 | [UT Austin CS371N，Greg Durrett 第 23 讲 Machine Translation](https://www.cs.utexas.edu/~gdurrett/courses/fa2024/lectures/lec23-4pp.pdf) | 扉页和 MT Basics 下列有双语语料的 MT in Practice 幻灯片，Evaluating MT 下并列 Fluency 与 Fidelity/adequacy 的幻灯片。Word Alignment 幻灯片区分双语句对输入与词对应输出。 |
| MT4 | [Papineni 等，BLEU: a Method for Automatic Evaluation of Machine Translation](https://aclanthology.org/P02-1040.pdf) | §2.1 及 §2.1.1 的截断计数、先跨句汇总计数再求比率的公式。§2.2.2 的有效参考长度、语料级短句惩罚。§2.3 的相乘与几何平均。 |
| MT5 | [Bahdanau、Cho 与 Bengio，Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/pdf/1409.0473) | §3.1 Decoder: General Description 的式 (5) 加权上下文、式 (6) 源位置上的归一化及图 1 的生成位置。 |
| MT6 | [Huang、Zhao 与 Ma，When to Finish? Optimal Beam Search for Neural Text Generation](https://aclanthology.org/D17-1227.pdf) | §3 Optimal Beam Search 的停止条件及 Theorem 1。概率乘以小于等于 1 的因子后不会变大，论文保证以已有束宽限制为前提。 |

### 教学实现比较

MT1、MT2 与 MT3 来自三组独立作者。三者都从以源序列为条件的目标句出发，用翻译例说明源目标的形式和长度可不同，并各有翻译质量的检查。MT1 把平行语料、源端交叉注意力、目标侧训练与束搜索相连。MT2 用循环编解码器讲清条件连乘和参考前缀移位，评估节采用自己的指标教学切入点。MT3 用双语语料及词对齐进入短语方法，把传意、语言流畅度和词重合评价并列。正文取平行数据、条件翻译、对齐、解码和评测，辅以三篇原始材料。短语规则估计、重排序系统及通用 Transformer 层设计留给相应阅读或独立节点。

## 出处核对

- 定义「条件序列与结束词元」与「教师强制」均核对 MT2 §12.2.1 式 (12.2.1) 及随后训练与推断段落。PAD 排除和按有效词元平均是本文练习明示的统计约定。MT1 §13.3 式 (13.13) 后也明确训练时使用参考目标词元。
- 定义「源端软对齐」和「最高权重就是人工对齐」误区核对 MT5 §3.1 式 (5)–(6)。权重行用于表示汇聚，从最大权重位置读取人工标注还需要独立的对齐定义。
- 定义「束搜索」、贪心误区与主例的教学依据核对 MT1 §13.4 式 (13.14)、The solution: beam search、图 13.7–13.8。本文自造短句、词元和有理概率表。实现明确规定筛选、移出已完成项和词元排序。
- 定义「语料级 BLEU」核对 MT4 §2.1、§2.2.2 与 §2.3。练习固定小写空格切词、等权 BLEU-2、无平滑、0–1 尺度，要求存在各阶候选计数。等距取较短参考用作本文固定复现约定。
- 推导及「首次完成即可停止」误区核对 MT6 §3 Theorem 1。正文重推原始概率的后代上界。全局最优另外明确假定合法输出长度有限、搜索边界保留所有未知解的可达前缀。对已剪枝的有限束，结论只用于剩余空间。MT1 §13.4 的长度归一化讨论可与 MT-E05 对照。
- 高重合仍可能错误传意的误区核对 MT3 第 23 讲 Evaluating MT。MT-E10 自造否定改写，把手工意义判定和截断重合计数各算一次。
- 平行语料、源端输入及评测的阅读指引逐读核对。数据分组、成对比较与手工标签规则是本项目练习提出的实验约定。

## 复核

从仓库根目录执行 `python docs/content-research/checks/machine-translation.py`。概率、搜索累计分数、对齐和精度用 `fractions.Fraction` 或整数计算。对数和指数用标准库 `math` 并按固定精度断言。所有数值、句子、词元和实验数据由本项目自编。

| 项目 | 独立复核结果 |
| --- | --- |
| 主例 | 用穷举与束宽 1、2 独立重放。四叶为 mist fades 33/100、mist stays 27/100、fog lifts 9/25、fog rests 1/25，和为 1。贪心选 mist fades，宽 2 与全搜索都选 fog lifts。 |
| MT-E01 | 有理概率 27/50，总 NLL 0.616186139424，词元均值 0.205395379808。 |
| MT-E02 | 5 个有效位置，乘积 3/80。总 NLL 3.283414346006，词元均值 0.656682869201。把 PAD 的概率换值，计数、总损失和均值均保持。 |
| MT-E03 | 两行权重和均为 1，上下文 11/4 和 7，最大源位置 1 与 3。 |
| MT-E04 | 完整路径 pale EOS、pale light EOS、calm EOS 的概率是 3/20、3/5、1/4，和为 1。待扩展 pale 的上界 3/4，因此找到 calm EOS 时不能按判据停止。 |
| MT-E05 | 原始分数 A>B，归一化分数 A −0.804718956217、B −0.693147180560，顺序反转。附做例用 1/4 的前缀接两个概率为 1 的词元，原分数不变，平均对数分数提高。 |
| MT-E06 | 四个完整候选分数为 3/10、1/4、1/20、2/5。束宽 1 返回 red dawn EOS，宽 2 返回 gray sky EOS，两个输出均在 EOS 截止。 |
| MT-E07 | 一元匹配数与分母为 (3,4)，二元为 (2,3)。两个参考与候选等距，按题设返回长度 3。 |
| MT-E08 | 候选长 4、参考长 5。一元精度 1、二元 2/3，BP 0.778800783071，BLEU-2 0.635888176602。 |
| MT-E09 | 语料候选总长 6、参考总长 7，精度 5/6、1/4。逐句分数 1、0，均值 1/2。语料 BLEU-2 0.386364279365。 |
| MT-E10 | 精度甲 8/8、乙 7/9。脚本检查候选有无否定词并复算计数。手工逐句回看时，乙保留否定、周二和蓝色包裹，甲遗漏否定。 |
| MT-E11 | 束宽 1 的短句 5/6、长句 1/2、总体 7/10。束宽 4 的短句 2/3、长句 1、总体 4/5。总体差 1/10，短句分层方向相反。 |
| MT-E12 | 原测试与训练同源比例 2/2。按题设分组后组间不交，三份样本量依次为 3、2、1。 |

## 待解决

- 本页没有标为「待核验」的来源。还打开过教材的 [SLP3 目录](https://web.stanford.edu/~jurafsky/slp3/) 和 [D2L 旧版章节](https://classic.d2l.ai/chapter_recurrent-modern/seq2seq.html) 核对版本。两个预选替代项未登记。另一地址的 D2L 草稿在直接请求时返回 404，JHU 教师评测讲义的直接访问未通过证书域名校验。
- 图谱核对未发现疑点。L4 的必要前置为自然语言处理与注意力机制，图谱未列直接后续。将 Transformer 按网络接口点名，把信息抽取作为同群横向对照。
