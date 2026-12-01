# 公理集合论（axiomatic-set-theory）

- 范围。L6，逻辑与数学基础。ZF 的构造、序数与基数、选择、层级及相对独立性。
- 共同核心。三套讲义从公理确定可用构造，经序数和基数推进到良序与选择。附加的研究综述给出 CH 在可构造宇宙和强迫法中的语境。
- 主要差异。赫尔辛基讲义侧重公式、类和构造的依赖；Weiss 侧重序数、对角化与秩；Philip 列出选择公理等价命题及基础公理的使用。SEP 概述相对一致性与相关模型，技术独立性证明留作延伸。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [ST-H · 赫尔辛基课程讲义全文](https://studies.helsinki.fi/api/courses/cur/file/pub/system/files/attachments/2026-04/axset_0.pdf?hmac=374b3ef8cad198c10a83f571e466b06c24b60998f52672fbd3bb1b0ffe9aa814) | 2026-12-01 | §1.1 Axioms 的 I–IX，尤其分离、替换、基础与无穷 |
| [ST-W · Weiss 作者讲义](https://www.math.toronto.edu/weiss/set_theory.pdf) | 2026-12-01 | 第 5 章序数定义与后继、极限；第 7 章 Theorem 24；第 9 章 rank 与 Theorem 36 |
| [ST-P · Philip 作者讲义](https://www.math.lmu.de/~philip/publications/lectureNotes/philipPeter_AxiomaticSetTheory.pdf) | 2026-12-01 | §7.1 Axiom 9，§7.2.1 Theorem 7.5 的选择、右逆、良序与佐恩 |
| [ST-S · Stanford Encyclopedia of Philosophy 作者正文](https://plato.stanford.edu/entries/set-theory/index.html) | 2026-12-01 | §2.1 的 ZFC，§5.1 模型与可证明性，§7–8 可构造性与强迫法 |

## 待核验

无。所有正文引用均定位到实际打开的位置。讲义的分节号和课程信息只使用正文可见的内容。

## 复核

运行 `python docs/content-research/checks/axiomatic-set-theory.py`。以不可变集合表示有限集合和自然数，直接检验层级生成、对角化、选择函数及有限偏序。无穷性质使用页内证明或所列定理。

| 项目 | 结果 |
| --- | --- |
| 主例 | D={u}，3 个像，8 个子集；与每行的指定位置不同 |
| ST-E01–E04 | 有界分离得到唯一集合；替换再取并得到 0–3；{1} 是 3 的子集，非元素；X₄={1,3,5,7} |
| ST-E05–E08 | D={u,v,z}，4 个像，16 个子集；核对分离、双射限制和 V₀–V₄ 的大小 0、1、2、4、16；{0,2} 秩 3 |
| ST-E09–E12 | 穷举验证有限成员极小性、纤维右逆与链上界；偏序有 6 个极大元、无最大元；CH 问题的代码仅复核语义示意 |

## 图谱关系

必要前置为数理逻辑与集合与映射。暂无直接后续。本轮未发现须报告的疑似错误。
