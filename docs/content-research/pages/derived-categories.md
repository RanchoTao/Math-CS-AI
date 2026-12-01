# 导出范畴 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。四套实现都把拟同构、三角结构或截断作为处理复形的工具。Stacks Project 给局部化与截断三角形，Weibel 用适当消解构造总导出函子，Kedlaya 把映射锥与截断写成具体复形，Kashiwara 展示互相伴随的截断及心。Weibel 的平移记号与本文从 Stacks 采用的约定不同，比较时用次数公式。

- [DC-S The Stacks Project：Derived categories](https://stacks.math.columbia.edu/tag/05RR)，核对 Definition 13.11.3、式 (13.11.1.1)、Lemma 13.11.5。
- [DC-T The Stacks Project：Canonical truncation triangle](https://stacks.math.columbia.edu/tag/08J5)，核对 Remark 13.12.4。
- [DC-W An Introduction to Homological Algebra：The Derived Category](https://math.mit.edu/~hrm/palestine/weibel/10-derived_category.pdf)，核对 §10.1、Definition 10.2.1、Theorem 10.5.6、Corollary 10.6.4。
- [DC-K Prismatic Cohomology：Derived categories](https://kskedlaya.org/prismatic/sec_derived-categories.html)，核对 Definition 10.2.2、Lemmas 10.2.3–10.2.4、Lemma 10.3.2、§10.4。
- [DC-R Equivariant derived category and representation of real semisimple Lie groups](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/kashiwara/sd.pdf)，核对 §2.3 的整数截断及心，印刷页 20–21。

## 待核验

无。本页正文及几处精确定位均已打开。

## 复核

运行 `python docs/content-research/checks/derived-categories.py`。主例核与像均为 {0,2}，两个上同调阶均为 2。脚本检查 E01–E12 的次数、有限循环群计算与判据样本。E05、E06、E11 的一般断言另逐步核查给定证明。

## 图谱

必要前置是同调代数和范畴论，无直接后续。未发现需反馈的依赖疑点。
