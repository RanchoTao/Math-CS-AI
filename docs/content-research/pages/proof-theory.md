# 证明论

核验日期为 2026-12-01（JST）。

## 成熟实现

- Pfenning 与 Platzer 的讲义从自然演绎通向构造性的单结论相继式。核对 Lecture 9 §2 的 Conjunction、Implication、Completing verifications 和 §3 的结构规则观察。[Constructive Logic](https://lfcps.org/course/constlog24/09-seqcalc.pdf)
- Downen 与 Ariola 用经典 LK 讲解双侧规则。核对 §3.2 Theorem 1、恒等切、蕴涵主切图、交换收缩和弱化相关的归约。[经典相继式教程](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4C5D37F74D95ED7CCFC0BB3E37F342A5/S0956796818000023a.pdf/tutorial_on_computational_classical_logic_and_the_sequent_calculus.pdf)
- Rathjen 与 Sieg 将正规化、切消去和序数分析串联。核对 §2.1 Theorem 2.1 与 Corollary 2.2，§2.2 Theorem 2.3 和 Corollaries 2.4–2.5，§3.1 Theorem 3.3、Definition 3.4 与 §3.2 开头。[Proof Theory](https://plato.stanford.edu/archives/spr2026/entries/proof-theory/)

三套来源共同强调规则的局部形状和对推导的结构分析。讲义采用持久的假设上下文，经典教程显式处理交换与切，综述另考查算术归约所需的超限良基性。主推导用经典主切改写在单结论、可交换上下文的限制下手算。第 2 章的共享上下文与第 4 章的分配写法分别定义。

待核验候选是 Open Logic Project 的独立切消去 PDF，尝试的直链未能打开，未用作引证。其余列入页面的来源均核验。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/proof-theory.py` 使用 Python 标准库。主例保留 P⇒P 且切次数和最大复杂度依次为 (1,1)、(2,0)、(0,无)；PT-E01 规则数 2、0；PT-E02 两叶一次引入；PT-E03 四节点；PT-E04 枚举唯一反赋值；PT-E05 交换并收缩到 Q,P；PT-E06 删两节点；PT-E07 得 4、2、1；PT-E08 保留相同末相继式；PT-E09 验证例树子公式；PT-E10 恒等叶非空；PT-E11 比较 Cantor 系数且后继常数为 9；PT-E12 重置路径逐次下降。全树的归纳结论与良基终止性由页面中的证明给出。
