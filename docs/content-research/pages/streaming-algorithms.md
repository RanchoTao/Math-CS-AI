# 流式算法（streaming-algorithms）

- 阶段与范围。L5，理论计算机科学。单遍更新模型、重频候选、可合并草图、二阶矩和空间下界。
- 共同核心。Stanford、MIT 和 UIC 课程先固定频率向量、更新模型及空间，再用随机摘要处理去重和频率查询。Cormode 与 Muthukrishnan、Alon 等以及 Misra 与 Gries 给相应的一手构造。
- 主要差异。Misra–Gries 给确定性候选，Count-Min 给非负频率的加性高估界，AMS 用随机符号和四阶分析，理想最小哈希需要另行估计支持大小。精确确定性下界与随机近似承诺的输出不同。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [STR-C · Cormode 与 Muthukrishnan, Count-Min Sketch](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/papers/cm-full.pdf) | 2026-11-30 | §3 的宽深和更新，§4.1 非负点查询 Theorem 1 及证明 |
| [STR-A · Alon 等, Frequency Moments](https://theory.stanford.edu/~matias/papers/ams_jcss.pdf) | 2026-11-30 | §1 频率矩定义，§2 Theorem 2.2 的期望、方差、平均和中位数，末尾空间讨论 |
| [STR-M · Misra 与 Gries, Finding Repeated Elements](https://www.cs.utexas.edu/~misra/scannedPdf.dir/FindRepeatedElements.pdf) | 2026-11-30 | §1 的第二遍确认，§3 的 k-reduced bag、定理和算法 (3) |
| [STR-I · MIT 6.854 Lecture 5](https://courses.csail.mit.edu/6.854/19/Notes/n5-streaming.html) | 2026-11-30 | Count-Min Sketch Algorithm 的 Markov 界与独立行 |
| [STR-S · Stanford CS 368 Lecture 1](https://cs368-stanford.github.io/spring2022/lectures/lecture1-notes.pdf) | 2026-11-30 | 单遍模型、§3 Counting Unique Entries、最小均匀哈希的期望 |
| [STR-U · UIC CS 594, Linear Sketch](https://www.cs.uic.edu/~xiaorui/cs594/notes/notes_20.pdf) | 2026-11-30 | §2–3 流和转门模型，§5 线性摘要，§7 的桶查询 |
| [Cormode 的期刊论文索引](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/html/CormodeMuthukrishnan04CMJalg.html) | 2026-11-30 | 核对期刊题名、卷期与年份 |
| [MIT Algorithmic Techniques for Massive Data](https://www.mit.edu/~andoni/F15_AlgoTechMassiveData/index.html) | 2026-11-30 | 主题表中 approximate counting、F₂、Count-Min 与 CountSketch 的 讲次 |

## 待核验

- Oxford 的旧域名 PDF 地址无法访问。已从现行作者页目录打开同论文的完整稿。 [旧域名 PDF](https://www.cs.oxford.ac.uk/graham.cormode/pubs/papers/cm-full.pdf)

## 复核

运行 `python docs/content-research/checks/streaming-algorithms.py`。复算键频率、槽抵消、碰撞、分片桶、取小及多查询上界。枚举随机符号和等长前缀组合，核验矩的方差及每对前缀的可区分后缀。主例和 12 题均有输出。

| 项目 | 结果 |
| --- | --- |
| 主例 | 两行桶 (4,2,2)、(2,5,1)，点查询 (4,2,1,2) |
| STR-E01–E04 | 矩 (2,6,20)；候选 a=3、c=1；至少八槽保证频率 4；数组 2800 比特 |
| STR-E05–E08 | 深度 8；先合并得 4、先查询合计 3；负数碰撞估为 1；AMS 期望 6、方差 36 |
| STR-E09–E12 | 中位数失败界 5/32；最小哈希期望 1/6；精确问题至少 7 比特；精确率 2/3、召回率 1 |

## 图谱关系

必要前置为随机算法与计算复杂性，暂无直接后续；在线算法及通信复杂性作同群对照。本轮未发现须报告的疑似错误。
