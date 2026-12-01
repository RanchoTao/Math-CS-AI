# 对抗机器学习审核记录

## 来源

三套独立成熟的验证方法见 Tsuzuku 等的分差证书、Gowal 等的区间传播、Cohen 等的高斯平滑。三者都先声明评估的变化范围，再要求在整个指定范围内保持分类条件。分差证书用函数变化上界检验领先量，区间传播为各层构造包围区间，高斯平滑针对另一个按概率投票定义的分类规则。NIST 给出阶段词汇和评测记录要求，联合数据指南支持数据出处核验，Geifman 与 El-Yaniv 支持拒判的风险与覆盖度量。本页用人工分数、固定宽度与合成证据记录讲防御，没有把任何论文实验对象作为练习输入。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [AM1] [NIST AI 100-2e2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf) | 2026-11-30 | §2.1 Attack Classification，§§2.1.1–2.1.4 的学习阶段、目标、能力和知识词汇。 |
| [AM2] [Tsuzuku、Sato、Sugiyama，NeurIPS 2018](https://proceedings.neurips.cc/paper/2018/file/485843481a7edacbfce101ecb1e4d2a8-Paper.pdf) | 2026-11-30 | §3 Problem Formulation 的 guarded area，§4.1 Lipschitz Constant and Guarded Area，命题 1–2 的分差及变化上界。 |
| [AM3] [Gowal 等，ICCV 2019](https://openaccess.thecvf.com/content_ICCV_2019/papers/Gowal_Scalable_Verified_Training_for_Provably_Robust_Image_Classification_ICCV_2019_paper.pdf) | 2026-11-30 | §3 Interval Bound Propagation 与 Elision of the Last Layer，图 2、式 (5)–(8) 的区间与外包保证，§4 表 2 的原始与已证口径。 |
| [AM4] [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) | 2026-11-30 | Measure 导言与表 3 Measure 2.1、2.3、2.5、2.7，记录测试集、条件、局限和安全韧性。 |
| [AM5] [联合指南 AI Data Security](https://media.defense.gov/2025/May/22/2003720601/-1/-1/0/CSI_AI_DATA_SECURITY.PDF) | 2026-11-30 | Source Reliable Data and Track Data Provenance，Verify and Maintain Data Integrity During Storage and Transport。 |
| [AM6] [Cohen、Rosenfeld、Kolter，ICML 2019](https://proceedings.mlr.press/v97/cohen19c/cohen19c.pdf) | 2026-11-30 | §3.1 Robustness Guarantee，定理 1、式 (2)–(3) 的类别概率界和开球半径。 |
| [AM7] [Geifman、El-Yaniv，NeurIPS 2017](https://proceedings.neurips.cc/paper_files/paper/2017/file/4a8423d5e91fda00bb7e46540e2b0cf1-Paper.pdf) | 2026-11-30 | §2 Problem Setting 的拒判定义、覆盖率及式 (1) 的选择性风险。 |

同日还打开 [NIST 分类报告的最终版入口](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)、[NIST 对抗机器学习术语页](https://csrc.nist.gov/glossary/term/adversarial_machine_learning) 和 [AI RMF 总件](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)，核对版本与范围。本页对风险家族的描述限于阶段、对象和防御证据。

## 出处核对

- [AM1] §2.1 分开训练与部署，并说明其他威胁模型维度。[AM5] 指导记录来源、版本、存储与流转完整性。AM-E01、AM-E10 用虚构状态表检验证据是否齐全。
- [AM2] §§3、4.1 的分差概念及两个命题支持局部证书。[AM3] §3 图 2 及仿射区间计算支持宽度和外包。本页用三角不等式推出加权盒的逐类下界，所有人工系数、观察值和开端点处理为自主编写。[AM3] 说明独立盒近似的松弛，AM-E05 用共享表达式验证这一点。
- [AM3] §4 和 [AM4] Measure 2 支持统一测试对象、区分参考错误与已证量。AM-E06 再把假设下的范围错误按参考错误、固定证据已知错误与未知分解，计算都是固定台账。分组阈值不是标准中的普适要求。
- [AM6] 式 (2)–(3) 的类别概率界与 L₂ 球属于平滑规则，本课只用给定的概率数据做数值对照。[AM7] 按接受集计算条件风险，本页另算全体中的正确且接受比例。

## 复核

运行 `python -X utf8 docs/content-research/checks/adversarial-ml.py`。Python 3.13.9 中，主例和 12 题全部通过。区间、计数与指标用标准库 `fractions.Fraction` 精确复算。正态分位数用 `statistics.NormalDist`，按符号对称性和参考数值交叉核对。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导和主例 | 合成分数分别 5/4、1、3/4，分差 1/4、1/2，变化界系数 1、7/4，开区间端点 1/4。以直接仿射区间和三角界两种计算复核 ρ=1/5 的下界 1/20、3/20。 |
| AM-E01 | 训练类现有 1、待补 2；推断类现有 2、待补 1；合计现有 3、待补 3。 |
| AM-E02 | 归一化宽度 3/50、1/4，变化至多 17/25，分差下界 7/100。 |
| AM-E03 | 有效端点 1/4、1/2，常量差 1/10。两组下界分别 (3/16,3/16,1/10) 与 (0,1/8,1/10)。 |
| AM-E04 | 仿射层 [1/4,3/2]、[−1/4,3/4]，ReLU 后 [1/4,3/2]、[0,3/4]，分差 [3/8,2]。 |
| AM-E05 | 各项分开传播为 [−4/5,6/5]，合并同一项为 [1/5,1/5]。 |
| AM-E06 | 参考错误率 3/12、证书正确率 5/12，范围错误界 [5/12,7/12]。 |
| AM-E07 | 甲覆盖 2/6、条件错误 0、正确被接受 2/6。乙依次 4/6、1/4、3/6。空接受集的条件错误未定义。 |
| AM-E08 | 两方案参考正确率 5/6。甲证书编号 1、3；乙为 1、2、3、6。相应证书率 2/6、4/6。 |
| AM-E09 | 高斯半径约 0.337244875，两概率界均为 1/2 时计算值为 0。 |
| AM-E10 | A、E 通过，B 明确不符，C、D 待补证。 |
| AM-E11 | 甲分组 (2/3,0/3)，乙分组 (3/3,1/3)，组 H 都未达到 1/2。 |
| AM-E12 | 对预算逐次计算证书集合，大小为 4、3、2、1，各后继集合包含于上一组。 |

## 待核验与图谱

正式来源均已在本轮读取对应位置。NIST 分类报告首次请求超时，随后同址成功打开正文，定位 §§2.1.1–2.1.4。无正式引文待核验。

必要前置为鲁棒机器学习和网络空间安全基础。本页沿用其分布变化与基本防御范围概念，区分输入测量范围的证明、训练批次的完整性证据和独立评测口径。图谱无直接后续，完成标准表述为同群应用。未发现有证据支持的图谱疑点。
