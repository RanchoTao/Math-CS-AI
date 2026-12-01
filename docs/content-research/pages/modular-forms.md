# 模形式 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Masdeu 以 q 展开串起价数、Hecke 和 L 函数，Zerbes 从基本域和带权零点推导维数，Snowden 用一级定义、格和 Fourier 系数讲同一核心。来源均在各自公开位置打开。正文使用 Snowden 的定义和 Fourier 小节，避开其几何诠释段落的权记号不一致。

- [MO-A Modular Forms：Modular forms of level one](https://mmasdeu.github.io/modularforms/1_modformslevelone.html)，核对 Theorem 1.5、Example 1.1、Theorems 1.9–1.11、1.14。
- [MO-H Modular Forms：Hecke Theory](https://mmasdeu.github.io/modularforms/4_hecke.html)，核对 §4.2.3、Propositions 4.4–4.5。
- [MO-L Modular Forms：L-functions](https://mmasdeu.github.io/modularforms/6_lfunctions.html)，核对 Definition 6.1、Theorem 6.1 与式 (6.1)。
- [MO-Z Modular Forms，Spring 2021/22](https://metaphor.ethz.ch/x/2022/fs/401-4118-22L/notes/modular%20forms_1-16.pdf)，核对 Definition 1.4.11、Theorem 1.5.10、Lemma 1.6.7。
- [MO-N Math 679 Lecture 13：Modular forms](https://websites.umich.edu/~asnowden/teaching/2013/679/L13.html)，核对 Lecture 13，Modular forms of level 1、Fourier expansion、Examples。

## 待核验

[Stein 教材候选](https://www.williamstein.org/books/modform/stein-modform.pdf) 打开超时，未用于正文引文。

## 复核

运行 `python docs/content-research/checks/modular-forms.py`。主例用 Hecke 递推与整数积式得到 −1472。脚本还复核变换虚部、Eisenstein 系数、1728、4830、价数权重、−6048、−113643 及 Euler 因子截断，证明题逐项检查权与群的条件。

## 图谱

必要前置为复分析与代数数论，无直接后续。未发现需反馈的图谱疑点。
