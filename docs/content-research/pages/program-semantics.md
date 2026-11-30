# 程序语义（program-semantics）

- 阶段与范围。L5，程序语言与软件，前置为编程语言原理和数理逻辑。以确定性整数命令为例比较操作、指称和公理语义。
- 共同核心。Texas、Cambridge、Software Foundations 与 CMU 课程均使用语法、状态、顺序与守卫解释命令，进而讨论语义关系或正确性。操作规则和逻辑规则都要求说明具体的前提和结论。
- 主要差异。Bornholt 的讲义关注操作推导与观察。Pitts 写部分函数和循环最小不动点。Software Foundations 强调可机检的关系与部分正确性。CMU 的课程目录同时覆盖全正确性、等价和编译器应用。本文的小步使用 Cambridge 的 while 先展开成 if，赋值右侧在一个命令步内完成，因此具体转移数依赖所选粒度。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PS-T · CS 345H Lecture 4](https://www.cs.utexas.edu/~bornholt/courses/cs345h-24sp/lectures/4-operational/) | 2026-11-30 | IMP 语法和状态变量赋值，Small-step semantics for IMP、Big-step semantics for IMP |
| [PS-D · Pitts, Denotational Semantics](https://www.cl.cam.ac.uk/teaching/1112/DenotSem/dens-notes-bw.pdf) | 2026-11-30 | §1.1 Slide 2、Slide 9；§1.2 Slides 10–12 的部分函数组合、while 展开、迭代链及固定点 |
| [PS-S · Software Foundations, Smallstep](https://softwarefoundations.cis.upenn.edu/plf-current/Smallstep.html) | 2026-11-30 | 引言的 stuck 与 nontermination，Equivalence of Big-Step and Small-Step 的玩具语言比较，Small-Step Imp |
| [PS-H · Software Foundations, Hoare](https://softwarefoundations.cis.upenn.edu/plf-current/Hoare.html) | 2026-11-30 | Hoare Triples、Assignment、Sequencing、While Loops 与 hoare_while、部分及全正确性的范围说明 |
| [PS-I · Software Foundations, Hoare2](https://softwarefoundations.cis.upenn.edu/plf-current/Hoare2.html) | 2026-11-30 | 装饰程序的作用和 Finding Loop Invariants |
| [PS-C · Carnegie Mellon, Programming Language Semantics](https://csd.cs.cmu.edu/course/15314/s24) | 2026-11-30 | Description 的语义类型、程序等价和编译正确性，课程范围第 1–3 项 |

## 待核验

- 无，六项链接均打开到原文。PS-C 的应用范围依据课程目录，完整定义依据对应正文。

## 复核

从仓库根目录运行 `python docs/content-research/checks/program-semantics.py`。脚本独立实现大步规则与选定粒度的小步规则，用整数状态重算全部轨迹。另执行有限次循环指称展开，检查赋值替换与终态规范。发散结论依据题解中的归纳，燃料界仅用于测试前缀。

| 项目 | 结果 |
| --- | --- |
| 主例 | 停在 (0,21)，每个循环头满足 y+x(x+1)=21 |
| PS-E01–E04 | 顺序结果 (5,6)，同步结果 (5,3)；小步例三步到 (1,3)；大步例 (0,11)；发散例第八步回到 x=5 的循环头 |
| PS-E05–E08 | 分支得到 (3,5)、(3,1)；首个有定义的 W₃ 得 (−1,4)；倒推条件 x−y≥1；平方循环终态 (4,16) |
| PS-E09–E12 | −2 的运行两步更新到 0，正初值保持正；两解释器终态 (0,12) 且小步十四次；两个改写的首次写值 6、9；skip 顺序三者共享终态 (3,5) |

## 图谱关系

必要前置为编程语言原理、数理逻辑，直接后续为静态程序分析、形式化验证。本轮未发现须报告的疑似错误。
