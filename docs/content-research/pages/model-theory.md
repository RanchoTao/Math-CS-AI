# 模型论

核验日期为 2026-12-01（JST）。

## 成熟实现

- Geschke 讲义用一阶结构、超积紧致性、Tarski–Vaught、初等图到类型的路线。核对 §1.1、§1.6 Theorem 1.8、§1.7 Lemmas 1.31、1.39 和 Theorems 1.32、1.34、§2.1 Theorem 2.5、§2.2 Corollary 2.24、§3 Definitions 3.1、3.5、Lemma 3.4 与 §3.3 Definition 3.24、Example 3.26。[Hamburg 讲义](https://www.math.uni-hamburg.de/home/geschke/teaching/ModelTheory.pdf)
- Pillay 的课程讲义核对 §1 的 Exercise 1.8（Tarski–Vaught）、§2 Definitions 2.2、2.6、2.8、2.28 与 Proposition 2.29、§5 Definition 5.1 与 Remark 5.2。[Math 411 讲义](https://academicweb.nd.edu/~apillay/pdf/lecturenotes_modeltheory.pdf)
- Krajíček 的 NMAG407 以代数例子、紧致性、量词消去及类型构成主线，核对 Syllabus 原文的 DLO、群、两向 Löwenheim–Skolem 和类型条目。[Charles University 课程页](https://karlin.mff.cuni.cz/~krajicek/mt.html)
- Bodirsky 的课程核对 Topics 中的初等扩张、紧致性、实现与回避、可数范畴性和稳定性。英文翻译把若干术语译错，页面术语以实际讲义位置为准。[TU Dresden 课程页](https://tu-dresden.de/mn/math/algebra/bodirsky/studium/Lehrveranstaltungen/copy_of_vorlesung-algebraische-strukturen-modelltheorie?set_language=en)

共同核心是结构、初等性、紧致性、量词消去和类型。Hamburg 的初等图证明支撑主例，Pillay 更早引入饱和及往返，Charles University 以代数、量词消去应用组织课程，Dresden 继续讨论稳定性与其他性质。本页用纯等号与 DLO 讲清类型计数，与证明论和集合论形成不同的学习入口。

## 待核验

- Notre Dame 的旧地址自动跳转后用浏览工具返回错误。直接打开该校新域名上的相同讲义，确认正文和页码。[旧地址](https://www3.nd.edu/~apillay/pdf/lecturenotes_modeltheory.pdf) · [直接打开的讲义](https://academicweb.nd.edu/~apillay/pdf/lecturenotes_modeltheory.pdf)
- Dresden 的单独讲义 PDF 从课程页能定位，深入获取特定章节时超时。页面只引用已打开的课程大纲。[Dresden 讲义候选](https://wwwpub.zih.tu-dresden.de/~bodirsky/Model-theory.pdf)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/model-theory.py` 用标准库有理数、有限枚举和顺序模式计算，打印主例及 MT-E01–E12 并核对。主例 7/8、15/16；E01 见证 1、5 与空集；E02 反例集为空与 {1,3}；E03 1 在大结构、不在子结构；E04 10；E05 7；E06 10；E07 真、假；E08 真、假、假；E09 有限映射 0↦5、1↦7；E10 七型；E11 四型；E12 验证 9/4 介于 2 和 3。无限情况的结论由知识页证明给出。
