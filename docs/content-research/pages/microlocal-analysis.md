# 微局部分析 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Ma 从欧氏符号和锥衰减到传播，Melrose 用主符号序列、参数解及坐标刻画连接算子与波前，Wunsch 以波方程和能量思路突出传播。三套实现的共同核心是局部 Fourier 检验、椭圆方向和实符号的 Hamilton 流。

- [MI-M Lecture notes for pseudodifferential operators and microlocal analysis](https://arxiv.org/pdf/2107.12839)，核对 Definitions 2.1、2.7、8.4、9.9，Theorem 9.5、Corollary 9.6、Theorem 9.13。
- [MI-R Introduction to Microlocal Analysis：Microlocalization](https://math.mit.edu/~rbm/iml/Chapter5.pdf)，核对 §5.6、§5.10 Proposition 5.6 与式 (5.80)、§5.11。
- [MI-W Microlocal Analysis and Evolution Equations](https://arxiv.org/pdf/0812.3181)，核对 Theorem 3.4，§4.1 Definitions、Theorems 4.6–4.7，§4.2 Theorem 4.11。
- [MI-S Introduction to Microlocal Analysis：Pseudodifferential operators on Euclidean space](https://math.mit.edu/~rbm/iml/Chapter2.pdf)，核对 §2.9 Lemma 2.5 与式 (2.86)。

## 待核验

[原始论文清华存档](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6131-11511_2006_Article_BF02392165.pdf) 打开超时。[Wunsch 教师站候选](https://sites.math.northwestern.edu/~jwunsch/micronotes.pdf) 与 [Hintz 教师站候选](https://people.math.ethz.ch/~hintzp/notes/micro.pdf) 返回 404。Wunsch 内容用实际打开的作者 arXiv 稿核验。

## 复核

运行 `python docs/content-research/checks/microlocal-analysis.py`。主例复核 (2,8) 和零余向量配对。脚本复核点质量 Fourier 模、余方向比例、主符号 6、乘子 1/10 和导数 −3/50、运输轨道 (4,10) 与波速 ±2、特征网格 8 对 16。定理范围另人工检查。

## 图谱

必要前置为分布理论、调和分析、偏微分方程，无直接后续。未发现需反馈的图谱疑点。
