# 同伦类型论 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。HoTT Book 从路径群胚和圆的构造展开，Rijke 从依赖类型论、截断与宇宙精细推导，Agda 把路径、单值性和高阶归纳型落实为计算规则。三套资料围绕类型、路径、运输和等价组织。

- [HT-B Homotopy Type Theory: Univalent Foundations of Mathematics](https://hott.github.io/book/hott-online-82-g578b85c.pdf)，核对 Lemma 2.3.9、§2.10、§6.4 圆的构造及递归原则。
- [HT-R Introduction to Homotopy Type Theory](https://arxiv.org/pdf/2212.11082)，核对 §5.4 Definition 5.4.1、§17.1 Theorem 17.1.1 及 Axiom 17.1.2、§17.5 Corollary 17.5.3 的 Fin2 讨论。
- [HT-A Agda 文档：Cubical](https://agda.readthedocs.io/en/latest/language/cubical.html)，核对 The interval and path types、Glue types、Higher inductive types 中的圆与命题截断。

## 待核验

无。

## 复核

运行 `python docs/content-research/checks/homotopy-type-theory.py`。脚本枚举 Fin2、Fin3 和 Fin4，逐项检查主例的运输复合、逆方向、Bool 两个自等价、Fin4 的 24 个置换和 6 个双固定点置换。路径归纳、圆和截断题逐步检查项的类型、端点与规则。

## 图谱

必要前置为类型论和代数拓扑，无直接后续。未发现需反馈的图谱疑点。
