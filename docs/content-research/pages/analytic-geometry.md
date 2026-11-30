# 解析几何审核记录

## 来源

- [AG1] University of Reading PPLATO / FLAP MATH 2.2。2026-11-30（JST）实开，核对 §2.1–2.6 的坐标、直线一般式、相交和距离，§3.1–3.2 的圆与切线及 Figure 12，§4.1–4.3 的三维点、面、线。距离及一般式用正文编号 8、16、6 定位。[MATH 2.2](https://www.met.reading.ac.uk/pplato2/h-flap/math2_2.html)
- [AG2] University of Reading PPLATO / FLAP MATH 2.3。2026-11-30（JST）实开，核对 §2.2–2.5 的圆、抛物线、椭圆和双曲线，以及 §4.1 的标准式参数表。[MATH 2.3](https://www.met.reading.ac.uk/pplato2/h-flap/math2_3.html)
- [AG3] Paul Dawkins 的 Algebra 课程笔记 §3.3 Circles。2026-11-30（JST）实开，核对开头的距离和圆方程、Example 2(c) 负纵坐标的圆心与 Example 3 配方。Example 2(c) 的图像替代文字把中心纵坐标写成 −3，正文方程与所列边界点均给出 −4，本页用代回方程的结果。[Lamar 讲义](https://tutorial.math.lamar.edu/classes/alg/Circles.aspx)
- [AG4] OpenStax Precalculus 2e §10.3 The Parabola。2026-11-30（JST）实开，核对等距定义、Figure 3 的顶点和对称轴、Table 1–2 在原点及平移后的标准式。[第 10.3 节](https://openstax.org/books/precalculus-2e/pages/10-3-the-parabola)
- [AG5] OpenStax Precalculus 2e §10.1 The Ellipse。2026-11-30（JST）实开，核对 Deriving the Equation of an Ellipse Centered at the Origin 与中心为 (h,k) 的标准式、焦点及轴端。[第 10.1 节](https://openstax.org/books/precalculus-2e/pages/10-1-the-ellipse)
- [AG6] OpenStax Precalculus 2e §10.2 The Hyperbola。2026-11-30（JST）实开，核对 Figure 3 前的轨迹定义，以及 Standard Forms of the Equation of a Hyperbola with Center (h,k) 的两种取向、焦点和渐近线。[第 10.2 节](https://openstax.org/books/precalculus-2e/pages/10-2-the-hyperbola)
- [AG7] OpenStax Calculus Volume 3 §2.3 The Dot Product。2026-11-30（JST）实开，核对按分量计算及 Theorem 2.5 中对非零向量的垂直判据。正文用平方距离解释判据。[第 2.3 节](https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product)
- [AG8] OpenStax Calculus Volume 3 §2.5 Equations of Lines and Planes in Space。2026-11-30（JST）实开，核对式 2.13 的直线参数式、Example 2.46 的线段、式 2.17–2.18 的点法式和平面一般式。也核对同教材 §2.2 的空间距离和向量分量。[第 2.5 节](https://openstax.org/books/calculus-volume-3/pages/2-5-equations-of-lines-and-planes-in-space) [第 2.2 节](https://openstax.org/books/calculus-volume-3/pages/2-2-vectors-in-three-dimensions)
- [AG9] OpenStax Precalculus 2e §10.4 Rotation of Axes。2026-11-30（JST）实开，核对 Identifying Nondegenerate Conics in General Form 下 Table 1 与 Table 2 后的点、相交直线及无实点。页面仅使用无旋转的退化例。[第 10.4 节](https://openstax.org/books/precalculus-2e/pages/10-4-rotation-of-axes)

三套独立实现都用距离、直线条件与平方形式把图形转成可算方程。Dawkins 的 Algebra 把距离和配方用于圆。Reading 的 FLAP 把圆的切线、三维方程和圆锥曲线接在同一套坐标方法之后，并强调焦准关系和物理场景。OpenStax 按不同曲线展开中心平移与参数识别，其空间教材明确分量、点积和线面方程。正文取其中适合初等阶段的平面与三维交点方法。

## 出处核对

- [AG1] 的公式 6 及 [AG7] 的定理 2.5 支持一般式和垂直判定。正文对系数为零直接解线性式，用长度平方的代数展开说明点积条件，不要求先会三角函数。
- [AG1] Figure 12 将线圆相交分为距离小于、等于、大于半径三种。正文用向法向量移动到垂足、再沿直线参数化的方式，五步推得平移圆和任意取向直线的交点坐标。例题的系数、垂足、精确交点和反射题均由本项目编写。
- [AG3] 支持配方得到圆心及半径。正文圆心的符号和平方右端由展开反核，取零、负时的点集由平方非负判定，并对照 [AG9] 的退化表。
- [AG4] 的焦点及准线支持抛物线的等距刻画。正文平方前保留绝对值，因此等价无损。[AG5] 和 [AG6] 的平移标准式支持焦点、轴端和渐近线；两条焦距的差取绝对值以覆盖两支。
- [AG8] 支持空间直线、线段和点法平面。三维交点题只把参数形式代入方程，点积为零时再分线在平面内或平行无交点。

## 复核

运行 `python -X utf8 docs/content-research/checks/analytic-geometry.py`。用标准库 `Fraction` 处理有理数，用整数平方根核对题中的完全平方；从直线的已知点直接代入圆方程作为第二种判别。

- 推导。核对 3240 组参数的垂足、平方距离及判别式，直接代入法的二次判别式均等于正文 Δ 的 4 倍。无交、相切、相交分别为 456、216、2568 组。例题垂足 (−1/5,−18/5)，两个交点 (−13/5,−9/5)、(11/5,−27/5)，逐一点代回原式并核对中点。
- AG-E01。位移 (6,−8)，中点 (−2,2)，距离 10。两段位移均为 (3,−4)。同时核对入门自检的斜边 13 和 (x−3)²−9。
- AG-E02。原线 x=−2、垂线 y=1，交点 (−2,1)，各已知点均满足指定方程。
- AG-E03。第一对法向量成比例且常数不同；另一对法向量点积为 0，精确交点 (29/13,11/13)。
- AG-E04。圆心 (4,−3)，三个配方右端 9、0、−1，半径 3。用整数网格代回检验移项恒等式。
- AG-E05。交点依次为 (−2,4) 和 (6,4)、仅 (2,6)、无交点。
- AG-E06。顶点 (−2,−1)，指定点 (1,5)，点到焦点和准线的距离均为 6。按整数网格对照两种差值。
- AG-E07。长轴端点 (−6,2)、(4,2)，短轴端点 (−1,−1)、(−1,5)。四点代回方程及各自焦距和 10。
- AG-E08。中心 (−3,2)，顶点 (−3,6)、(−3,−2)，焦点 (−3,7)、(−3,−3)。渐近线斜率 ±4/3，指定点在上支，纵差 2。
- AG-E09。给定多项式等于两个线性因子的积，联立的唯一公共点为 (2,−1)。
- AG-E10。位移 (4,2,−4)，距离 6，中点 (3,−1,1)，四分之一处 (2,−3/2,2)，点积 0。
- AG-E11。第一个交点参数 −2/3，坐标 (−7/3,14/3,−2)。第二个方向点积 0，平面左端恒为 7，故无交点。
- AG-E12。垂足 (3,1)，反射点 (−1,3)，到垂足的平方距离都为 20，直线左端为 10 与 −10。

## 待解决

- 页面无待核验条目。正文和复算已完成，等待维护者审核。
- 2026-11-30（JST）探索过 MIT 课程视频页及 UIUC 的 Hvidsten 预稿。课程视频入口提供课程资料索引，预稿仅用于比较覆盖范围，正文依据上面所列资料。Lamar 的平面讲义入口超时，三维平面改用已实开的 [AG8]。[MIT 讲次](https://ocw.mit.edu/courses/res-18-006-calculus-revisited-single-variable-calculus-fall-2010/resources/lecture-1-analytic-geometry/) [Hvidsten 预稿](https://new.math.uiuc.edu/public402/Hvidsten.pdf) [Lamar 直线讲义入口](https://tutorial.math.lamar.edu/classes/calcii/eqnsoflines.aspx) [Lamar 平面讲义入口](https://tutorial.math.lamar.edu/classes/calcii/eqnsofplanes.aspx)
- 图谱核对未见需改关系。入门自检只用勾股定理和配方。空间向量在页内从分量和位移引入。三角函数、线性代数和微积分都无额外前置要求，坐标轴旋转及具体图形算法只作为边界。
