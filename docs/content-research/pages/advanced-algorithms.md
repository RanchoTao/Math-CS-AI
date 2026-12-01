# 高级算法审核记录

## 来源

- [AAC1] CMU 15-451/651 第 11 讲：Network Flows I。2026-11-30（JST）打开。§1 流约束和净源流；§1.2 割容量与净流上界；§2 残量、Ford–Fulkerson 及最优性定理；§3 二分匹配归约。 [原文](https://www.cs.cmu.edu/~15451-f22/lectures/lec11-flow1.pdf)
- [AAC2] CMU 15-451/651 第 12 讲：Network Flows II。2026-11-30（JST）打开。§2 Shortest Augmenting Paths Algorithm (Edmonds-Karp)，BFS、增广次数和 O(nm²) 代价。 [原文](https://www.cs.cmu.edu/~15451-f22/lectures/lec12-flow2.pdf)
- [AAMF] MIT 6.046J 第 13 讲：Network Flow。2026-11-30（JST）打开。第 13 讲 Flow networks、A flow on a network、Max-flow, min-cut theorem 与 Ford-Fulkerson max-flow algorithm。 [原文](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/ac6b6e8ac932bb5dfb6506fd0db9d5ad_MIT6_046JS15_lec13.pdf)
- [AAR] MIT 6.046J 第 6 讲：Randomized Algorithms 中的 Quicksort。2026-11-30（JST）打开。第 6 讲 PDF 第 3–5 页，Quicksort、Randomized Quicksort 和随机枢轴。 [原文](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/cb55cb123a557eed0738a1187a452c24_MIT6_046JS15_lec06.pdf)
- [AAF] MIT 6.856 第 11 讲：Fingerprinting。2026-11-30（JST）打开。Fingerprinting 中 Verifying matrix multiplications、Freivald’s technique 及 How improve detection prob? 段。 [原文](https://classes.csail.mit.edu/6.856/current/Notes/n11-fingerprint.html)
- [AAS1] Stanford CS261 第 1 讲：Approximation Algorithms。2026-11-30（JST）打开。第 1 讲 §2.1 Definitions 与 §2.2 The Algorithm，未覆盖边的两个端点及匹配下界。 [原文](https://theory.stanford.edu/~trevisan/cs261/lecture01.pdf)
- [AAS4] Stanford CS261 第 4 讲：Metric TSP and Set Cover。2026-11-30（JST）打开。第 4 讲 §2 The Set Cover Problem 中按新增未覆盖元素数选组的贪心步骤。 [原文](https://theory.stanford.edu/~trevisan/cs261/lecture04.pdf)
- [AAO] CMU 15-451：Online Algorithms。2026-11-30（JST）打开。PDF 第 4–6 页 Online versus Offline、Terminology；第 7–11 页租买模型和确定性下界。 [原文](https://www.cs.cmu.edu/~15451-f20/LectureNotes/online.pdf)

### 三套独立教学实现

- MIT 6.046J（2015 春季）按技术主题安排增量改进、随机化、匹配和近似。随机快速排序用均匀随机的枢轴，网络流讲残量与最小割。补充对照 MIT 6.856 讲义里矩阵积检查的单向错误和重复试验。 [6.046J 讲义目录](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/pages/lecture-notes/) · [6.856 Fingerprinting](https://classes.csail.mit.edu/6.856/current/Notes/n11-fingerprint.html)
- CMU 15-451/651（2022 秋季）的网络流分成基本流、割和匹配，再到最短增广路、阻塞流及费用变体。其讲义给出残量可达割的完整证明。另用 CMU 2020 年 Miller、Sutner 讲义中逐日租买的精确下界。 [课程安排](https://www.cs.cmu.edu/~15451-f22/schedule.html) · [在线算法讲义](https://www.cs.cmu.edu/~15451-f20/LectureNotes/online.pdf)
- Stanford CS261 的 Trevisan 课程安排把顶点覆盖、集合覆盖与一般近似分析相连，也安排最大流和在线租买。其无权顶点覆盖和单位成本集合覆盖的例子允许先分析组合下界，再进入线性规划。 [课程安排](https://theory.stanford.edu/~trevisan/cs261/) · [顶点覆盖](https://theory.stanford.edu/~trevisan/cs261/lecture01.pdf) · [集合覆盖](https://theory.stanford.edu/~trevisan/cs261/lecture04.pdf)

课程页及以上讲义均于 2026-11-30（JST）打开。交叉内容是可核验的可行性、最优证书与算法性能比较。MIT 与 CMU 重点交叉核对残量图，Stanford 与 CMU 对照在线决策和最大流，MIT 与 Stanford 对照随机或近似方法。正文用流构造主线，其他主题各用小实例说明分析方法，费用流、阻塞流、线性规划和较深的随机对抗模型作为课程差异留在报告里。

## 出处核对

- 「流网络与可行流」与 [AAC1] §1 的容量、守恒和净源流定义一致；[AAMF] 第 13 讲的流网络和流量段独立对照。
- 「残量边与增广路」与 [AAC1] §2 的两类容量及反向撤销一致。为说明合并语义，题设原图只用没有反平行原边或平行边的实例。
- 「s–t 割与容量」与 [AAC1] §1.2 的方向和净流约定一致。
- 「最小化近似比」用 [AAS1] §2.1–2.2 的顶点覆盖例对照可行解的 2·OPT 上界。正文显式规定 OPT>0。
- 「严格竞争比」与 [AAO] PDF 第 4–6 页完整输入、前缀决策和零额外代价的比较一致。租买例的严格比值对每个正长度 T 定义。
- 主推导根据 [AAC1] §1.2 与 §2 的最优性证明逐步核对。教材从停机残量可达集出发，正文先独立推出跨割净流上界，再从正反两方向证明等号。整数终止依赖从零流起步且每轮至少增 1。
- 主例用 [AAC1] §2 的反向边语义和可达集证书验算。边表、第一条选择和三轮路径为原创。
- 反向边和割的误区分别来自 [AAC1] §2、§1.2；重复试验的独立性来自 [AAF] 的位向量检查；在线离线基准对照 [AAO] PDF 第 4–6 页。
- [AAR] 仅引用随机快速排序部分。其矩阵积小节的网页文本出现概率不等号方向不一致，正文对错误候选的界以 [AAF] 的可核对推导与 AA-E08 的独立枚举为准。

## 复核

运行 `python docs/content-research/checks/advanced-algorithms.py`。脚本只依赖标准库，逐项核对容量、守恒、净流并枚举割，随机与比值计算用 `Fraction`。主证明和任意天数的竞争保证另按代数推导手检。

| 项目 | 方法与结果 |
| --- | --- |
| 主例 | 手选路径的增广量 2、2、1。原边最终流量 (3,2,0,3,2,2,3)，S={s} 的割容量及流值均为 5。 |
| AA-E01 | 检查每边限额和各点净流，原候选可行且值 5；末项改 2 后 v 净流出 −1。 |
| AA-E02 | u→v 的正、反残量都是 1，指定路径残量 2、1、2；瓶颈 1，新流 (3,3,0,3,3)，值 6。 |
| AA-E03 | 出割、入割、净流、割容量依次为 6、1、5、9。 |
| AA-E04 | 四割容量 7、6、8、5，证书流达到 5。将 p→q 降到 1 时，四割容量 7、5、8、5，BFS 给 {s,p}，最优值仍 5。 |
| AA-E05 | 字母序 BFS 路径与增广量为 (s→p→t,1)、(s→q→t,3)、(s→p→q→t,1)，边流 (2,3,1,1,4)，原割 {s,p,q} 值 5。 |
| AA-E06 | 实作单位容量归约并枚举割，匹配为 A→3、B→1、C→2、D→4，值 4；删 D→4 后值 3。 |
| AA-E07 | 枚举 24 个枢轴优先顺序，秩 2、5 共比较 12 次，概率 1/2；比较总次数 116，均值 29/6。 |
| AA-E08 | 四个位向量中错误通过 (0,0)、(1,0)，穷举三次独立取样，概率分别 1/2、1/8。 |
| AA-E09 | 星图极大匹配只取 1 边、策略覆盖 2 点，穷举最优覆盖 1 点，比值 2。 |
| AA-E10 | 贪心按 A、B、C 覆盖，最优 B、C；实际比 3/2。 |
| AA-E11 | T=2、5、8 的在线代价 2、9、9，离线 2、5、5，比值 1、9/5、9/5。 |
| AA-E12 | 对每阈值例从停日枚举核对公式 (d+5)/min(d+1,5)。上界与最坏证据由书面论证覆盖任意天数，最优 d=4，比值 9/5。 |
| 项目对照 | 主例 s→a 容量降为 2 后可证最优为 4，a→c 容量降为 1 后仍可证最优为 5。 |

## 待解决

- 八条正文链接本机 HTTPS 均返回 200。矩阵积概率的讲义差异已按上文处理，无待核验的正文引用。
- 未发现图谱关系疑点。前置只依赖算法设计的图搜索和论证、概率的有限样本与独立性。二维乘法例使用显式算术，不需要额外线性代数课程。近似部分只给最简单的可验证例子，为直接后续节点留出系统方法。
