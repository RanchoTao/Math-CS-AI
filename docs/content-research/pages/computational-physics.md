# 计算物理审核记录

## 来源

- [CP-C] 2026-11-30（JST）实开 Maria Cameron 的马里兰大学讲义，核对式 (26)–(31) 的半步动量更新、简谐振子及修正 Hamiltonian，阅读其后的振子能量对照。[振子积分讲义](https://math.umd.edu/~mariakc/AMSC661/LectureNotes/SymplecticMethods.pdf)
- [CP-B] 2026-11-30（JST）实开比勒费尔德大学的计算物理讲义，核对 Model Problem: The Heat Equation、FTCS: Forward Euler in Time, Centered in Space，以及给出 g(k) 和 r≤1/2 的模态分析。[扩散讲义](https://roesner.pages.ub.uni-bielefeld.de/lectures/computational-physics/semester/sose2026/lecture/08_pde/01_diffusion_ftcs_btcs.html)
- [CP-M] 2026-11-30（JST）实开 MIT 2.29 第 14 讲，核对一维热传导问题的温度边界、计算网格及显式稳定条件。[MIT 第 14 讲](https://ocw.mit.edu/courses/2-29-numerical-fluid-mechanics-spring-2015/b9ada91abb3ab7910c87f8193c6c6611_MIT2_29S15_Lecture14.pdf)
- [CP-H] 2026-11-30（JST）实开 Morten Hjorth-Jensen 开放讲义的特拉华大学课程镜像和作者课程目录。核对第 10 章式 (10.14)、(10.15)、(10.21) 与随后的方差比较。[开放讲义](https://www.physics.udel.edu/~bnikolic/teaching/phys660/PDF/computational_physics.pdf) [作者课程目录](https://compphysics.github.io/ComputationalPhysics/doc/pub/intro/html/intro.html)
- [CP-E] 2026-11-30（JST）实开 Weinan E、Björn Engquist、Zhongyi Huang 的论文，核对摘要、第一页的粗细变量和压缩／重构段，以及第二页的扩散示例。[尺度建模论文](https://web.math.princeton.edu/~weinan/pdf_files/hmm%20general.pdf)
- 同日实开 Mark Newman 教材的作者实验目录及马尔堡大学的分子动力学算法讲义，横向对照验证思路。辛积分关于物理能量的陈述以 [CP-C] 的具体等式和反例为准。[作者实验目录](https://websites.umich.edu/~mejn/cp/exercises.html) [算法讲义](https://fb15.pages.uni-marburg.de/ag-von-domaros/teaching/molecular-dynamics/core_algorithms.html)

马里兰讲义从离散力学结构构造算法。比勒费尔德和 MIT 都以网格步、边界和稳定性组织热扩散，前者还有可复跑的精确解对照。奥斯陆讲义从随机位移推向连续扩散。原始论文提供粗细状态传递的术语和例子。本页以状态定义、离散更新、独立可测参照为共同主线，限定为自拟的低维模型。

## 出处核对

- 主推导沿 [CP-C] 的半步更新消去中间动量，直接展开守恒二次量。主例和习题的输入自行编写。
- 热方程的周期模式从 [CP-B] 的常系数近似推导。固定温度端的实验独立处理边界，周期推导只用于它适用的网格条件。
- 对称游走的方差和粗步统计量分别计算。粗步只展示丢失点概率的例子，快慢振子是解耦的计步比较。

## 复核

运行 `python docs/content-research/checks/computational-physics.py`。脚本用精确分数、二项式枚举和标准库余弦执行主例及 12 题。

- 主例单步状态 (7/8,−15/32)，两种能量 1009/2048、15/32。CP-E01–E04 输出缩放单位、内部力矩阵对应的合动量 0、Euler 能量比 5/4、第二步 (17/32,−105/128) 和反向两步。
- CP-E05–E07 输出温度行、两类模态增益和一维扩散系数 9/10。用循环平移实现周期点，独立计算两种四步振幅。
- CP-E08 的两组收敛比为 4.00147605 与 4.00036884。CP-E09–E11 输出分步 90 次与统一细步 160 次、二项计数以及测量噪声差分的四倍放大。
- CP-E12 按分数逐步推进 160 次。显式方法的能量倍数为 11.94926590，Verlet 的物理能量倍数在 [0.9960937841,1]，离散量 255/512 的漂移为 0。

## 待解决

- Old Dominion 的早期教师讲义目录跳转到教师主页。Houston 教师的候选课程地址返回空正文。两条标为待核验，并使用已成功阅读的材料支撑正文。[ODU 地址](https://ww2.odu.edu/~agodunov/teaching/notes/) [Houston 教师课程地址](https://vovchenko.net/computational-physics/)
- 未发现需要报告的图谱关系疑点。
