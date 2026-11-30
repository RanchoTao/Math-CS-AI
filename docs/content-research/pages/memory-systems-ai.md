# 智能体记忆系统

核验日期为 2026-12-01（JST）。

## 成熟实现

- MemGPT 把输入窗口和外部归档分成不同层级，通过队列管理和调用显式移动记录。核对 §2.1–§2.3 与 §3.1.1 的跨会话检索实验。[MemGPT 原文](https://arxiv.org/html/2310.08560v2)
- Generative Agents 用事件流、混合评分和引用原始证据的反思记录构造跨时任务。核对 §4.1 Memory and Retrieval、Figure 6 和 §4.2 Reflection。[Generative Agents 原文](https://arxiv.org/html/2304.03442)
- LongMemEval 把评测拆成证据查找和答案判定，分离索引、检索与读取，并检验动态更新和缺证。核对 §3.2、§3.3、§4.1、§4.2 的 CP 1–4、§5.2–§5.5 及 Table 4。[LongMemEval 原文](https://arxiv.org/html/2410.10813v2)

共同核心是带来源的写入、从窗口外选择信息、在有限上下文读取。MemGPT 更重视上下文换入换出，Generative Agents 更重视事件与派生反思，LongMemEval 提供事件时间查询和分阶段指标。授权删除、作用域和最优化反例是本页将证据选择应用到合成记录时的设计，不归因给论文。

## 待核验项

所引用的三套实现均打开。探索时将相近编号误作 LoCoMo 候选，带版本的 URL 返回 404，无版本打开后确认为 BitNet 论文，故未入页。[返回 404 的候选](https://arxiv.org/html/2402.17764v3) · [核实题名的无版本 URL](https://arxiv.org/html/2402.17764)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/memory-systems-ai.py` 使用标准库分数、贪心及子集枚举、时间查询和依赖遍历，打印主例及 MS-E01–E12 并断言。主例 A 为 9/10，B、C 合计 7/5；MS-E01 预算 17、12；MS-E02 窗口 c,d，删除后归档 a,c,d；MS-E03 A、B、拒答；MS-E04 8、11、4；MS-E05 9/80；MS-E06 预算 5、6 的穷举分别取 A、B+C；MS-E07 失效 a,s,z；MS-E08 11、10、20；MS-E09 精确率 2/3、召回率 1/2；MS-E10 5/6、1/4、3/5；MS-E11 3/4、1/6；MS-E12 2/3、5/6、1/6、1/4。
