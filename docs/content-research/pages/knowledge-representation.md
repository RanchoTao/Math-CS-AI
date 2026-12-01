# 知识表示与推理审核记录

## 来源

- [KR1] Berkeley CS 188 §10.6 Forward Chaining。2026-11-30（JST）实开，核对已满足全部前提才加入结论及 §10.6.1 的 agenda 示例。[前向链](https://inst.eecs.berkeley.edu/~cs188/textbook/logic/forward.html)
- [KR2] Poole、Mackworth《Artificial Intelligence: Foundations of Computational Agents》3e §5.3。2026-11-30（JST）实开，核对定子句的形状、§5.3.1 Semantics 的模型和逻辑后果、§5.3.2 的推理规则、Figure 5.3、其后 least fixed point 段，以及 Top-Down Proof Procedure。[定子句与推理](https://artint.info/3e/html/ArtInt3e.Ch5.S3.html)
- [KR3] W3C RDF 1.1 Primer。2026-11-30（JST）实开，核对 §3.1–3.4 的三元组、IRI、字面值和空白节点，核对 §4 的 RDF/RDFS 词汇、定义域和值域。[RDF 讲解](https://www.w3.org/TR/rdf11-primer/)
- [KR4] W3C SPARQL 1.1 Query Language。2026-11-30（JST）实开，核对 §2.1 SELECT、§5.1 模式、§15.3.1 去重、§18.3.1 匹配规则，以及 §19.8 Grammar 开头对 a 简写的词法说明。[SPARQL 规范](https://www.w3.org/TR/sparql11-query/)
- [KR5] W3C OWL 2 Primer 第二版。2026-11-30（JST）实开，核对 §2 末尾有关开放世界的段落、§3 类与个体、§4.2 子类、§4.3 互斥、§4.6 定义域和值域、§4.7 同一和差异、§6.1 的功能性对象属性。[OWL 讲解](https://www.w3.org/TR/owl-primer/)
- [KR6] Oxford Semantic Technologies。2026-11-30（JST）实开官方课程页，核对 Objectives 与 Contents 分列的 RDF(S)、OWL、SPARQL，及课堂建模与查询实习。[Oxford 课程内容](https://www.cs.ox.ac.uk/professionalprogramme/subjects/STC.html)
- [KR7] Poole、Mackworth 3e §16.2 Classes and Properties。2026-11-30（JST）实开，核对 §16.2.1 的类型继承、子类关系和三元组写法。另打开同书第 16 章索引、§16.3，核对本体与共享词汇的定位。[类与属性](https://artint.info/3e/html/ArtInt3e.Ch16.S2.html) [第 16 章目录](https://artint.info/3e/html/ArtInt3e.Ch16.html) [本体与知识共享](https://artint.info/3e/html/ArtInt3e.Ch16.S3.html)

Berkeley、Poole 与 Mackworth、Oxford 为三套独立教学实现。Berkeley 以规则何时触发来组织推理过程，作者教材在模型和证明之间建立联系，再解释类层级的关系规则，Oxford 从 RDF(S)、OWL、SPARQL 的建模查询实践切入。共有的学习任务是把事实和词汇写成可计算的表示，再说明查询依赖的推理假设。具体语言语义采用 W3C 的相应版本。

## 出处核对

- 事实、规则和模型对应 [KR1] §10.6 和 [KR2] §5.3.1–5.3.2。教材从已有事实选择可用规则，正文改以各同步轮次计数，并给出有限名代入的最小闭包证明。后向推理把前提当作待查子目标。
- 三元组和图模式分别对应 [KR3] §3.1–3.4 与 [KR4] §5.1、§18.3.1。相同变量在多个模板中必须同值，结果以 `SELECT DISTINCT` 对应集合输出。查询使用原始图或预先物化的明确图。
- 类与类型继承对应 [KR5] §3、§4.2 和 [KR7] §16.2.1。用 [KR5] §4.3、§4.6 对照验证互斥与类型蕴含。具有相交可能性的两类可以同时包含同一个体，增加互斥公理才使这组断言冲突。
- 开放世界对应 [KR5] §2 末尾。对特定日期的完整名单所作否定是业务约定，见 KR-E10。功能性和身份判据分别对应 [KR5] §6.1 和 §4.7。不同 RDF 标签和现实对象是否相同需要分开。
- 展馆主例、十二道题、消融实验及项目均由本项目编写。课件不作本项目题目的来源。

## 复核

运行 `python -X utf8 docs/content-research/checks/knowledge-representation.py`。标准库完成规则代入、闭包、基本图模式连接，以及有限模型枚举。另在临时环境运行 RDFLib 7.1.4，实际执行主例、KR-E07、KR-E08、KR-E11 的 SPARQL 1.1 查询，行集和下列结果一致。标准库脚本可独立运行，其查询部分实现题目所用基本模式，有限模型部分只核对题目约束。

- 推导与例题。枚举 512 组由三项具体事实和六种规则构成的知识库。最小闭包都属于模型集，也等于模型交集。展馆例逐轮新增 2、1、1 条，共九条。原图查询为空，闭包得到 `(clock,north)`。
- KR-E01。三个宾语中只有“塔钟”是字面值。匹配摆放与展厅类型得到 `(clock,north)`。
- KR-E02。代入规则后仅 `(clock,displayAt,north)` 新增。
- KR-E03。模型枚举为 `{d,e}` 和 `{d,e,v}`，e 必真，v 可真可假。
- KR-E04。空种子无新增。用 b 时新增集合依序为 `{c}`、`{a,d}`，最终四项。
- KR-E05。逐轮新增 4、4、4 项，以独立可达性遍历核对十二对结果，d 无任何出发对。
- KR-E06。复算五条原始登记和递推的三步，逐一移除任一登记后目标都推不出。
- KR-E07。共享变量结果为 `(clock,north)` 和 `(compass,north)`。独立变量保留三项摆放与两处展厅的六个组合，外部查询引擎复核同样行数。
- KR-E08。三份图中的 Exhibit 结果数量为 0、0、1，首个 visibleIn 答案出现在第三轮。
- KR-E09。定义域和值域各产生一条类型事实。允许类型重叠时找到一份满足题目中相关原子的布尔赋值，加互斥后零份。
- KR-E10。未知导览在开放情景有真、假两种选择，完整名单缺项得假。
- KR-E11。完整起始图七条，增量 3、2、1，闭包十三条，返回 clock 与 press。删掉子类边时起始六条，增量 1，闭包七条，查询空。
- KR-E12。枚举两个名字同指或不同指，不加属性条件时均成立。追加功能性条件只余同指，加不同公理后无方案。

## 待解决

- 页面 7 条出处均已实开，待维护者抽查。同日另打开 Oxford 托管的《An Introduction to Description Logic》资源页查看练习定位。完整描述逻辑的证明不纳入该页。[Oxford 教材资源](https://www.cs.ox.ac.uk/Ian.Horrocks/dlbook/resources.html)
- 图谱未见须报告的关系疑点。只使用经典人工智能的状态与规则直觉，并在正文解释所需逻辑术语。数理逻辑属于推荐关联，自动规划和神经符号 AI 属于直接后续。
