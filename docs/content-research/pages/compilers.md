# 编译原理审核记录

## 来源

本轮核验日 2026-11-30（东京时间）。比较独立的 Stanford CS143、MIT 6.035 和 LLVM 作者的 Kaleidoscope 教程。三者都先分析字符和文法，构建方便生成代码的表示，再区分语义检查、生成与优化。Stanford 以经典词法、语法和三地址码组织，MIT 将阶段落实到课程项目，LLVM 按可运行的小语言从 AST 递归生成 IR。正文采用自编的严格整数片段与栈目标，局部优化及控制流只做入门。

- [CP-S] Stanford CS143，核对课表中的 Lexical Analysis、Semantic Analysis & Type Checking I、Code Generation、Intermediate Code & Local Optimization。2026-11-30。[课程原页](https://web.stanford.edu/class/cs143/)
- [CP-X] Stanford Lexical Analysis，核对 What’s a Token?、Tokens 与 token-lexeme pairs。2026-11-30。[讲义](https://web.stanford.edu/class/cs143/lectures/lecture03.pdf)
- [CP-T] Stanford Intermediate Code & Local Optimization，核对 Definition: Three-Address Intermediate Code、Definition: Basic Blocks、Constant Folding 和 Unreachable Code 的幻灯片。2026-11-30。[讲义](https://web.stanford.edu/class/cs143/lectures/lecture14.pdf)
- [CP-M] MIT 6.035，核对官方课程及 Lecture Notes 的第 3–4 讲语法、第 6 讲语义、第 7–8 讲生成及第 9 讲分析和优化。2026-11-30。[讲义目录](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/pages/lecture-notes/) · [课程原页](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/) · [第 7 讲材料页](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/resources/mit6_035s10_lec07/)
- [CP-A] LLVM Chapter 2，核对 §2.2 AST、§2.4 Basic Expression Parsing、§2.5 Binary Expression Parsing。2026-11-30。[教程](https://llvm.org/docs/tutorial/MyFirstLanguageFrontend/LangImpl02.html)
- [CP-I] LLVM Chapter 3，核对 §3.3 Expression Code Generation 的数字、变量和 BinaryExprAST::codegen，与指令操作数类型约束。2026-11-30。[教程](https://llvm.org/docs/tutorial/MyFirstLanguageFrontend/LangImpl03.html)
- [CP-F] LLVM Chapter 4，核对 §4.2 Trivial Constant Folding 中的常量结果代替指令示例。2026-11-30。[教程](https://llvm.org/docs/tutorial/MyFirstLanguageFrontend/LangImpl04.html)
- LLVM 官网总目录用于定位作者三章，已打开。2026-11-30。[作者目录](https://llvm.org/docs/tutorial/)

## 出处核对

- 「词法记号」对应 [CP-X] Tokens 及 lexer 返回 token-lexeme 的幻灯片。位置是本页扫描器的诊断约定。
- 「抽象语法树」及词法决定分组误区对应 [CP-A] §2.2、§2.4–2.5。读括号后递归返回子树保留组合，用优先级改变二元分组。
- 「中间表示」对应 [CP-T] Definition: Three-Address Intermediate Code；「常量折叠」对应 [CP-F] §4.2。
- 主推导和主例的递归生成对应 [CP-I] §3.3。教材生成 LLVM IR；本页选择栈机器并证明栈前缀性质，例题数值自编。
- 目标约束和代码覆盖误区对应 [CP-I] §3.3 的类型要求和逐结点组织。常量折叠边界对应 [CP-T] Constant Folding 对风险的说明，副作用算例自编。

## 复核

运行 `python docs/content-research/checks/compilers.py`。脚本实现扫描、优先级解析、独立 AST 求值、常量折叠及栈机，用标准库逐题复算。

- 主例生成 7 条指令，每步栈均匹配。终值为 24，最大深度 3。
- CP-E01 共 9 个记号，非法字符在零起始偏移 1 报错。CP-E02 正确左结合为 1，误用右结合为 7。
- CP-E03 布尔右操作数拒绝，同形整数操作通过。CP-E04 三地址临时值 6、18、15。
- CP-E05 四条边，两个实际路径分别输出 3、4。CP-E06 常量折叠使二元结点 4→2，x=7 的两版都得 20。
- CP-E07 结果值都为 0，副作用计数为 1、0。CP-E08 正常是 6，仅最后一个减法反序时是 −6。
- CP-E09 第二条指令下溢，另一程序最终深度 2。CP-E10 保留旧前缀 [99]，结果尾项为 6 与 −8。
- CP-E11 从入口可达 ready，删除 spare 不改返回 4。CP-E12 枚举 25 组，正常实现全部符合 AST 求值，反序有 20 个差异。
- 项目样例对 5 个表达式和 25 个赋值运行 125 组对照，包含折叠前后与非空初始栈，未知名称触发错误。

## 待核验

- 正文无待核验项。Cornell CS4120 的候选索引一处仅是入口短页，另一处标题仍含 COURSE_YEAR 占位，没有用于正文定位。[候选一](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes.html) · [候选二](https://www.cs.cornell.edu/courses/cs4120/2023sp/notes/)

## 图谱与边界

- L3，必要前置为数据结构、自动机与形式语言、计算机组成原理。例子只用树、语法规则和小指令状态。
- 静态分析、AI 编译器与目标硬件扩展留给后续。无疑似图谱关系错误。
