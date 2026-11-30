# 算术几何 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Milne 从模型和局部因子转入 ℓ 进表示及模性。Snowden 讲 DVR 上模型、扭点和惯性，Sutherland 用有限域端同态、次数计算和 Hasse 界连接点计数。共同核心是好约化、有限域 Frobenius 与点数。

- [AG-M Elliptic Curves，第二版](https://jmilne.org/math/Books/EC2.pdf)，核对 Introduction，IV §10 的好素数因子与 Conjecture 10.5，V §8 Propositions 8.1、8.3。
- [AG-N Math 679 Lecture 8：Elliptic curves over DVRs](https://websites.umich.edu/~asnowden/teaching/2013/679/L08.html)，核对 Types of reduction、Reduction of torsion points、The Néron–Ogg–Shafarevich criterion。
- [AG-S 18.783 Elliptic Curves Lecture 8：Point counting](https://math.mit.edu/classes/18.783/2017/LectureNotes8.pdf)，核对 §8.1 Theorem 8.1 及其证明中的 Frobenius 与 Legendre 符号。

## 待核验

Snowden [Open Michigan PDF](https://open.umich.edu/sites/default/files/downloads/2014-math679-asnowden-lecture08-handout.pdf) 正文定位超时，采用可读 HTML。

## 复核

运行 `python docs/content-research/checks/arithmetic-geometry.py`。主例点数和迹为 8、−2。枚举复核 7、11 两个好素数，23 处奇点 (13,0)，模 5 迹与行列式 1、2，局部值 7/12。用 𝔽₅² 的显式坐标独立枚举 E06 的 32 点。证明与范围由定义逐项核对。

## 图谱

必要前置为代数数论、代数几何、同调代数，无直接后续。未发现需反馈的图谱疑点。
