# 类型系统｜type-systems

## 来源

以下一手原文与课程材料于 2026-11-30（JST）实际打开定位。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Software Foundations · Programming Language Foundations | [TS-T Stlc](https://softwarefoundations.cis.upenn.edu/plf-current/Stlc.html)、[TS-P StlcProp](https://softwarefoundations.cis.upenn.edu/plf-current/StlcProp.html)、[TS-S Sub](https://softwarefoundations.cis.upenn.edu/plf-current/Sub.html)、[RecordSub 对照](https://softwarefoundations.cis.upenn.edu/plf-current/RecordSub.html)。用推导规则定义类型与小步，随后工作于闭替换、规范形和子类型。 |
| Cornell CS 4110，Fall 2025 | [课程讲次](https://www.cs.cornell.edu/courses/cs4110/2025fa/schedule.html)、[Lecture #25: Type Systems](https://www.cs.cornell.edu/courses/cs4110/2025fa/lectures/lecture25.pdf)、[TS-R Lecture #26: Advanced Types](https://www.cs.cornell.edu/courses/cs4110/2025fa/lectures/lecture26.pdf)、[TS-F Lecture #28: Polymorphism](https://www.cs.cornell.edu/courses/cs4110/2025fa/lectures/lecture28.pdf)。以语法、类型和求值为主线，再用存储类型和显式全称扩展。 |
| Cornell CS 3110 教材 | [TS-H §10.6 Type Inference](https://cs3110.github.io/textbook/chapters/interp/inference.html)。从递归生成约束、统一到 let 泛化及独立实例化。 |
| Neel Krishnaswami，University of Cambridge | [Types 课程材料 2022–23](https://www.cl.cam.ac.uk/teaching/2223/Types/materials.html)、[TS-D Lecture 12 handout](https://www.cl.cam.ac.uk/teaching/2223/Types/lec-12-handout.pdf)。把静态判断和求值扩展到依赖函数、定义相等与向量长度。 |
| Frank Pfenning，CMU | [15-312 Lecture 6: Type Safety](https://www.cs.cmu.edu/~fp/courses/15312-f04/lectures/06-safety.html)。对照大步与小步的保证，说明单步保持及进展的课程编排。 |
| Lean 项目教材 | [Theorem Proving in Lean 4，第 2 章](https://lean-lang.org/theorem_proving_in_lean4/Dependent-Type-Theory/)，核对 §2.8 的 Vector 和 dependent arrow，将其作为依赖例的交叉参照。 |
| Glasgow Haskell Compiler | [TS-L GHC 9.12.2 User’s Guide §6.4.21](https://downloads.haskell.org/~ghc/9.12.2/docs/users_guide/exts/linear_types.html)。核对线性箭头对结果与参数消费的条件，说明多重性与分支的意义。 |

Software Foundations、Cornell 和 Cambridge 都把类型写成可推导判断，并明确语义与静态约束如何配合。Software Foundations 侧重从替换到闭项安全的完整证明，Cornell 进一步区分存储类型、多态显式标注和推断，Cambridge 由规则进入依赖返回类型和可计算等式。GHC 文档补上线性约束的具体语义。本页先完整走一遍闭项保持，再对照多态、子类型、依赖和线性四种扩展的不同用途。

## 出处核对

- [TS-T] Operational Semantics 的 Values、Substitution、Reduction 核对值、按值调用、闭替换和条件推进。Typing 下 Contexts、Typing Relation 核对变量、抽象、应用、布尔及条件规则。主例和 TS-E01–E05 均为本页构造。
- [TS-P] Canonical Forms、Progress、The Weakening Lemma、The Substitution Lemma、Main Theorem 的 preservation 与 Type Soundness 核对证明。正文对闭值替换先作结构归纳，再归纳实际求值规则，另陈述进展使用的规范形。正文不要求学习者先使用 Rocq。
- [TS-F] Lecture #28 §1.1–1.3 核对 Λ、类型应用、Δ/Γ 的区别和 ∀。TS-E06 用二元第二投影代入两种类型，本页独立构造。 [TS-H] §10.6.5 的 generalize、instantiate 及两次独立约束核对纯 let，TS-E07 用函数应用组合。
- [TS-S] Subsumption 与 The Subtype Relation 下 Arrows、Records 核对记录宽度、入参逆变和结果协变。[TS-R] §1.3 References 核对同一位置的读写判断及存储类型。题中 code / active 的只读与可写对照为本页构造。
- [TS-D] Lecture 12 的 Function Types、What Is Judgmental Equality For?、Example of Judgemental Equality 核对 Π 类型的代入规则及 Vec 串接索引。Lean 教材 §2.8 交叉核对类型受值参数影响。向量元素、长度组合和取首项练习为本页构造。
- [TS-L] §6.4.21 开头核对仅在结果消费一次的前提下约束参数一次，以及每个分支条件。TS-E11 采用显式数路径的玩具子集，完整 GHC 语义仍从手册获得。

## 复核

运行 `python -X utf8 docs/content-research/checks/type-systems.py`。脚本实现简单类型检查、闭值替换与按值求值，并用只取闭类型实参的小型类型抽象扩展核对两个多态例。记录子类型、长度计算和线性消费使用有限模型。枚举不借助外部编译器或软件包，结果的证明范围以正文规则为准。

| 项目 | 实跑结果 |
| --- | --- |
| 主例 | 按值轨迹含 4 步、5 个状态，逐个检查为 Bool，结果 true。 |
| TS-E01 | F 类型为 Bool→((Bool→Bool)→Bool)，输入 false 和 N 后得 false。 |
| TS-E02 | 初始不可定型，单步到已定型闭函数，类型 Bool→Bool。 |
| TS-E03 | 遮蔽回归的第一步保留内层 x，三步到 true。 |
| TS-E04 | x 在指定上下文为 Bool，非值且无小步。闭合的匹配应用确有 β 步。 |
| TS-E05 | 三份输入的结果为 Bool、拒绝、拒绝；最后两处分别是实参形状不符和 y 不在上下文。 |
| TS-E06 | 方案 ∀A.∀B.A→B→B，实例化后整式为 Bool，结果 true。 |
| TS-E07 | 方案 ∀a b.(a→b)→a→b，分别展开两种实例，结果 false 与 8，类型 Bool 与 Int。 |
| TS-E08 | D<:S 成立，反之失败；(S→D)<:(D→S) 成立，反向失败。 |
| TS-E09 | 旧对象有读侧承诺的字段，两字段记录位置写入单字段值后丢失 active；引用子类型规则拒绝提升。 |
| TS-E10 | 长度 2、3 归约到 5，得到 [7,9,4,6,2]，首项 7，非空索引前驱 4。 |
| TS-E11 | 五个样例的路径次数 [1]、[0]、[2]、[1,1]、[1,0]，第一及第四通过。 |
| TS-E12 | 大小 1–5 的总数依次 3、6、21、105、534，共 669。拒绝 481，值 153，有一步且保持 35，检查失败 0。 |

## 待解决

- 正式引文无待核验项。GHC [滚动构建手册地址](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/exts/linear_types.html) 在正文定位重试时超时，采用已完整打开具体段落的 9.12.2 版本。Lean 的 [旧 URL 形式](https://lean-lang.org/theorem_proving_in_lean4/dependent_type_theory.html) 已重定向到上面列明的章节。
- 未发现图谱疑点。编程语言原理提供语法、词法作用域与求值，数理逻辑提供推理规则和归纳。形式化验证作为直接后续，使用本页类型规则与语义相容的证明方法，再表达其它行为属性。
