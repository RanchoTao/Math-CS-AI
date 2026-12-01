# 三角学 审核记录

页面 `content/pages/trigonometry.json` 是 L0 标准 v2 草稿。课程从相似三角形与坐标图起步，延伸到符号恒等式、周期和指定区间内的解。题目数据、推理步骤与转轮项目均为本项目编写。

## 来源

以下入页链接均于 2026-11-29（东京）打开正文，并分别以 HTTPS GET 检查，均返回 200。OpenStax、Stitz–Zeager 与 Waterloo CEMC 是三套独立体系。

- [TG1] OpenStax《Algebra and Trigonometry 2e》§7.1。核对 Relating Arc Lengths to Radius、Using Radians、Converting Between Radians and Degrees、Finding Coterminal Angles。原文以弧长除以半径定义弧度，一周换算为 2π 弧度。[§7.1 Angles](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-1-angles)
- [TG2] 同教材 §7.3。核对 Sine and Cosine Functions、Finding Sines and Cosines of Angles on an Axis、Pythagorean Identity 后的 How To 与 Example 3，以及参考角段落。[§7.3 Unit Circle](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-3-unit-circle)
- [TG3] 同教材 §8.1。核对图 5 之前的最小正周期定义、图 8 之前的内部角伸缩，以及 Period、Amplitude、Phase Shift 与图像建模。[§8.1 Graphs of the Sine and Cosine Functions](https://openstax.org/books/algebra-and-trigonometry-2e/pages/8-1-graphs-of-the-sine-and-cosine-functions)
- [TG4] 同教材 §9.2。核对正弦和余弦的和角、差角公式及其代入计算。正文将和角公式中两个角取为同一角得到倍角。[§9.2 Sum and Difference Identities](https://openstax.org/books/algebra-and-trigonometry-2e/pages/9-2-sum-and-difference-identities)
- [TG5] Stitz、Zeager《College Trigonometry》。核对作者 PDF §10.2 Equation 10.3 的等速圆周坐标，§10.3 的商与恒等式，§10.5 的图像及 §10.7 的基本三角方程。作者主页说明该链接是第 3 修订版。[作者教材 PDF](https://www.stitz-zeager.com/szct07042013.pdf) · [作者主页](https://www.stitz-zeager.com/)
- [TG6] Waterloo CEMC Lesson 5 Trigonometric Identities。核对 Quotient Identities、Sine, Cosine, and the Unit Circle、Pythagorean Identity 和定义域限制。[第 5 课原文](https://courseware.cemc.uwaterloo.ca/46/assignments/1250/1)
- [TG7] OpenStax《Algebra and Trigonometry 2e》§7.2。核对锐角的三角比和特殊直角三角形。[§7.2 Right Triangle Trigonometry](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry)
- [TG8] Waterloo CEMC 图像变换讲义。核对 Two Parent Sinusoidal Functions 下的中线、周期与振幅，及后续图像变换示例。[Transformations of the Sine and Cosine Functions](https://courseware.cemc.uwaterloo.ca/web/Gr12AdFu000/Public_Html/slides/TF/TransformationsOfTheSineAndCosineFunctions.pdf)

三套课程都用单位圆解释符号，再用基本恒等式连接不同三角值，利用周期找出重复的值与图像。OpenStax 明确给出直角三角形到单位圆的过渡，Stitz–Zeager 把等速圆周运动、恒等式和图像集中在同一章，CEMC 则以图示和分课练习围绕同一组工具组织。页面采用共同的角与圆主线，方程只保留可由一次移项、变换内部变量和对称读图完成的部分。

## 出处核对

- 定义「弧度」对应 [TG1] §7.1 Relating Arc Lengths to Radius 和 Using Radians。给弧长与半径的比规定方向符号后即可处理负转角。
- 定义「正弦和余弦」对应 [TG2] §7.3 Sine and Cosine Functions、图 2–3。单位圆横坐标为余弦，纵坐标为正弦。
- 定义「正切」对应 [TG6] Lesson 5 Quotient Identities。仅在余弦不为零时取正弦除以余弦。
- 定义「周期」对应 [TG3] §8.1 图 5 前的周期段落。页面同时写出定义域在平移下的条件，区分一个正周期与最小正周期。
- 推导「从单位圆推出勾股恒等式」对应 [TG6] Lesson 5 的 Sine, Cosine, and the Unit Circle 和 Pythagorean Identity。页面展开了非轴上点的垂足及轴上退化情形，再代入两个坐标的定义。
- 例子「从横坐标反求第三象限的正弦和正切」对应 [TG2] §7.3 Pythagorean Identity 之后的 How To 和 Example 3 的开方选符号方法。坐标分数与正切计算为本页原创，另用整数边长独立验算。
- 误区 1 和 2 的出处是 [TG2] 的轴上角、勾股恒等式后的符号选择。误区 3 对应 [TG6] 的商及定义域限制，误区 4 对应 [TG3] §8.1 波形横向伸缩和图 8。

## 复核

执行 `python -X utf8 docs/content-research/checks/trigonometry.py`。脚本使用标准库 `Fraction` 核对可化为有理数的比值和 π 的系数，使用 `math` 独立复算根式值、三角函数和模型数值。解析中的精确恒等式、最小周期和解族完备性由推导给出，样点用于独立代回检查。

| 项目 | 结果 |
| --- | --- |
| 课文 | 例题得 `sin θ=−35/37`、`tan θ=35/12`。用整数边长核对 `144+1225=1369`，并在 97 个角上检查单位圆恒等式。四项误区的数值反例均通过。 |
| TR-E01 | 用有理系数得到 `−17π/6`，同终边角 `7π/6=210°`，总弧长 `34π/3`。 |
| TR-E02 | 整数开方核对斜边 `41`，再由 `atan2` 代回得到 `9/41`、`40/41`、`9/40`。 |
| TR-E03 | 同终边角 `5π/6`，第二象限，参考角 `π/6`。函数值 `1/2`、`−√3/2`、`−1/√3`。 |
| TR-E04 | 多象限对照核对半圈后两个坐标都取反，正切保持。`π/3` 和 `4π/3` 的值均为 `√3`。 |
| TR-E05 | `2π/3` 代入原式为 `−1/2`。`π/2` 的单位圆横坐标恰为 0，原式被排除。 |
| TR-E06 | 角度系数独立相加为 `13/12`，直接计算正弦与 `(√2−√6)/4` 一致且为负。 |
| TR-E07 | 精确分数计算倍角得 `−120/169`、`119/169`，第四象限。又核对 `119²+120²=169²`。 |
| TR-E08 | 振幅 `3`，周期 `π`，中线 `1`，范围 `[−2,4]`。精确坐标为 `π/6,5π/12,2π/3,11π/12,7π/6`，高度 `1,−2,1,4,1`。 |
| TR-E09 | 按原式抽查与解族相容的整圈角度网格，`7π/12`、`23π/12` 两点通过。 |
| TR-E10 | 正弦根 `−3π/4`、`−π/4`，正切根 `π/8`、`5π/8`。同时排除分母为零的网格点。 |
| TR-E11 | 从极值和相邻峰时刻重算中线 `8`、振幅 `6` 和周期 `12` 秒。阈值区间 `[1,5]`，核对两个端点和三个关键读数。 |
| TR-E12 | `t=1` 和 `t=7` 的高度为 `11` 与 `5`，相加 `16`。对 193 个时间样点检查半周期关系。 |
| 项目 | 两圈最高点在 `3,15` 秒，最低点在 `9,21` 秒，中线交点在 `0,6,12,18,24` 秒，阈值区间是 `[1,5]` 与 `[13,17]`。 |

## 待解决

- 入页来源无待核验项。另一条 CEMC 特殊三角形的导航页在浏览工具中重定向至登录，未采用。正式第 5 课和官方变换 PDF 可直接读取。Tavily 的搜索请求返回配额错误 432，本轮通过官方原文和实时 HTTPS 请求复核。[未采用的导航页](https://courseware.cemc.uwaterloo.ca/8/assignments/216/6)
- PR #11 记下的仍是关系候选。当前必要前置是初等几何，图谱没有把初等代数列为三角学的关系。较广的课程确实使用函数变换、因式分解和改写方程，是否需要给本节点增设代数关联仍可抽查。本页用短步骤当场补教所需运算，把需要一般函数变换或多项式方程的习题留在范围之外。没有编辑关系数据。[原审核讨论](https://github.com/RanchoTao/Math-CS-AI/pull/11)
