# Hodge 理论 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Höring、Voisin、Joyce 均把紧 Riemann 调和代表与 Kähler 分型连接。Höring 详列正交分解和椭圆背景，Voisin 把类型、Lefschetz 与代数几何联系，Joyce 官方讲纲明确 de Rham、Dolbeault、Kähler 恒等式的教学顺序。

- [HO-H Kähler Geometry and Hodge Theory](https://math.univ-cotedazur.fr/u/hoering/hodge2/hodge.pdf)，核对 Appendix A Theorem A.21、Corollaries A.22–A.24、Theorems 3.31、3.34、3.36。
- [HO-V Hodge Theory and Complex Algebraic Geometry I：Introduction](https://assets.cambridge.org/97805218/02604/excerpt/9780521802604_excerpt.pdf)，核对 Introduction，Theorem 0.3、Theorem 0.6、Corollary 0.7。
- [HO-J Complex manifolds and Kähler geometry](https://people.maths.ox.ac.uk/joyce/KahlerGeom2022/index.html)，核对 Synopses，Lectures 3–5 与 7。

## 待核验

无。第三套实现仅引用已在课程 Synopsis 中核到的主题，证明细节来自前两套。

## 复核

运行 `python docs/content-research/checks/hodge-theory.py`。主例用均匀周期格点核对三项内积和平方范数 (5,1/2,9/2)。脚本另复核星算子、两条环路的周期 5 与 2、平方范数 29、两项谱和型计数、交积系数 12、本原生成元。证明题按伴随、闭性及 Kähler 假设人工检查。

## 图谱

必要前置为复几何、代数拓扑、泛函分析，无直接后续。未发现需反馈的图谱疑点。
