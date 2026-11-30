# 分布理论审核记录

## 来源

- [DS-R] 2026-11-30（JST）实开 Serge Richard 的名古屋大学讲义，核对 Definitions 1.1.3、1.1.6、1.1.7，Theorem 1.1.10 的局部连续性，Definition 1.2.1 的符号，Examples 1.2.4 的 Heaviside 和主值，以及 §1.3 的乘法与收敛。[名古屋大学讲义](https://www.math.nagoya-u.ac.jp/~richard/teaching/s2023/FA.pdf)
- [DS-T] 同日实开 Terence Tao 的 UCLA 课程笔记，核对第 1 节点分布例、第 2 节的支集、Lemma 2–3、导数定义及弱导数说明，第 3 节 Definition 4、式 (5) 及微分乘子。[UCLA 课程笔记](https://terrytao.wordpress.com/2009/04/19/245c-notes-3-distributions/)
- [DS-M] 同日实开 MIT 的 Richard Melrose 第 7、8 讲，核对基本解 P(D)E=δ₀ 和第 8 讲的基本解实例。另开 MIT OCW 的课程目录和 Test Functions、Tempered Distributions、Convolution and Density 的章节入口作横向对照。[第 7 讲](https://math.mit.edu/~rbm/18-155-F17/L7.pdf) [第 8 讲](https://math.mit.edu/~rbm/18-155-F17/L8.pdf) [MIT OCW 目录](https://ocw.mit.edu/courses/18-155-differential-analysis-fall-2004/pages/lecture-notes/) [测试函数入口](https://ocw.mit.edu/courses/18-155-differential-analysis-fall-2004/resources/section6/) [温和分布入口](https://ocw.mit.edu/courses/18-155-differential-analysis-fall-2004/resources/section7/) [卷积入口](https://ocw.mit.edu/courses/18-155-differential-analysis-fall-2004/resources/section8/)
- [DS-O] 同日实开 Oxford B4.3 课程材料，核对 Course synopsis 对测试函数、分布演算、支集和奇异支集、主值、Fourier 与基本解的安排。[Oxford 官方大纲](https://courses.maths.ox.ac.uk/course/section.php?id=8087)

名古屋大学讲义从测试函数的拓扑给出判别估计。UCLA 讲义通过导数、卷积和温和分布串联操作。MIT 提供基本解的方程背景，Oxford 把主值和奇异支集放在综合大纲中。本页采用共同的测试函数和局部导数框架，基本解只用一维算例。

## 出处核对

- 本页对测试函数使用线性配对。UCLA 笔记的复内积写法与本文的记号不同，实值例结果相同，Fourier 例另外明确负指数与 2π 约定。
- 主例的两段截距和斜率、点源组合及测试多项式为自拟。分部积分中的界面符号由左右端点保留。
- 测试函数序列的收敛要求同一紧支及逐阶一致。分布收敛只针对每个固定测试函数逐个验证。DS-E10 的缩窄探针仅用于一个反证。

## 复核

运行 `python docs/content-research/checks/distribution-theory.py`。用多项式导数和精确分数计算读数，另求紧支光滑探针对原分段函数的积分。

- 主例跳量为 3、斜率跳量为 5，配对为 −2。独立积分给 −1.9999999999995466。
- DS-E01–E05 核对常数读数 1、Dirac 与导数叠加 25、二阶点质量 18、区间跳量读数 −12、光滑乘子配对 −17。
- DS-E06 的两档单位质量盒核得到 7/6、25/24。DS-E07–E09 核对边界跳点、卷积读数 3 及三点基本解值 0、1、9。
- DS-E10 在三档探针宽度上，点分布读数始终为 1，常函数配对依次减半。DS-E11 复算 −1 与 −iπ/2。DS-E12 三档对称剔除配对均为 0，乘子消去奇点后取回探针积分。

## 待解决

- Cambridge AoF 讲义候选返回 502，标为待核验。测试函数定义由实际读取的名古屋和 UCLA 讲义支撑。[Cambridge 候选](https://www.dpmms.cam.ac.uk/~cmw50/resources/Part-II-AoF/AoF.pdf)
- 未发现需要报告的图谱关系疑点。
