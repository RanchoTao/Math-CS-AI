# Riemann 几何

核验日期为 2026-12-01（JST）。

## 成熟实现

- Ketterer 从测地变分出发推导 Jacobi 方程，计算常曲率模型，并以指标型说明几何比较。核对 §6 Definition 6.2、Example 6.7、Lemma 6.8、Definition 6.9 和 Corollary 6.10，§7 Definition 7.2、Theorem 7.4、Remark 7.9，§8 Theorem 8.1。[Freiburg 讲义](https://home.mathematik.uni-freiburg.de/ketterer/riem_geom.pdf)
- Vogel 从测地线和指数映射开始，后续以正弦场给出直径界。核对 Lecture 1 May 4 的测地方程及指数映射、Lecture 11 的归一化 Ricci 和 Lecture 12 June 22 的 Bonnet–Myers。该来源的 Ricci 用 n−1 归一化，页面用迹。[LMU 讲义](https://www.mathematik.uni-muenchen.de/~tvogel/Vorlesungen/Riemann/skript-Riemann.pdf)
- Löh 区分内蕴度量和测地完备，详细给出 Hopf–Rinow 的等价条件及极小曲线存在性的证明。核对 §3.3.2 Theorem 3.3.4 与 Proposition 3.3.5。[Regensburg 讲义](https://loeh.app.uni-regensburg.de/teaching/diffgeo_ws2021/lecture_notes.pdf)

共同核心是从度量与指数映射进入测地线及曲率。Löh 给出完备性逻辑和度量例子，Vogel 展开二次变分的正弦试验，Ketterer 衔接共轭点与 Rauch 比较。该页沿用微分几何的局部工具，把篇幅用于全局完备、极小性与比较。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/riemannian-geometry.py` 使用标准库。主例得 3/2、3 与 3π；RI-E01 距离 3；RI-E02 离开时间 1；RI-E03 反例端点 −1、1；RI-E04 两弧长 2π/3、10π/3；RI-E05 零点 2/3；RI-E06 场长 2；RI-E07 零解；RI-E08、E09 用中点积分复核 −3π/4 和 L=2π 时的零值；RI-E10 上界 π/2；RI-E11 样点长度 π/8、√2/4 及首零 π/2；RI-E12 变换因子 3、1/9、1/3。全局结论所需的假设与证明分别在页中给出。
