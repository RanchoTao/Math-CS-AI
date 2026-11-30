# 检索增强生成

核验日期为 2026-12-01（JST）。

## 成熟实现

- DPR 以独立编码获得候选并用含答案跨度的检索命中率评估。核对 §2 末尾、§3.1 Overview、Eq. (1)、脚注 3 以及 §5.1 Table 2。[DPR 原文](https://arxiv.org/pdf/2004.04906)
- 经典 RAG 令一个外部片段成为隐变量，比较对完整输出和逐位置的两种求和顺序。核对 §2.1 两个概率式与 §2.2 的双编码器、最大内积检索。[RAG 原文](https://arxiv.org/pdf/2005.11401)
- FiD 分别编码问题和每段证据，再把全部编码交给解码器。核对 Retrieval、Reading、Figure 2 和 Figure 3。[FiD 原文](https://arxiv.org/pdf/2007.01282)
- ALCE 用引用集合能否支持一条主张、单条引用是否相关分别给分。核对 §3.3 和 Figure 3。习题用指定支持集合精确计数，实际 ALCE 用自然语言推断模型。[ALCE 原文](https://aclanthology.org/2023.emnlp-main.398.pdf)

核心是检索候选、按证据作答并分开衡量各环节。DPR 关注排序与读者接口，RAG 讲解显式潜变量，FiD 对全部候选编码做解码融合，ALCE 直接检验生成文本的引证。候选权重在本页算例中指定为归一。展馆资料、版本、预算和标注均为合成。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/retrieval-augmented-generation.py` 使用 Python 标准库。主例 3/16 与 35/144，差 1/18；RG-E01 核验 3 个窗口和跨边界；RG-E02 前二 B、C；RG-E03 得 1/2、1/4 与 1、3/4；RG-E04 为 2/3；RG-E05 保留 A、C 且剩 2；RG-E06 为 1/2 与 3/4；RG-E07 检查两类相等构造；RG-E08 为 144 与 48；RG-E09 为 2/3 与 3/4；RG-E10 无效 1，有效唯一 2；RG-E11 两次提升 4/15、7/30；RG-E12 分组 4/5、1/5，总体 23/40。
