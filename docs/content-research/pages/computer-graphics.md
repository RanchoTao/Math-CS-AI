# 计算机图形学｜computer-graphics

## 来源

以下一手页面和位置于 2026-11-30（JST）实际打开并核对。GAMES101、UC Berkeley、MIT 与 Carnegie Mellon 是四套独立课程，另核对一份作者教材中的射线求交。

| 来源 | 阅读位置和侧重 |
| --- | --- |
| [CGG] GAMES101 [现代计算机图形学入门](https://sites.cs.ucsb.edu/~lingqi/teaching/games101.html) | [模型、视图、投影课件](https://sites.cs.ucsb.edu/~lingqi/teaching/resources/GAMES101_Lecture_04.pdf)明确区分正交和透视投影。[三角形离散化课件](https://sites.cs.ucsb.edu/~lingqi/teaching/resources/GAMES101_Lecture_05.pdf)从视口到二维采样讲解。课程顺序还包括局部着色、几何和光线追踪。 |
| [CGB] UC Berkeley [CS184/284A Spring 2024 课表](https://cs184.eecs.berkeley.edu/sp24/) | [Lecture 2](https://cs184.eecs.berkeley.edu/sp24/lecture/2/drawing-triangles) 与 [Lecture 6](https://cs184.eecs.berkeley.edu/sp24/lecture/6/the-rasterization-pipeline)核对画三角形与管线位置。[Homework 1 Rasterizer](https://cs184.eecs.berkeley.edu/sp24/docs/hw1-spec)把覆盖、抗锯齿和重心插值组织成独立的可测试任务。 |
| [CGM] MIT 6.837 [Computer Graphics 讲义目录](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/pages/lecture-notes/) | 第 11 讲从视线求交讲可见性，第 15 讲讲表面着色，第 21–22 讲把裁剪、光栅化、深度缓冲和屏幕插值串成完整流程。 |
| [CGC] Carnegie Mellon 15-462 [Interpolation, Barycentric Coordinates](https://www.cs.cmu.edu/afs/cs/academic/class/15462-s16/www/lec_slides/06_barycentric.pdf) | 面积比和边距离解释重心坐标，随后明确原三角形属性与屏幕属性的插值差别。另读 [15-362/662 Fall 2025 的 Perspective-Correct Interpolation](https://15362.courses.cs.cmu.edu/fall2025content/lectures/05_lec-05/05_lec-05_slides.pdf)作交叉核对。 |
| [CGR] [Ray Tracing in One Weekend](https://raytracing.github.io/books/RayTracingInOneWeekend.html) | Ray-Sphere Intersection 与紧接的示例使用隐式球面方程说明二次根，并区分正向射线与整条支撑线。 |

共同核心是先变换并确定可见范围，再针对图像样本计算几何覆盖与属性。GAMES101 把坐标和采样串起来，Berkeley 侧重动手核查，MIT 对比按图元与按射线两条路线，Carnegie Mellon 单独解释插值为何需要透视修正。本文采用可手算的屏幕三角形和局部着色。射线部分只到有效根，光传输、复杂材质和加速结构留给后续节点。

## 出处核对

- “齐次坐标、裁剪坐标和透视除法”核对 [CGG] 投影课件第 26–36 页 Perspective Projection，以及离散化课件第 8–11 页 Canonical Cube to Screen。裁剪位置另对照 MIT [第 21 讲资源页](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/resources/mit6_837f12_lec21/)与[第 21 讲 PDF](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/53d96abf747a3c82fd3497d2fea540f5_MIT6_837F12_Lec21.pdf)的 Clipping 和过零分母讨论。CG-E02 的相机方程与深度区间是题内约定。
- “光栅化与片元”、共边误区及采样误区分别核对 [CGB] Task 1 中中心采样和边界规则与 Task 2 中像素内样本的网格和平均。题中的共边方向规则自行明确定义，适用于本文的 y 轴方向和逆时针绕向。
- “重心坐标”核对 [CGC] Interpolation via barycentric coordinates 及 Barycentric coordinates as ratio of areas。另对照 [CGB] Task 4 的逐三角形插值练习。
- 推导、例子与透视插值误区核对 [CGC] Perspective-correct interpolation 与 Efficient perspective-correct interpolation。读到在屏幕上分别求出属性除以 w 及 1/w 的做法。正文自行由齐次仿射权重证明，并设计可投影回查的小数值例。
- “深度缓冲”及并列误区核对 MIT [第 22 讲资源页](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/resources/mit6_837f12_lec22/)与[第 22 讲 PDF](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/e8a6314637f3ca051209b068984d3f46_MIT6_837F12_Lec22.pdf)第 4–6 页 Modern Graphics Pipeline 的严格深度比较。第 7 页 Interpolation in Screen Space 则明示屏幕深度为裁剪 z 除以 w。
- 局部光照核对 MIT [第 15 讲资源页](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/resources/mit6_837f12_lec15/)与[第 15 讲 PDF](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/b86de2fe1a1084e56148f293da4a4dfd_MIT6_837F12_Lec15.pdf)第 25–31 页 Ideal Diffuse Reflectance。CG-E09 使用题内指定的角度因子。视线和球面二次方程对照 MIT [第 11 讲资源页](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/resources/mit6_837f12_lec11/)、[第 11 讲 PDF](https://ocw.mit.edu/courses/6-837-computer-graphics-fall-2012/29bd4790c263bfc21cd471e1d5549107_MIT6_837F12_Lec11.pdf)和 [CGR] Ray-Sphere Intersection。

## 复核

运行 `python -X utf8 docs/content-research/checks/computer-graphics.py`。矩阵、图像坐标、深度与样本比例用有理数核对。射线方程的这两组输入都得到整数根。覆盖与深度属性用多次交换顶点排列和绘制顺序验收。

| 项目 | 复核结果 |
| --- | --- |
| 主讲 | 屏幕权重 (1/2,1/4,1/4)，属性分子 5/8、归一化分母 11/16。反推权重为 (8/11,2/11,1/11)，属性 10/11。直接用屏幕权重得 2。重建裁剪坐标并除以 w 恰回到 (1/4,1/4)。 |
| CG-E01 | 按顺序矩阵相乘得 (−1,0)、(−2,3)，方向转成 (0,1)。 |
| CG-E02 | 保留 P，归一化设备坐标为 (1/2,−1/4,1/2)，视口为 (6,3/2)。Q 越界，R 的 w 为 0，均拒绝。 |
| CG-E03 | 有向面积两倍为 12。P 权重 (1/4,1/4,1/2)，Q 权重 (−1/4,7/12,2/3)。乘回顶点分别重建两点。 |
| CG-E04 | 所有顶点排列都得到 {(0,0),(1,0),(0,1)}，零面积返回空集。 |
| CG-E05 | 闭边模式恰有两个重复采样。半开模式下两个覆盖集互斥且并集为四个像素。 |
| CG-E06 | 透视值 31/17，等 w 时 13/5。常量属性仍为 7，第二顶点的属性为 −1。 |
| CG-E07 | 六种绘制顺序均得蓝色及深度 1/4。红蓝并列时保持先到的颜色。 |
| CG-E08 | NDC 深度逐样本得 5/16，与重建坐标作透视除法一致。再错误修正会得到 7/44。 |
| CG-E09 | 点积因子 4/5，通道 (16/25,2/5,4/25)。反向光截成零。 |
| CG-E10 | 近远根 3、7，近点 (0,0,3)。背后球的两根 −5、−3，故无命中。 |
| CG-E11 | 亮样本数 0、2、3、8、40，真值 2/5，绝对误差 2/5、1/10、1/15、1/10、0。 |
| CG-E12 | 从下到上为 BR. 与 R..，重叠点深度 1/4，翻转绘制顺序后色图和深度相同。 |
| 项目 | 半开共边色图为 BR、BB，四个深度均为 1/2。翻转绕向及绘制次序，图像与缓冲均相同。 |

## 待解决

- 页面无待核验条目。GAMES101 [深度与抗锯齿](https://sites.cs.ucsb.edu/~lingqi/teaching/resources/GAMES101_Lecture_06.pdf)、[基本着色](https://sites.cs.ucsb.edu/~lingqi/teaching/resources/GAMES101_Lecture_07.pdf)、[插值与纹理](https://sites.cs.ucsb.edu/~lingqi/teaching/resources/GAMES101_Lecture_09.pdf)三份 PDF 超出浏览提取容量，正文用已读取的其他课程相应章节。Carnegie Mellon [Fall 2020 站点](https://15462.courses.cs.cmu.edu/fall2020/)超时，改用该校可打开的两份原始讲义。
- 未发现图谱疑点。入口与主讲使用矩阵、平面几何和数组循环，余下图形学约定在页内给出。基于物理的渲染、几何处理、计算机动画等只作为现有后续节点，不引入新增关系。
