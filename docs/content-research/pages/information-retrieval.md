# 信息检索审核记录

## 来源

四套独立一手资料覆盖从语料统计、候选检索到结果评估的工作链。Stanford 托管的 Cambridge University Press 教材把布尔表合并、词项加权和相关性评估放在同一框架。Apache Lucene 给出可落实的正值 BM25 IDF。Meta Faiss 指出归一化与索引扫描范围对向量结果的影响。NIST trec_eval 给出按等级顺序与截断计算 nDCG 的参考实现。页面取共同的检索与评价口径，在一套自编资料卡语料上贯穿过程，并将向量输入作为已给定表示。

| 来源 | 本轮打开日期（JST） | 查读位置 |
| --- | --- | --- |
| [IR1] [Manning、Raghavan、Schütze，Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/pdf/irbookprint.pdf) | 2026-11-30 | Stanford 托管的 2009 在线版。§§1.2–1.4 的倒排表与求交，§2.4.2 的位置，§§6.2.1–6.2.2 的 TF-IDF，§§8.1、8.3–8.4、8.6 的评估，§11.4.3 的 BM25。 |
| [IR2] [Apache Lucene 10.4.0 BM25Similarity](https://lucene.apache.org/core/10_4_0/core/org/apache/lucene/search/similarities/BM25Similarity.html) | 2026-11-30 | idf(docFreq,docCount) 方法给出的加一平滑，avgFieldLength 方法文档。 |
| [IR3] [Faiss MetricType and distances](https://github.com/facebookresearch/faiss/wiki/MetricType-and-distances) | 2026-11-30 | METRIC_INNER_PRODUCT 和 How can I index vectors for cosine similarity?，查读归一化和平方距离的对应式。 |
| [IR4] [Faiss indexes](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) | 2026-11-30 | Summary of methods 中 IndexFlatIP 与 IndexHNSWFlat 的穷举栏和 HNSW 小节的搜索深度设置。 |
| [IR5] [NIST trec_eval，m_ndcg_cut.c](https://github.com/usnistgov/trec_eval/blob/main/m_ndcg_cut.c) | 2026-11-30 | te_calc_ndcg_cut 中，把结果等级直接作为增益除以 log₂(i+2)，并按截断的理想折扣和归一化。 |

同日打开了 [Faiss IndexFlat API](https://faiss.ai/cpp_api/struct/structfaiss_1_1IndexFlat)，核对保存全向量和穷举搜索的约定。

## 出处核对

- [IR1] §§1.2–1.4 与 §2.4.2 支撑分词后倒排、双指针与位置判定。展馆记录、词项与查询均为原创，采用显式空格和零起始位置。另以直接窗口检查短语结果。
- [IR1] §11.4.3 的词频与长度分式和 [IR2] 的正值 IDF 共同定义本页 BM25。查询去重、同分规则和展示候选是教学约定。主推导自行通分证明词频增量递减，再说明仅遍历有词频的记录与全库求和等价。未承诺得分等同某个现成搜索引擎的完整配置。
- [IR3] 提供非零向量的余弦、内积和距离关系。[IR4] 提供穷举与近似索引的算法口径。近邻重合与人工标签召回的例子独立设计，未运行实际 ANN 或声称延迟测量。
- AP、分段结果与开发测试划分见 [IR1] §§8.1、8.3–8.4。分级增益使用 [IR5] 的原始等级与折扣约定。相关集合与理想增益的分母在页面练习里均为正。

## 复核

执行 `python -X utf8 docs/content-research/checks/information-retrieval.py`，正文与 12 题断言全部通过。计数、BM25 长度因子、AP 和召回使用 `fractions.Fraction`。余弦和对数用标准库、精确表达式及指定小数位交叉核对。语料和标注均为本项目编写，未读取外部文档。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主推导与例子 | 比较前 10 个精确词频增量，验证恒等式与严格递减。长度均值 16/5、共同 IDF ln(12/7)，四候选系数依次是 14144/5985、128/73、128/95、32/29。倒排累加与遍历文档给同一顺序 D1、D2、D5、D4。 |
| IR-E01 | shell 位置分组为 D1 [1,2]、D2 [1]、D4 [0]，词频 2、1、1。archive 分组 D2 [3,4]、D3 [2]。交集 D2。 |
| IR-E02 | 双指针执行 6 次当前值比较，交集 [4,9]。另测空输入。 |
| IR-E03 | 位置核对与逐词滑窗一致，三查询依次 D1/D2、空、D1。 |
| IR-E04 | fossil、meteor、archive 的 df 为 3、1、2。通过 ln 的精确参数比较排名 D3、D5、D1、D2。 |
| IR-E05 | b=0 时系数均为 1。b=1/2 时 D2、D4 系数为 64/73、32/29。 |
| IR-E06 | 点积 2、1、−1 排 A/B/C，余弦 1/√2、1、−1 排 B/A/C。单位向量平方距离亦对应反序。 |
| IR-E07 | 合并候选为 D1、D2、D5，整集合的相关召回上界 2/3，只显示一篇时 1/3。 |
| IR-E08 | P@3、Recall@3 都是 2/3，AP=29/36，RR=1。 |
| IR-E09 | DCG=3.5，IDCG≈4.761859507，nDCG≈0.735006985，三位小数 0.735。 |
| IR-E10 | 近似对精确前 3 的重合 2/3，精确与近似结果的相关召回分别 1/2 和 0。 |
| IR-E11 | 固定两条合成查询逐项比较，词频基线宏 P/R 为 1/2、5/12，BM25 为 3/4、2/3。 |
| IR-E12 | 以余弦穷举，D1、D2 同得 3/√10，D3 为 0，D4 为 1/√2。排除 D5 后前 3 为 D1、D2、D4。另测查询零向量错误分支。 |

## 待核验与图谱

五条正文来源全部查读。Stanford 对应布尔处理段落的 HTML 入口曾超时，使用同出版社、同作者的官方整书 PDF §1.3 查读并引用。

必要前置是数据结构、概率论和自然语言处理。这里从分词或已给向量出发，基本搜索候选、相关性排序与离线评价在本节点展开。两条直接后续是检索增强生成和智能体记忆系统，生成、引用验证与记忆写入各在后续处理。未发现需报告的图谱关系疑点。
