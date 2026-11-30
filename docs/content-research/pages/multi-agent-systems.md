# 多智能体系统

核验日期为 2026-12-01（JST）。

## 成熟实现

- Wooldridge 的作者目录连接通信、任务与结果共享、协调和机制。核对 §8.2、§8.6、§8.7、§9.2、§11.3、§11.5、§11.8、§14.3.2，对有文本依据的消息语义另核对第 7 章幻灯片的 Speech Acts、KQML/KIF dialogue (B)、FIPA、“Inform” and “Request”。[作者目录](https://www.cs.ox.ac.uk/people/michael.wooldridge/pubs/imas/Contents.html) · [第 7 章幻灯片](https://www.cs.ox.ac.uk/people/michael.wooldridge/pubs/imas/distrib/pdf-slides/lect07.pdf)
- Smith 的合同网以任务为单位分配不同职责，核对 §IV-A 和 Figures 1–3、§IV-A.3–5 的报价、处理和报告、§IV-B.1–2 的即时回应与定向合同。[Smith 原文](https://reidgsmith.com/The_Contract_Net_Protocol_Dec-1980.pdf)
- Olfati-Saber 和 Murray 的作者预印本用通信图表示邻居协调。核对 §3 式 (7)、(9)–(10) 及其步长说明、§6.1 的平衡与平均，§9 的 Simulation Results。页面用固定无向图与同步状态，收缩推导和示例是本页自编。[Caltech 作者预印本](https://www.cds.caltech.edu/~murray/preprints/om03-tac.pdf)

共同核心是先写本地可见的信息、交互和群体目标。Wooldridge 给消息动作和组织分类，Smith 给合同流与例外，Olfati-Saber 和 Murray 给可计算的局部规则与连通条件。页面将轮次、幂等性、任务成本与数值协商分别放进合成可依赖的测试。

## 待核验

- FIPA Contract Net 规格页经 HTTP 或 HTTPS 均返回 403。页面使用作者已读的合同网原文与课程幻灯片，未声称规格兼容。[FIPA 候选](https://www.fipa.org/specs/fipa00029/SC00029H.html)
- Wooldridge 第 8 章幻灯片可打开开头，具体段落进一步获取超时。相应阅读指引仅引用已亲查的作者目录。[第 8 章幻灯片候选](https://www.cs.ox.ac.uk/people/michael.wooldridge/pubs/imas/distrib/pdf-slides/lect08.pdf)
- 2007 年文章的作者页可打开摘要，链接到的预印本返回 404，页面使用另行已打开的 2003 年预印本。[2007 年作者页](https://www.cds.caltech.edu/~murray/papers/2007c_ofm07-ieeeproc.html) · [返回 404 的 PDF](https://www.cds.caltech.edu/~murray/preprints/ofm07-ieeeproc.pdf)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/multi-agent-systems.py` 用标准库 Fraction、事件和有限分配枚举，打印主例及 MAS-E01–E12 并核对。主例第二轮 (3/4,15/4,15/2)，极限 4；E01 选 C；E02 9、11；E03 10、4；E04 纯均衡 (1,1)；E05 结束 7；E06 仅一次提交；E07 第三轮 (11/2,13/2)；E08 (2,2,10,10)；E09 加权限值 3；E10 周期与 (2,2)；E11 20、10 条；E12 改进 1/5。
