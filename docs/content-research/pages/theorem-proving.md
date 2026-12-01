# 定理证明与证明助手

核验日期为 2026-12-01（JST）。

## 成熟实现

- Lean 教材从类型检查解释命题与证明，再以子目标教授策略、重写和化简；后续用递归定义关联归纳，并记录传递公理。核对 §3.1、§3.2、§5.1、§5.6、§5.7、§8.3 及 Axioms and Computation 中 Quot.sound 段的 `#print axioms`。[命题与证明](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/) [策略](https://lean-lang.org/theorem_proving_in_lean4/Tactics/) [归纳和递归](https://lean-lang.org/theorem_proving_in_lean4/Induction-and-Recursion/) [公理与计算](https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/)
- Software Foundations 的 Rocq 教材通过 Proof by Induction 一章把递归程序的计算步骤变成归纳证明。核对 Proof by Induction 段中自反、基例、归纳假设及显式脚本的处理。[Logical Foundations](https://softwarefoundations.cis.upenn.edu/lf-current/Induction.html)
- Nipkow 与 Klein 的 Isabelle/HOL 教材解释归纳前泛化，并区分外部搜索和本地重建。核对 §2.4 关于变化参数的归纳提示、§4.3 Proof Automation 和 §4.3.1 的 Sledgehammer 与 metis。[Concrete Semantics](https://isabelle.in.tum.de/~nipkow/Concrete-Semantics/concrete-semantics.pdf)

三套实现都要求写明声明、分解证明并由系统核查。Lean 把命题和证明表达成类型和项，Rocq 教材突出从递归语义组织归纳，Isabelle/HOL 添加对外部搜索和本地重建的对照。习题代码采用 Lean 核心，所有练习及算例为本站自编。

待核验候选为 Isabelle2025-2 独立教程，发布站点的重定向无法访问。Isabelle2021-1 教程成功打开目录和导言，随后正文定位超时；页面采用已打开正文的 Isabelle/HOL 作者教材中的精确位置。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/theorem-proving.py` 直接复算主例及 TP-E01–E09、E11–E12 的样例。主例和 TP-E05 都得 11，TP-E06 得 3，TP-E07 的反例为 3≠2，TP-E08 得 5，TP-E09 得 3，TP-E11 在 5 处失败。

使用官方 Windows 归档中的 Lean 4.8.0 运行 `python docs/content-research/checks/theorem-proving.py --lean-exe <Lean 可执行文件>`，记录显示主推导、主例及全部可编译练习通过。TP-E06 与 E09 的化简证据依赖 propext，TP-E10 的 chooseOne 依赖 Classical.choice、idNat 无公理依赖。未引入 sorryAx。另对 TP-E12 实际编译错误方向的候选，确认返回类型不匹配。当前线上 Lean 指南假定较新工具链，本页样例由独立的 4.8.0 版本编译验证。
