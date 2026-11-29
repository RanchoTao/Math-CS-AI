# 多元微积分审核记录

页面为 `content/pages/multivariable-calculus.json`，采用标准 v2，状态为 `draft`。本轮于 2026-11-29（东京）打开下列三套体系的官方材料，阅读正文或准确定位的目录。另以 HTTPS GET 下载八个入页 URL，全部返回 200。

## 来源

- MV1，MIT 18.02SC Fall 2010。核对 Learning Objectives 的向量与曲线、梯度、链式法则、有无约束的极值、换元及积分定理。Course Structure 的四个单元分别为 Vectors and Matrices、Partial Derivatives、Double Integrals and Line Integrals in the Plane、Triple Integrals and Surface Integrals in 3-Space。 [MIT 18.02SC Syllabus](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/syllabus/)
- MV2，OpenStax《Calculus Volume 3》§4.4。核对 Differentiability 小节的 Definition、线性增量与误差极限、Definition 前的偏导存在与可微之区分，以及 Theorem 4.6–4.7 的条件。 [Tangent Planes and Linear Approximations](https://openstax.org/books/calculus-volume-3/pages/4-4-tangent-planes-and-linear-approximations)
- MV3，同书 §4.6。核对 Example 4.31 前的方向导数 Definition，Theorem 4.12 和式 (4.37)，Checkpoint 4.28 前的梯度 Definition，以及 Theorem 4.13 的最大变化率。 [Directional Derivatives and the Gradient](https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient)
- MV4，UBC CLP-3 全书目录。核对 §1.6 向量曲线，§2.2 偏导、§2.4 链式法则、§2.6 近似、§2.7 方向导数、§2.9–2.10 极值，§3.1 的两种切片、§3.2 极坐标、§3.5–3.7 三重积分及柱、球坐标。 [CLP-3 Multivariable Calculus](https://personal.math.ubc.ca/~CLP/CLP3/clp_3_mc/clp_3_mc.html)
- MV5，UBC CLP-4 全书目录。核对 §2.3–2.4 的保守场与线积分、§3.1 及 §3.3–3.4 的曲面及通量，§4.1–4.4 的微分算子与散度、格林和斯托克斯定理。 [CLP-4 Vector Calculus](https://personal.math.ubc.ca/~CLP/CLP4/clp_4_vc/clp_4_vc.html)
- MV6，UBC CLP-3 §2.7 正文。核对 §2.7.1.2 两种变化率的区别、Definition 2.7.1–2.7.2、式 2.7.3 与 2.7.4，以及 §2.7.1.3 的方向解释。 [Directional Derivatives and the Gradient](https://personal.math.ubc.ca/~CLP/CLP3/clp_3_mc/sec_directional_derivatives.html)
- MV7，OpenStax 第 5 章 Key Concepts。核对 §5.2 非矩形区域、§5.3 极坐标、§5.4 三重积分、§5.5 柱与球坐标及 §5.7 换元。 [Chapter 5 Key Concepts](https://openstax.org/books/calculus-volume-3/pages/5-key-concepts)
- MV8，OpenStax 第 6 章 Key Concepts。核对 §6.2–6.3 线积分和基本定理、§6.4 格林、§6.6 曲面积分、§6.7 斯托克斯及 §6.8 散度定理。 [Chapter 6 Key Concepts](https://openstax.org/books/calculus-volume-3/pages/6-key-concepts)

额外打开 OpenStax 的卷内入口及 UBC CLP 系列入口，核对书名、各卷的分工与正式 HTML 导航。 [OpenStax 第 1 章入口](https://openstax.org/books/calculus-volume-3/pages/1-introduction) · [UBC CLP 系列入口](https://personal.math.ubc.ca/~CLP/index.html)

### 三套实施体系的共同内容和取舍

- MIT 18.02SC 先给向量与矩阵，再合并为多元导数、平面积分和三维积分三类教学任务。公开大纲将方向导数、线性近似、换元和三个边界定理列为可检验目标。
- OpenStax 以专题组织单章，分别给出线性化余项、方向导数计算，以及按区域和坐标分类的重积分。向量积分与三个定理在单独的一章梳理。
- UBC CLP 把多元导数和重积分放在 CLP-3，把保守场、线积分、曲面和积分定理放在 CLP-4。§2.7 明确区分每单位参数和每单位距离的变化。

共同核心是先用线性近似处理多输入的变化，再按平面或空间区域设置积分，最后借参数和取向把积分推广到曲线及曲面。本页保留这些方法的最小可复算例和三个边界定理的标准欧氏条件，省略 PDE、微分形式和一般流形的理论。

## 出处核对

| 教学部分 | 原文定位与核对结果 |
| --- | --- |
| 直觉 | MV2 §4.4 的切平面和线性化误差，与 MV6 §2.7.1.2 两种归一化变化率。金属板、平纸的叙述自编。 |
| 定义「可微与全微分」 | MV2 §4.4 Differentiability 的 Definition 将函数增量写为偏导线性项和误差，并取误差除以位移长度的极限。本页用线性函数记号重写。 |
| 定义「梯度与方向导数」 | MV3 §4.6 Example 4.31 前的 Definition 为沿单位向量的两点差商极限，Checkpoint 4.28 前的 Definition 为偏导分量组成的梯度。 |
| 推导「方向导数是点积」 | MV6 §2.7.1.2 的式 2.7.3 是按参数的点积，式 2.7.4 除以速度范数。该来源使用链式法则；本页改由 MV2 的线性余项独立推出，并明确假设所取点可微。 |
| 正文例子 | MV3 §4.6 Theorem 4.12 式 (4.37) 及其后例题使用偏导乘单位方向分量。本页函数、点、速度和代入展开完全自编。 |
| 误区 1 | MV2 §4.4 Differentiability 在 Definition 前指出偏导存在不足以保证局部光滑。MV-E02 的具体函数独立构造并计算。 |
| 误区 2 | MV6 §2.7.1.2 式 2.7.3 与 2.7.4 精确区分参数和距离。 |
| 误区 3、4 | 由自编的原点二次函数和 MV-E06 的两种截面直接核验。 |

## 复核

在仓库根目录运行 `python docs/content-research/checks/multivariable-calculus.py`。脚本使用 Python 标准库 `fractions.Fraction`、精确中心差商消去多项式误差项和对次数不超过三的多项式精确的 Simpson 积分。根式用整数平方及正负号核对。一般性推导按假设逐步复查，脚本另核对具体例子。

| 部分 | 复核结果 |
| --- | --- |
| 推导与例子 | 余项除以 `t` 的绝对值等于余项除以位移范数。精确复核梯度 (4,−7)、单位方向 (5/13,12/13)、参数变化率 −64、单位变化率 −64/13、基线 −5 和余项系数 −203/169。 |
| MV-E01 | 逐分量差商复算雅可比三行 (−4,4)、(1,6)、(−1,3)，乘位移得 (−12,−11,−7)。 |
| MV-E02 | 用两轴的零差商及若干精确正负步长验证斜向差商分别固定为 ±12/25；连续性由绝对值界确认。 |
| MV-E03 | 复合先代入得到 (3,2)，外层导数 (12,10)。对矩阵乘积和展开后的多项式分别求导，结果都是 (32,22)。 |
| MV-E04 | 梯度在 (8/5,9/5) 为零，黑塞矩阵行列式 20，函数值 −13/5。另核对平移配方的系数与对几个位移的精确增量。 |
| MV-E05 | 精确核对 ±(6,2)/√13 满足约束，目标值平方 52，与向量点积界取得的 ±2√13 一致。 |
| MV-E06 | 两种切片嵌套积分均为 7/3。另一顺序的内积分是 2+6y−8y²。 |
| MV-E07 | 三重积分复算体积 9/2、一阶矩 27/8、质心的 x 坐标 3/4。 |
| MV-E08 | 行列式 5、面积 10、积分 90；另以中心 (2,7/2) 处函数值乘面积独立复算。 |
| MV-E09 | 正反标量线积分均为 70，功分别为 8 与 −8。 |
| MV-E10 | 叉积 (−2,1,1)，模的平方 6，面积 2√6，正反通量 −6 与 6。 |
| MV-E11 | 四段依次为 0、18、12、0；旋度的 z 分量为 5，乘面积 6 后与环流 30 一致。 |
| MV-E12 | 三对面的向外通量为 (0,6)、(0,12)、(0,18)。独立从散度 6 与体积 6 得 36。 |
| 项目抽查 | 取 F=(x,2y,3z)，四面体的 y、z 截距均为 3，x 截距由 3 改成 6。三个坐标面通量都为零，分别取斜面参数的叉积直接积分，得到 27、54；与乘散度 6 的体积 9/2、9 一致。 |

## 待解决

- 无待核验的入页来源。UBC 有两个探索用 `index.html` 地址返回空正文，采用能打开的正式 HTML 目录和 §2.7 正文。 [CLP-3 探索地址](https://personal.math.ubc.ca/~CLP/CLP3/clp_3_mc/index.html) · [CLP-4 探索地址](https://personal.math.ubc.ca/~CLP/CLP4/clp_4_vc/index.html)
- 未发现图谱关系疑点。单变量求导、积分与线性映射是入门自检的全部内容。与最优化、自动微分、光滑流形的分工只是在页面中说明，节点关系由图谱维护。
- M1–M5 的作者核对见上，M6 的维护者抽查待完成。

## 全仓测试

缺页回退测试原先依赖本节点没有正文。用例现为渲染器传入空页面清单，继续检查同一节点的回退提示和两条前置链接。
