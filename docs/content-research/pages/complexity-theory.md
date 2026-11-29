# 计算复杂性审核记录

## 三套教学实现

- MIT 18.404J（Fall 2020）从计算模型和语言定义 P、NP，再用映射归约、空间类和量词公式说明资源限制。其工作空间和固定输入的配置计数支撑本页后半。
- Boaz Barak 的开放教材从有限输入上的计算任务出发，仔细给出归约方向、验证器和完全性，特别适合逐步核对从 3SAT 改写到独立集的构造。
- UC Berkeley CS 170（Fall 2005）的讲义以算法设计常见的图问题串联 SAT、独立集、团和顶点覆盖，展示同一困难关系如何跨问题传递。
- 三套实现的共同核心是按编码长度讨论多项式时间、区分判定或验证与求解、用守住肯否答案的归约推出困难关系。Barak 和 Berkeley 都明确给出独立集构造。空间计量、coNP、L 和量词公式采用 MIT 概念顺序，Clay 页面只用于核对开放问题状态。

## 来源

核验日期按日本时间。下表八个网址均打开正文核对，同时由直接 HTTPS GET 复查并返回 200。PDF 页码从 1 起算。

| 标签 | 一手正文 | 打开日期 JST | 核对位置 |
| --- | --- | --- | --- |
| CTM14 | [MIT 18.404J 第 14 讲：P and NP, SAT, Poly-time Reducibility](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/45e2fd621349cfd7c9faf93a6ba134a3_MIT18_404f20_lec14.pdf) | 2026-11-30 | 第 2 页 TIME 与 P，第 6 页 P/NP，第 11 页 SAT，第 12 页 Polynomial Time Reducibility |
| CTM17 | [MIT 18.404J 第 17 讲：Space Complexity, PSPACE, Savitch’s Theorem](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/9b025394d997750b3cd765c7a074881f_MIT18_404f20_lec17.pdf) | 2026-11-30 | 第 2 页工作带与 PSPACE，第 3–4 页时间空间关系、NP⊆PSPACE、coNP 与 UNSAT，第 5–6 页量词公式与递归求值 |
| CTM18 | [MIT 18.404J 第 18 讲：PSPACE-Completeness](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/88f789664d3236a64481714fc911d119_MIT18_404f20_lec18.pdf) | 2026-11-30 | 第 2 页类包含图，第 5 页 PSPACE 完全性的两个条件，第 6 页 TQBF 定理 |
| CTM20 | [MIT 18.404J 第 20 讲：L and NL, NL = coNL](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/c9b742bd624556b45ac75ea2fb133b32_MIT18_404f20_lec20.pdf) | 2026-11-30 | 第 2 页 Review: log space 的只读输入模型和 L，第 3 页固定输入的配置计数及 L⊆P |
| CTB14 | [Boaz Barak《Introduction to Theoretical Computer Science》第 14 章：Polynomial-time reductions](https://introtcs.org/public/lec_12_NP.html) | 2026-11-30 | 第 14 章归约定义和方向，The independent set problem 中定理 14.8、算法 14.9，以及下接的补图归约 |
| CTB15 | [Boaz Barak《Introduction to Theoretical Computer Science》第 15 章：NP、NP completeness 与 Cook–Levin](https://introtcs.org/public/lec_13_Cook_Levin.html) | 2026-11-30 | 第 15 章定义 15.1 与其后的证书长度上界变体，P⊆NP 讨论，定理 15.6 与 NP 完全性 |
| CTU | [Berkeley CS 170 Notes 19：Complexity](https://people.eecs.berkeley.edu/~jordan/courses/170-fall05/notes/lecture19.pdf) | 2026-11-30 | PDF 第 1–2 页已知算法、下界和 P vs NP，§10.1 的独立集三角形构造与双向证明，§10.2 补图归约及 §10.3 顶点覆盖 |
| CTP | [Clay Mathematics Institute：P vs NP](https://www.claymath.org/millennium/p-vs-np/) | 2026-11-30 | 页面 Unsolved 标记与问题介绍，核对 P vs NP 的公开状态 |

另打开了 [MIT 18.404J Fall 2020 讲义目录](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/resources/lecture-notes/) 和 [Umesh Vazirani 的 CS 170 NP 完全性讲义](https://people.eecs.berkeley.edu/~vazirani/s99cs170/notes/npc.pdf)，均为 2026-11-30 JST。目录用于核对讲次，另一份 CS 170 讲义用于交叉检查独立集与顶点覆盖，无单独页面引文。

## 出处核对

| 页面陈述 | 来源 | 原文定位 | 核对结果 |
| --- | --- | --- | --- |
| 判定问题与 P | CTM14 | 第 2 页 | TIME 与 P 按输入长度及确定性最坏运行时间定义。 |
| NP 与证书 | CTB15 | 定义 15.1 与紧接的上界变体 | 比对带多项式长度界的二进制证书与确定性验证器。 |
| 多项式时间多对一归约 | CTM14 | 第 12 页 | 讲义使用计算时间受限的映射归约。目标在 P 时，源也在 P。 |
| NP 困难和 NP 完全 | CTB15 | NP completeness 小节、定理 15.6 | 分别检查全体 NP 问题可归约与目标属于 NP。 |
| 工作空间、L 和 PSPACE | CTM20、CTM17 | 各自第 2 页 | 前者给只读输入模型和 L。后者给出多项式空间并集。在多项式空间范围，若把输入拷到工作带，增加 O(n) 仍保持多项式空间。 |
| 3SAT 到独立集 | CTB14 | 定理 14.8、算法 14.9 | 逐位置建点、组内三角形和跨组冲突边皆一致，页面另写两向证明及编码成本。 |
| 原创主例的构造 | CTU | §10.1 | 原文证实构造规则。三个子句、赋值和边数是本页自编复核。 |
| 归约方向误区 | CTB14 | 第 14 章 Polynomial-time reductions | 核对调用目标判定器和证明目标困难各自要求的方向。 |
| NP 等于难解的误区 | CTB15 | 定义 15.1 后 P 与 NP 包含讨论 | P 判定器可忽略证书。未决状态另查 CTP。 |
| 指数算法即指数下界的误区 | CTU | PDF 第 1–2 页 | 分别核对已知算法上界、问题下界和条件性的 NP 完全性结论。 |
| 证书空间误区 | CTM17 | 第 3–4 页 | 根据空间包含论证重新推导逐次枚举证书。页面以峰值缓冲区解释空间复用。 |

3SAT 采用每子句三个文字位置且允许重复的约定。若输入非法，先检查语法并映射到固定 NO 实例。主证明分别核对从满足赋值选点以及从独立点恢复一致赋值，再以显式矩阵的输出位数核对运行时间。对合法公式取补时直接使用 SAT 与 UNSAT 的对偶。若把所有二进制串作为输入域，验证器可另行检查语法，对非法编码的约定采取同一补语言定义。

## 复核

在仓库根目录运行 `python docs/content-research/checks/complexity-theory.py`。脚本只使用标准库。它实际计算并逐项断言结果，打印了以下核对数据。

| 条目 | 复核方式与结果 |
| --- | --- |
| 主例 | 枚举全部 36 个无序点对，得 9 个顶点、9 条组内边、5 条跨组边、14 条边。独立点集 {(1,1),(2,2),(3,1)} 通过无边检查，(1,1,0,0) 代回全部子句为真。 |
| CT-E01 | 二进制格式化和位移验证 13 为 1101，占 4 位。4 位与 8 位最大值分别为 15 与 255。 |
| CT-E02 | 按三对候选点查边，{1,3,4} 通过，{1,3,5} 因 3–5 边拒绝。 |
| CT-E03 | 穷举可见赋值模拟 CNF 判定器，依次得到 YES、YES、NO、NO。4 次查询得到 (0,1,1)。 |
| CT-E04 | 保留重复的文字位置，计得 6 顶点、10 边、5 个两点独立集，验证所列点对及 (0,0)。 |
| CT-E05 | 逐点对建得 15 边，穷举各大小后最大独立集为 1。两个 x 取值均不能满足原式。 |
| CT-E06 | 原图全体点对取差得到六条补边，验证 {1,3,4} 是补图的三点团。还穷举核对扩展中 {2,5} 是大小为 2 的最小顶点覆盖。 |
| CT-E07 | 枚举 F 的全部赋值，共 4 组满足，零向量不满足。G 的 4 行全部为真。 |
| CT-E08 | 用同一 6 位缓冲枚举 64 次，逐次比对二进制顺序。比较预存位数 384 与单缓冲净证书位数 6，二者都只计证书数据。 |
| CT-E09 | 从 1 出发的轨迹为 1、3、4、1、3、4、1，从 5 为 5、6。结点与步数范围各可用 3 位表示。 |
| CT-E10 | 列出原创三变量矩阵的输出 1、1、0、1、0、0、1、1，递归计算两个量词前缀，第一式真、第二式假。 |
| CT-E11 | 枚举机器状态、两头位置、工作带内容的笛卡尔积，得 192 种完整配置。 |
| CT-E12 | 对 20 种子句形成的 400 个有序输入分别枚举赋值与独立集。两者统一得到 396 个 YES、4 个 NO。省去跨组冲突边会错误接受全部 4 个 NO，包括 CT-E05。 |

## 待解决

- 待核验条目为零。采用三套独立教学实现及官方问题状态页。
- 按节点简报，阶段为 L4，必要前置为算法设计和可计算性。复杂度计量沿用这两个概念，页面内给出布尔公式、工作空间及证书定义。通信、流式访问和密码模型只用于划定后续边界，未发现需单报的关系疑点。
- 草稿与拟采用摘要的结构和清单已预检。登记、页面集成和浏览器复查由批次合并环节完成。
