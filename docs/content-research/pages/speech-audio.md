# 语音与音频智能｜speech-audio

## 来源

以下地址于 2026-11-30（JST）实际打开并定位。测试数据、路径、阈值、评分与分组均由本页构造。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Daniel Jurafsky 与 James H. Martin，教材草案封面日期 2026-08-19 | [SA-F Chapter 15: Phonetics and Speech Feature Extraction](https://web.stanford.edu/~jurafsky/slp3/15.pdf)、[SA-S Chapter 16: Automatic Speech Recognition](https://web.stanford.edu/~jurafsky/slp3/16.pdf)。从采样、窗和频谱推进到端到端识别、对齐与词错误率。第 15 章使用 HTTPS 直连成功下载 PDF，并用 pdftotext 阅读第 21–25 页的精确位置。 |
| James Glass 与 Victor Zue，MIT 6.345，Spring 2003 | [讲次目录](https://ocw.mit.edu/courses/6-345-automatic-speech-recognition-spring-2003/pages/lecture-notes/)、[第 5 讲资源页](https://ocw.mit.edu/courses/6-345-automatic-speech-recognition-spring-2003/resources/lecture5/)和 [SA-M Speech Signal Representation 正文](https://ocw.mit.edu/courses/6-345-automatic-speech-recognition-spring-2003/57ec152a0eb7a2050443307141299a09_lecture5.pdf)。对照窗形与宽带、窄带语谱图，再解释离散变换和倒谱。课程目录用于比较教材重点。 |
| Samuele Cornell 与 Jee-weon Jung，CMU 11-751/18-781，Fall 2026 | [教师课程页](https://popcornell.github.io/sru-f26.html)。核对 Learning Objectives 及 Schedule 的 Feature extraction、Acoustic models and alignments、Forward-backward algorithm for CTC、End-to-end ASR。课程还比较 HMM、RNN-T 和基于注意力的识别，正文只保留差异提示。 |
| TensorFlow Core 官方教程 | [Simple audio recognition](https://www.tensorflow.org/tutorials/audio/simple_audio) 的 Convert waveforms to spectrograms、[SA-U Environmental sound classification](https://www.tensorflow.org/tutorials/audio/transfer_learning_audio) 的 About YAMNet、Run inference 与 Split the data。一个示例以词类为输出，一个示例提取可转接的音频特征并按原始声音来源分组。 |
| Graves、Fernández、Gomez、Schmidhuber | [SA-C CTC 奠基论文](https://www.cs.toronto.edu/~graves/icml_2006.pdf)，§3.1–3.2、§4.1。逐帧概率、路径折叠、前向更新与贪心解码的区别。 |
| Shen 等 | [SA-T Tacotron 2 原始论文](https://arxiv.org/pdf/1712.05884)，§2、§3.2–3.3.1。文本到声学特征和特征到波形两阶段，含主观评价与用真实或预测特征的对照。 |
| DCASE 组织方 | [DCASE 2023 Automated Audio Captioning](https://dcase.community/challenge2023/task-automated-audio-captioning) 的 Task description 对照音频描述与转写任务，作为任务范围的背景，正文不引本赛题的指标。 |

SLP、MIT 和 CMU 的教学都安排声学表示并处理时间和输出之间的对应。MIT 从经典信号分析和声学匹配切入，SLP 将特征、两类端到端解法与 WER 连接，CMU 把经典对齐和 CTC、RNN-T 结合成实现课。TensorFlow 补充环境音片段级评估，Tacotron 2 用另一条输出路径讲声码器。语音和声音任务的共用基础是分帧表示、长度与时间关系、可观察的输出和固定评测口径，各自的目标保留独立定义。

## 出处核对

- [SA-F] §15.5.1 实见采样、Nyquist frequency、量化段落。1000 Hz 与 7000 Hz 折叠的等式由本页对余弦周期直接推导。§15.5.2 与图 15.26 给帧长和帧移，§15.5.3 式 (15.15) 及 §15.5.4 图 15.29 给 DFT 及梅尔滤组。正文例子明确使用功率和对数下限，论文 [SA-T] §2.2 的具体实现采用幅度和自己的下限，二者的约定在正文单独说明。
- [SA-M] 第 5 讲印刷页 3–5 对照局部傅里叶分析、矩形和 Hamming 窗，页 10 确认离散变换。正文使用逐帧相对样点索引，对功率求和的玩具滤组权重由本页构造。
- [SA-C] §3.1 式 (2)–(3) 与 [SA-S] §16.5 图 16.13 核对给定输入后帧概率乘积、先压缩再删空白。最短帧数是本页在折叠规则上补的直接证明。
- [SA-C] §4.1 初始行、式 (6)–(8) 和图 3 核对留、前进一格、允许时跨空白及两个终止态；正文用从零编号的状态。[SA-S] §16.5.1 式 (16.16)–(16.18)、§16.5.2 式 (16.20)–(16.21) 核对路径与文本概率、负对数似然。四帧主例及两帧贪心反例为本页构造。
- [SA-S] §16.6 的 WER 定义式、对齐例及 Text normalization before evaluation 核对单位程序和分母。分组加权与等权比较为本页设计，并用参考词数的公式核对。
- [SA-T] §2.1–2.2、图 1 核对声学模型与声码器接口、相位损失和时频特征。§3.2 核对主观 MOS、§3.3.1 表 2 对照预测与参考特征输入。本页的耗时和配对评分为计算练习。
- [SA-U] About YAMNet、Run inference 核对按事件给分数及帧分数聚合；ESC-50 dataset 内 Load the audio files and retrieve embeddings、Split the data 核对保留原录音分组。阈值、micro F1 计算、重划和语料泄漏模拟均用本页的合成数据。

## 复核

运行 `python -X utf8 docs/content-research/checks/speech-audio.py`。路径前向用 Fraction，独立枚举并按折叠结果汇总全量概率，六帧情形对 729 条路径和 127 个候选文本逐项核对，包括无合法路径和空文本。DFT、余弦和对数用标准库复算，其余指标尽可能用精确有理数求值。复算只使用脚本内置样点、概率和评估记录。

| 项目 | 实跑结果 |
| --- | --- |
| 主例 | 四帧状态表的分母为 4、16、32、128。16 条路径中五条折叠为 aa，接受状态权重之和 75/128，负对数似然约 0.534542150383。 |
| SA-E01 | 窗长 25 ms、帧移 10 ms，98 帧，末帧起点 15520，剩余 80 个样点。 |
| SA-E02 | 折叠频率的 32 个余弦样点逐一相同，前五值为 1、√2/2、0、−√2/2、−1。 |
| SA-E03 | DFT 为 (0,4,0,4)，单边功率 (0,16,0)，两带能量 16、4，对数约 2.772589、1.386294，零帧下限对数约 −2.772589。 |
| SA-E04 | 一般路径、全空白路径、相邻重复回归分别输出 aabb、空、aa。 |
| SA-E05 | 穷举得到 aaabb 的最短路径长 8，指定路径也恰长 8。 |
| SA-E06 | 贪心输出空，空文本概率 9/25，a 为 16/25，质量加总为 1。 |
| SA-E07 | 动态规划距离 3，给出的对齐有替换、删除、插入各 1，WER 为 3/5。 |
| SA-E08 | 分组 10%、20%，词数加权 11%，等权组均值 15%。 |
| SA-E09 | 33600 样点、1.4 秒、实时率 0.4。 |
| SA-E10 | MOS 为 11/3、23/6，配对差均值 1/6。 |
| SA-E11 | 三个阈值的混淆计数分别 (3,2,0)、(3,0,0)、(1,0,2)，micro F1 为 3/4、1、1/2。 |
| SA-E12 | 三对集合分别有 R2、R1、R4 重叠，按组重划的切片数为 6、2、1，所有组交集空。 |

## 待解决

- 正式引文无待核验项。候选 [SLP 第 17 章单章链接](https://web.stanford.edu/~jurafsky/slp3/17.pdf) 通过网页打开两次超时，完整本 [作者站 PDF](https://web.stanford.edu/~jurafsky/slp3/ed3book.pdf) 的检索层混现新旧章节编号，二者均未作为定位出处，TTS 改用已实开的论文。候选 [DCASE 2024 多标签音频分类地址](https://dcase.community/challenge2024/task-multi-label-audio-classification-with-noisy-labels) 无法访问，未据此写任何统计或任务细节。
- 未发现图谱关系疑点。深度学习前置提供分类概率和损失，短时谱所需离散变换在本页给出并复算。调和分析是图谱的推荐关联。本页没有直接后续。
