# 大语言模型 审核记录

本页为 L6 标准 v2 草稿。概率表、文本片段、提示配对结果及行为计数均为本项目编写。脚本用小模型说明评分协议，便于逐位核对。

## 来源

以下原文于 2026-11-29（东京）打开核对。成熟教学实现包括 Stanford CS336 的语言建模课程、Jurafsky 与 Martin 的作者教材，以及 Hugging Face 的 LLM Course 与 Transformers 官方实现文档。四篇论文补足核采样、上下文学习、多指标评测和对齐的原始实验依据。

- [LL1] Stanford CS336，Spring 2025 历史课程站点。核对 Schedule 中第 1 讲 Overview, tokenization、第 10 讲 Inference、第 12 讲 Evaluation。页面引用课程安排。[官方课程页](https://cs336.stanford.edu/spring2025/) · [旧入口](https://stanford-cs336.github.io/spring2025/)
- [LL2] Hugging Face LLM Course 第 6 章。核对 Byte-Pair Encoding tokenization 的 Training algorithm、Tokenization algorithm 和 Implementing BPE。[分词课原文](https://huggingface.co/learn/llm-course/chapter6/5)
- [LL3] Holtzman 等，ICLR 2020。核对 §3.1 的式 (2)–(3) 和 §3.3 温度处理。页面只采用候选累计概率与再归一化规则，实验样本为本项目编写。[核采样论文 PDF](https://arxiv.org/pdf/1904.09751)
- [LL4] Jurafsky 与 Martin，《Speech and Language Processing》3 版草稿。核对 §3.1 式 (3.3)–(3.4)、§3.2 内在与外在评测、§3.3 式 (3.14)–(3.15) 以及脚注 2 对 BOS/EOS 计数的说明。作者目录将该文件列为 2026-08-19 发布章节。[第 3 章原文](https://web.stanford.edu/~jurafsky/slp3/3.pdf) · [作者目录](https://web.stanford.edu/~jurafsky/slp3/)
- [LL5] Brown 等原始 GPT-3 论文。核对 §2、Figure 2.1、§2.4 与 §4 Measuring and Preventing Memorization Of Benchmarks。应用时，零、一、少样本设置均以固定权重作推理。[GPT-3 论文 PDF](https://arxiv.org/pdf/2005.14165)
- [LL6] Liang 等 HELM 论文。核对 §2.1 Scenarios、§2.2 Adaptation、§2.3 Metrics、§4 General metrics 与 Figure 3 的多指标视角。[HELM 论文 PDF](https://arxiv.org/pdf/2211.09110) · [论文元数据](https://arxiv.org/abs/2211.09110)
- [LL7] Hugging Face Transformers 官方文档。核对 Perplexity of fixed-length models 中 PPL 的定义、Calculating PPL with fixed-length models 与 GPT-2 滑窗示例。最后一节将只用于上下文的目标忽略，另明确标签移位发生在模型内部。[困惑度评测文档](https://huggingface.co/docs/transformers/perplexity)
- [LL8] Hugging Face Transformers 官方文档。核对 Attention matrices、Cache storage implementation 每层 K、V 两个张量的形状及动态缓存实现。[缓存文档](https://huggingface.co/docs/transformers/cache_explanation)
- [LL9] Ouyang 等 InstructGPT 论文。核对 §1 和 Figure 2 的示范、排序及后续优化的分工，与 §3.6 Evaluation 的评价对象。练习中的两个发生率是教学构造。[InstructGPT 论文 PDF](https://arxiv.org/pdf/2203.02155)
- [LL10] Hugging Face Transformers 官方文档。核对 Basic decoding methods 中 Greedy search、Sampling、Beam search。[解码策略文档](https://huggingface.co/docs/transformers/generation_strategies)

三套教学实现都将语言建模分为文本表示、条件预测与评价。CS336 按从头构建模型的流程安排分词、推理与评测。Jurafsky 与 Martin 从条件概率和内外在评测的区分入手。Hugging Face 给出从 BPE 规则到生成与滑窗评分的可执行接口。正文把这些共同部分落实到同一条因果计分路径，并以原始论文补足评测设计、行为目标与模板控制。

## 出处核对

- 定义「词元化」对应 [LL2] Training algorithm 与 Tokenization algorithm。定义保留可更换基本符号及固定合并规则。练习 LLM-E01 用 ASCII 玩具语料，字节与字符在该例一一对应。
- 定义「自回归语言模型」对应 [LL4] §3.1 式 (3.3)–(3.4) 和 §3.3 对 BOS/EOS 的计分。链式条件分解与基础二元分布模型可在原文找到。
- 定义「损失掩码与词元困惑度」对应 [LL7] 定义公式和 GPT-2 的移位与忽略标签段落，并用 [LL4] 式 (3.14)–(3.15) 核对概率与长度归一化。
- 定义「上下文学习」对应 [LL5] §2 和 Figure 2.1。正文定义固定权重的输入干预，区分零、少样本设置与权重微调。
- 推导使用 [LL4] §3.1 式 (3.3)–(3.4)、§3.3 式 (3.14)–(3.15)。第 3–6 步把这些公式连到 [LL7] 可核对的移位与目标计数。页面另外说明零散计分项不等于对未计分词元边缘化。
- 例子以 [LL7] 的滑窗忽略标签为依据。本文为例子自定义提示及填充位置，不同预测行的概率由题面给定，逐位相乘。
- 四个误区分别查 [LL7] 滑窗示例、[LL10] 贪心和束搜索、[LL4] §3.3 比较条件和 [LL5] §2 Figure 2.1。对齐讨论依据 [LL9] §3.6，表格指标的框架参照 [LL6] §2.3 与 §4，未把课堂玩具结果归于论文。

## 复核

执行 `python -X utf8 docs/content-research/checks/large-language-models.py`。用 `Fraction` 精算概率、枚举路径与样本比例，用整数核对缓存字节数。浮点计算用行最大平移验证稳定 NLL，再核对核采样的概率归一化。脚本输出 `PASS: large-language-models`。

| 项目 | 已复核结果 |
| --- | --- |
| 课文 | 移位掩码 `[0,1,1,1,0]`，条件概率 `1/16`，总损失 `4 ln 2`，平均 `(4/3) ln 2`，PPL `2.519842`。改变忽略的概率，分值保持。 |
| LLM-E01 | 两次最高频对为 `(c,a)` 和 `(ca,b)`，小片段 `cabca` 编码为 `[cab,ca]`。 |
| LLM-E02 | 两种口径分别为 `(4 词元,7 比特,3.363586)` 与 `(3 词元,6 比特,4)`。 |
| LLM-E03 | A 和 EOS 两行只读 `(0,1)` 与 `(0,1,2)`，改变后续输入不影响 A 行的可读前缀。 |
| LLM-E04 | `AA,AB,BA,BB` 概率依次 `1/2,1/4,1/20,1/5`，和为 `1`，第二词元 B 的概率 `9/20`。 |
| LLM-E05 | 总 NLL `3.133337`，均值 `1.044446`，平移各行与改变忽略行均不改分。全忽略触发异常。 |
| LLM-E06 | 语料 PPL `3.363586`，等权文档平均 `3`。同一文本词元数不同使 PPL 为 `2`、`4`，两种口径的 BPB 都是 `1/2`。 |
| LLM-E07 | 贪心 `AA`、`0.22`，宽度 2 与完整枚举均得到 `BB`、`0.28`。 |
| LLM-E08 | T=1 保留 A、B 并得到 `(2/3,1/3,0)`，T=1/2 只保留 A。 |
| LLM-E09 | 512 个词元的缓存负载 `1 MiB`，每多一个词元增加 `2048` 字节。 |
| LLM-E10 | 两组准确率均为 `5/8`，只甲对是第 `2,6` 题，只乙对是 `3,8`，`4` 题翻转。 |
| LLM-E11 | 总准确率 `74%`，分组 `92%` 和 `56%`，相差 `36` 个百分点。 |
| LLM-E12 | 两组发生率按系统为 `(30%,5%)`、`(10%,25%)`，各总计 `7` 次。 |
| 项目 | 逐行评分因子 `1/3,4/5,1/5`。3 个目标相乘 `4/75`，PPL `2.656646`，词元尾部和因果遮挡检查通过。 |

## 待解决

- 正文引用均已打开并核对，无已登记的待核验条目。课程课件的 Trace Viewer 在本轮网页提取中只显示外壳，因此正文通过已读的课表引用讲次，只从明确打开正文的其他原文引述技术细节。[第 1 讲查看器](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_01.json) · [第 10 讲查看器](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_10.json) · [第 12 讲查看器](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_12.json) · [尝试的第 12 讲原始轨迹](https://cs336.stanford.edu/spring2025-lectures/var/traces/lecture_12.json)
- 对照候选中，SLP 第 7 章能取得文件但本轮正文提取重试出现超时与 TLS 中断。D2L 旧小节入口未读到正文，其序列模型目录可打开。正文采用已核对的第 3 章和逐步解码材料。[SLP 第 7 章](https://web.stanford.edu/~jurafsky/slp3/7.pdf) · [SLP 提取重试入口](https://web.stanford.edu/~jurafsky/slp3/7.pdf?release=20260819) · [D2L 旧小节](https://d2l.ai/chapter_recurrent-neural-networks/language-models.html) · [D2L 序列模型目录](https://d2l.ai/chapter_recurrent-neural-networks/index.html)
- 图谱简报中的必要前置为 Transformer、自然语言处理、基础模型。直接后续为指令微调、推理模型、检索增强生成、智能体系统和 AI for Mathematics。正文保留各自边界，未发现需报告的图谱关系疑点。
