# 静态程序分析（static-analysis）

- 阶段与范围。L5，程序语言与软件。基于控制流和明确的程序状态，用有限数据流、保守区间和合成防御标签说明分析。
- 共同核心。Aarhus、Cornell、MIT、CMU 资料都先确定程序图和事实，再建立局部规则与跨块传播。Cousot 与 Cousot 的作者摘要说明如何从语义域得到不动点或保守近似。
- 主要差异。Cornell 强调工作列表，MIT 并列多种分析，CMU 展示规则形式，Aarhus 深入区间、路径和健全性。Semgrep 文档引入来源、传播、净化和使用点。页内仅用自拟的过程内代码、合成展示规则和整数模型。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [SA-A · Møller 与 Schwartzbach, Static Program Analysis](https://cs.au.dk/~amoeller/spa/spa.pdf) | 2026-11-30 | 2026-10-15 版，§2.5，§5.2、§5.7、§5.9，§6.1–6.2，§7.2，§12.2–12.3。网页打开封面，直接读取同源 PDF 的正文核对细节 |
| [SA-C · Cornell CS 6120 Lesson 4](https://www.cs.cornell.edu/courses/cs6120/2020fa/lesson/4/) | 2026-11-30 | 到达定义实例、逐块方程、前向 worklist 及 Theory interlude |
| [SA-M · MIT 6.035 Lecture 10](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/be85c47286095ba746869450318469a7_MIT6_035S10_lec10.pdf) | 2026-11-30 | Liveness Analysis，Similar to Other Dataflow Algorithms，三种分析对照表 |
| [SA-H · CMU 15-411 Lecture 15](https://www.cs.cmu.edu/~janh/courses/411/24/lectures/15-dataflow.pdf) | 2026-11-30 | §2 的规则 K₁、K₂，开头和总结的前向与后向对照 |
| [SA-P · Cousot 与 Cousot, POPL 1977 作者摘要](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml) | 2026-11-30 | Abstract 对局部保序函数及第 6、8、9 节主题的描述 |
| [SA-S · Semgrep Taint analysis overview](https://docs.semgrep.dev/writing-rules/data-flow/taint-mode/overview) | 2026-11-30 | 概述、Sources、Sanitizers、Sinks、Propagators 及按副作用净化 |
| [Aarhus 课程说明](https://tildeweb.au.dk/au14454/spa/) | 2026-11-30 | 校验主题目录和教材关联 |
| [Schwartzbach, Lecture Notes on Static Analysis](https://www.itu.dk/people/brabrand/UFPE/Data-Flow-Analysis/static.pdf) | 2026-11-30 | Widening and Narrowing 的区间、无限高度和收窄过程 |
| [Cousot 与 Cousot, 纽约大学作者摘要镜像](https://cs.nyu.edu/~pcousot/COUSOTpapers/POPL77.shtml) | 2026-11-30 | 核对摘要与作者页一致 |

## 待核验

- POPL 1977 扫描原稿打开后未获得可读正文。只引用已核对的作者摘要，精确定义用 Aarhus 教材。 [扫描原稿](https://www.di.ens.fr/~cousot/publications.www/CousotCousot-POPL-77-ACM-p238--252-1977.pdf)
- Aarhus 的备用镜像仅读取了封面和部分目录，定位以已直接读到的同源正文为准。 [备用镜像](https://tildeweb.au.dk/au14454/spa/spa.pdf)

## 复核

运行 `python docs/content-research/checks/static-analysis.py`。脚本在小图上运行工作列表和反向迭代，复算 GEN、KILL 和条件区间，对加宽结果重跑一步，按明确的合成类别核对警报，并穷举小输入的精确关系。主例与 12 题均有输出。

| 项目 | 结果 |
| --- | --- |
| 主例 | 循环头与退出入口有两条定义，体出口只有循环赋值 |
| SA-E01–E04 | 有五条边；块转移保留 z₀；汇合含三条到达定义；活跃入口集合逐块复核 |
| SA-E05–E08 | 必然初始化仅 a；不可达 d₃ 未传播；真实 z=4；区间包 [−1,13] 含空隙 6 |
| SA-E09–E12 | 加宽后用归纳验证收窄至 [0,10]；仅未经解除的合成展示使用点告警；输出 10/20 区分控制输入；独立区间 [−3,5] 丢失真实 z=1 |

## 图谱关系

必要前置为编译原理与程序语义，暂无直接后续。同群应用只作阅读路线。本轮未发现须报告的疑似错误。
