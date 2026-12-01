# 高阶范畴 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Rezk 从低维 nerve 与角进入拟范畴和通用锥，Riehl–Verity 以 2-范畴和模型无关 ∞-cosmos 组织极限，Kerodon 用二角的可收缩性和普通群胚的同伦拉回展示相干性。三套实现共有复合、等价与极限。

- [HC-R Introduction to Quasicategories](https://rezk.web.illinois.edu/quasicats.pdf)，核对 §4.1–4.4，Proposition 8.7，Definition 9.2，§33.1–33.3。
- [HC-V Infinity category theory from scratch](https://emilyriehl.github.io/files/scratch.pdf)，核对 §1.1 Formal category theory in a 2-category、§1.3 The homotopy 2-category、Definition 2.2.3。
- [HC-K Kerodon：Uniqueness of Composition](https://kerodon.net/tag/0078)，核对 §1.5.6，Corollary 1.5.6.2、Variant 1.5.6.8。
- [HC-P Kerodon：Categorical Pullback Squares](https://kerodon.net/tag/032Y)，核对 §4.5.3，普通范畴 nerve 的同伦纤维积三元组。

## 待核验

无。引用的章节与具体命题均从原文读取。

## 复核

运行 `python docs/content-research/checks/higher-category-theory.py`。主例枚举 5 个对象与 5 个恒等箭头。脚本验证 [3] 的单形计数、缺面、外角不可填、圆周例的分支计数说明、两个子群模型的分支及稳定子，以及平凡群极限。抽象命题逐步人工核对。

## 图谱

必要前置为范畴论、高级代数拓扑，无直接后续。未发现需反馈的图谱疑点。
