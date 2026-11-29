# 数理逻辑｜mathematical-logic

## 来源

下列原文均于 2026-11-30（JST）打开。Mileti 教材、Maryland MATH 445、Doets 教材和 Freund 讲义为独立实现。Open Logic Project 另作不完全性条件的交叉验证。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Joseph R. Mileti | [LGM 作者公开教材 A Mathematical Introduction to Mathematical Logic](https://mileti.math.grinnell.edu/MathematicalLogic.pdf)。用递归语法、结构解释和满足建立可证性及元定理，再进入广义模型论。 |
| David W. Kueker，University of Maryland | [MATH 445 2010 大纲](https://math.umd.edu/~dkueker/445F10.html)、[2009 大纲](https://math.umd.edu/~dkueker/445F09.html)、[LGU 第 2 章 First Order Logic](https://math.umd.edu/~dkueker/Logic2r.pdf)、[LGC 第 3 章 The Completeness Theorem](https://math.umd.edu/~dkueker/Logic3r.pdf)、[第 5 章 The Incompleteness Theorem](https://math.umd.edu/~dkueker/Logic5r.pdf)。课程把两个哥德尔结论分别讲授，安排可靠性、见证扩张和紧致性作衔接。 |
| Kees Doets，CSLI Publications | [LGD 出版机构公开教材 Basic Model Theory](https://web.stanford.edu/group/cslipublications/cslipublications/Online/doets-basic-model-theory.pdf)。从满足关系切入，以同构到等价的证明和有限反向命题说明一阶句子能看见的结构。 |
| Anton Freund | [LGF 作者讲义 An Introduction to Mathematical Logic](https://arxiv.org/pdf/2310.09921)。前半建立形式逻辑与一阶算术，§3.3 分开写第一与第二不完全性的假设。 |
| Open Logic Project | [构建目录](https://builds.openlogicproject.org/)与 [LGO Theorem tcp.1](https://builds.openlogicproject.org/content/incompleteness/theories-computability/first-incompleteness.pdf)。用 Robinson 算术 Q 的扩张比较一致性、否定完备性和可公理化。 |
| 补充核对 | [Liat Kessler 一阶结构讲义](https://pi.math.cornell.edu/~kessler/Logic/lec1014.pdf)的 Lemma 1.1 也给出同构保持一阶句子。该链接用于交叉核对，正文以 Doets 的精确定位为主。 |

这些入口共享一阶语法与结构语义、句子真值和模型的主线。Mileti、Kueker 与 Freund 接着建立证明演算的可靠性和完备性；Doets 将同构与一阶等价用于模型的比较。Kueker、Freund 与 Open Logic 对照算术不完全性的版本及适用前提。本页用一个可手推的有限结构连接语法、满足和模型，再演练量词规则、有限前提与理论的两侧不可证。

## 出处核对

- [LGM] §4.1 Definition 4.1.2 给签名，§4.2 Definitions 4.2.1、4.2.3–4.2.5 分别给结构、项求值、替换赋值和满足，§5.1 给语义蕴含分类。[LGU] 第 2 章 §4 Definitions 4.1、4.4–4.5 进一步核对项、自由变量与句子。
- 避免捕获依 [LGM] §4.6 Theorem 4.6.7 的有效替换条件及 [LGU] 第 2 章 §8 的 Substitution 说明。LG-E02 使用主例的二元关系和含函数的代入项，逐赋值说明错误替换改变了真值。
- [LGD] §2.1 Definition 2.1、Lemma 2.4 给同构与满足迁移。Proposition 2.5 和 Exercise 10 结合精确基数与区分双射证明有限情形。本页固定有限签名，以完整常元、函数、正负关系表的单个合取直接刻画同构类。三室实例、双射与多一条通道的反模型均在正文具体展开。
- [LGM] §6.1 的 Existential Rules 与 Universal Rules 给量词规则约束，Definition 6.1.4、Proposition 6.1.18 给出有限证明的前提来源。[LGU] 第 2 章 Theorems 9.2、10.2 核对可靠性和自由变量泛化条件。LG-E04 采用带新参数的一阶自然演绎，与 [LGM] 的新变量规则条件对应。
- 完备性及模型存在核对 [LGM] Theorem 6.2.19 与 [LGC] Theorems 1.1–1.2。[LGC] 第 3 章 Theorem 4.1 明列一阶紧致性和有限后承，Theorem 4.2 附近定义「至少 n 个元素」句。LG-E08 从证明有限性导出前提缩减，LG-E09 用所有阈值推得有限论域类无法用一阶理论刻画。
- [LGO] Theorem tcp.1、[LGF] Theorem 3.3.9 核对第一不完全性的适用条件及双侧不可证。[LGF] §2.3 一阶完备性用来说明两种理论扩张都有模型，Corollary 3.3.11 给出附加可证性条件下的第二不完全性。[LGU] 与 [LGC] 负责逻辑规则，[LGF] 第 3 章负责算术中的形式可证性。

## 复核

执行 python -X utf8 docs/content-research/checks/mathematical-logic.py。脚本按语法树解释项与公式，穷举小域、赋值和双射，并检查逐题格式。有限结构的一般刻画、任意证明的有限性、紧致性及算术不完全性由正文证明或引用定理支撑。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导与实例 | 三元素关系表共有 9 项，2 真、7 假。B 的唯一槽位见证是 (6,9,4)，A 与 B 都满足特征句。B′ 增加 (4,6) 后违例，直接双射检查同判。 |
| LG-E01 | 依次为无变量项 r、自由 x 的公式、非法表达式、自由 y 的公式、闭句。 |
| LG-E02 | 避免捕获的公式保留自由 y，在 y=t 时为真；直接替换变成闭句，候选 y=s 使其失败。 |
| LG-E03 | A 的唯一 x 是 s，见证 t；B 的唯一 x 是 9，见证 4。 |
| LG-E04 | 二元素域中穷举 64 种三个一元关系的解释，有 11 个满足前提，均满足结论。一般自然演绎在解析中逐条证明。 |
| LG-E05 | 在二元素反模型，P(0) 为真，P(1) 为假。 |
| LG-E06 | 全句只在大小 2 的测试域为真。分别删去互异、覆盖约束后，大小 1、3 各提供反例。 |
| LG-E07 | 两条源正关系被保留，目标多出 (1,1)，无同构。R(f(c),f(c)) 在 M 假，在 N 真。 |
| LG-E08 | 大小 4 结构满足 A₄、A₃，大小 2 结构满足 A₂ 且反驳 A₃。一般后承论证使用元定理。 |
| LG-E09 | 大小阈值 1–4 组成的 16 个有限批次均有按最大值构造的模型；每个固定测试域都会被下一个阈值排除。 |
| LG-E10 | 两种单元素解释都满足 T，且对存在 P 的判断一假一真。 |
| LG-E11 | 有限类比的两个理论扩张各保留一个模型。算术结论用一致性、两侧不可证和一阶完备性推出。 |
| LG-E12 | 128 个具标签结构逐个比较，两种判法一致且恰接受 2 个。 |

单页 JSON schema 无错误。使用拟登记摘要进行 C01–C11 预检，11 项全部通过。

## 待解决

- 正文没有待核验来源。Tavily 返回 432 后改用原站。另尝试 [AIM 教材页](https://textbooks-dev.aimath.org/textbooks/approved-textbooks/leary-kristiansen/) 与 [Open Logic 的 Intermediate Logic PDF](https://builds.openlogicproject.org/textbooks/intermediate-logic/il-screen.pdf) 超时，[SUNY Geneseo 教材入口](https://minerva.geneseo.edu/a-friendly-introduction-to-mathematical-logic/) 返回 502。三个候选均未用于正文。
- 未发现图谱疑点。数理逻辑基础提供联结词与量词，数学证明提供归纳和反例。数理逻辑在此承接形式语义和基本元定理，初等嵌入、证明消去、可计算性与不完全性的完整技术证明按后续专题深入。
